//! Probe class S2: forced GEMM kernel A/B on colmat-next-rs (`tuning`, #101).
//!
//! For each size bucket, order and team width, runs `matmul_with_scratch` on `NativeBackend` with
//! `COLMAT_FORCE_KERNEL` set through the thread-local `TuningConfig::with_config`, verifies the
//! result against a naive reference once outside the timed region, and emits the timing samples.

use colmat_base::utils::team::with_team;
use colmat_core::{Accum, Conj, MatMut, MatRef, NativeBackend, Par};
use colmat_primitives::matmul::{matmul_scratch, matmul_with_scratch};
use colmat_primitives::tuning::{ENV_FORCE_KERNEL, HostCaps, TuningConfig, with_config};
use dyn_stack::{MemBuffer, MemStack};
use next_probes::{
    TimingArgs, detect_isa, finite_abs_diff, json_str, measure_samples, parse_candidates,
    parse_cells_file, parse_timing_args, truncate_out, write_affinity_file, write_row,
};
use std::hint::black_box;
use std::path::Path;
use std::process::ExitCode;
use std::time::Instant;

fn h(i: usize, j: usize, salt: u64) -> f64 {
    let mut x = (i as u64)
        .wrapping_mul(0x9e37_79b9_7f4a_7c15)
        .wrapping_add((j as u64).wrapping_mul(0xbf58_476d_1ce4_e5b9))
        .wrapping_add(salt.wrapping_mul(0x94d0_49bb_1331_11eb));
    x ^= x >> 31;
    x = x.wrapping_mul(0xbf58_476d_1ce4_e5b9);
    x ^= x >> 29;
    let unit = ((x >> 11) as f64) / ((1u64 << 53) as f64);
    2.0 * unit - 1.0
}

struct Strides {
    layout: &'static str,
    json: String,
}

fn strides_for(m: usize, n: usize, k: usize, order: &str) -> Result<Strides, String> {
    match order {
        "f" => Ok(Strides {
            layout: "col-major",
            json: format!("{{\"a\":[1,{m}],\"b\":[1,{k}],\"c\":[1,{m}]}}"),
        }),
        "c" => Ok(Strides {
            layout: "row-major",
            json: format!("{{\"a\":[{k},1],\"b\":[{n},1],\"c\":[{n},1]}}"),
        }),
        other => Err(format!("unsupported order {other:?}")),
    }
}

fn fill(v: &mut [f64], rows: usize, cols: usize, rs: isize, cs: isize, salt: u64) {
    for j in 0..cols {
        for i in 0..rows {
            let off = (i as isize * rs + j as isize * cs) as usize;
            v[off] = h(i, j, salt);
        }
    }
}

fn measure_one(
    cfg: &TimingArgs,
    tuning: TuningConfig,
    width: usize,
    m: usize,
    n: usize,
    k: usize,
    order: &str,
) -> Result<(Vec<u64>, f64, bool), String> {
    strides_for(m, n, k, order)?;
    let a_rs = if order == "f" { 1 } else { k as isize };
    let a_cs = if order == "f" { m as isize } else { 1 };
    let b_rs = if order == "f" { 1 } else { n as isize };
    let b_cs = if order == "f" { k as isize } else { 1 };
    let c_rs = if order == "f" { 1 } else { n as isize };
    let c_cs = if order == "f" { m as isize } else { 1 };
    let mut a = vec![0.0f64; m * k];
    let mut b = vec![0.0f64; k * n];
    fill(&mut a, m, k, a_rs, a_cs, 11);
    fill(&mut b, k, n, b_rs, b_cs, 23);
    let mut c = vec![0.0f64; m * n];
    // Naive reference in column-major storage, computed once per cell.
    let mut c_ref = vec![0.0f64; m * n];
    for j in 0..n {
        for i in 0..m {
            let mut acc = 0.0f64;
            for p in 0..k {
                let av = a[(i as isize * a_rs + p as isize * a_cs) as usize];
                let bv = b[(p as isize * b_rs + j as isize * b_cs) as usize];
                acc += av * bv;
            }
            c_ref[i + j * m] = acc;
        }
    }
    let frob_ref = c_ref.iter().map(|v| v * v).sum::<f64>().sqrt();
    let scale = (m.max(n).max(k) as f64) * frob_ref.max(1.0);
    let run = |mut par: Par<'_>, samples_out: &mut Vec<u64>, c: &mut [f64]| -> Result<(), String> {
        let shape = par.shape();
        let req = matmul_scratch::<f64, NativeBackend>(&NativeBackend, m, n, k, shape);
        let mut mem = MemBuffer::new(req.caller_backed(shape.degree()));
        let c_ptr = c.as_mut_ptr();
        let a_ptr = a.as_ptr();
        let b_ptr = b.as_ptr();
        let mut action = || {
            // SAFETY: the buffers are valid for the shapes and strides for the whole call, and
            // each call rewrites C from scratch (Accum::Replace).
            unsafe {
                let c_mut = MatMut::from_raw_parts_mut(c_ptr, m, n, c_rs, c_cs);
                let a_ref = MatRef::from_raw_parts(a_ptr, m, k, a_rs, a_cs);
                let b_ref = MatRef::from_raw_parts(b_ptr, k, n, b_rs, b_cs);
                let t0 = Instant::now();
                matmul_with_scratch(
                    &NativeBackend,
                    c_mut,
                    Accum::Replace,
                    a_ref,
                    Conj::No,
                    b_ref,
                    Conj::No,
                    1.0,
                    par.reborrow(),
                    MemStack::new(&mut mem),
                );
                let d = t0.elapsed();
                black_box(*c_ptr);
                d
            }
        };
        *samples_out = measure_samples(
            cfg.prime_ms,
            cfg.samples,
            cfg.min_sample_ms,
            cfg.max_samples,
            || action(),
        );
        Ok(())
    };
    let mut samples = Vec::new();
    with_config(tuning, || {
        if width <= 1 {
            run(Par::Seq, &mut samples, &mut c)?;
        } else {
            with_team(width, |par| run(par, &mut samples, &mut c))?;
        }
        Ok::<(), String>(())
    })?;
    // Correctness: the last timed call left C = A*B; compare to the naive reference.
    let mut worst = 0.0f64;
    for j in 0..n {
        for i in 0..m {
            let off = (i as isize * c_rs + j as isize * c_cs) as usize;
            let d = finite_abs_diff(c[off], c_ref[i + j * m]);
            if d > worst {
                worst = d;
            }
        }
    }
    let residual = worst / scale;
    Ok((samples, residual, residual.is_finite() && residual <= cfg.tol))
}

fn main() -> ExitCode {
    let cfg = match parse_timing_args() {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_s2: {e}");
            return ExitCode::from(2);
        }
    };
    if let Err(e) = truncate_out(cfg.out.as_deref()) {
        eprintln!("probe_s2: {e}");
        return ExitCode::from(2);
    }
    if let Some(p) = cfg.affinity_out.as_deref() {
        if let Err(e) = write_affinity_file(Path::new(p)) {
            eprintln!("probe_s2: {e}");
            return ExitCode::from(2);
        }
    }
    let cells = match parse_cells_file(Path::new(&cfg.cells_file), false) {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_s2: {e}");
            return ExitCode::from(2);
        }
    };
    let cands = match parse_candidates(&cfg.candidates) {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_s2: {e}");
            return ExitCode::from(2);
        }
    };
    let isa = detect_isa();
    let width = cfg.width_requested;
    for cell in &cells {
        let k = cell.k.unwrap_or(cell.m);
        let st = match strides_for(cell.m, cell.n, k, &cell.order) {
            Ok(s) => s,
            Err(e) => {
                eprintln!("probe_s2: {e}");
                return ExitCode::from(2);
            }
        };
        let c_stride = if cell.order == "f" {
            (1, cell.m)
        } else {
            (cell.n, 1)
        };
        for (cand_name, knob_value) in &cands {
            let tuning = TuningConfig::parse_with(
                |var| {
                    if var == ENV_FORCE_KERNEL {
                        Ok(Some(knob_value.clone()))
                    } else {
                        Ok(None)
                    }
                },
                HostCaps::current(),
            );
            let kernel = if knob_value.contains("avx512") {
                "avx512"
            } else {
                "avx2"
            };
            let (samples, residual, passed) = match tuning {
                Ok(t) => match measure_one(&cfg, t, width, cell.m, cell.n, k, &cell.order) {
                    Ok(v) => v,
                    Err(e) => {
                        eprintln!("probe_s2: {e}");
                        return ExitCode::from(1);
                    }
                },
                Err(e) => {
                    eprintln!("probe_s2: {cand_name}: {e}");
                    (Vec::new(), f64::INFINITY, false)
                }
            };
            let samples_json = samples
                .iter()
                .map(|v| v.to_string())
                .collect::<Vec<_>>()
                .join(",");
            let residual_json = if residual.is_finite() {
                format!("{residual:.6e}")
            } else {
                "null".to_owned()
            };
            let row = format!(
                "{{\"primitive\":{},\"dtype\":{},\"m\":{},\"n\":{},\"k\":{},\"order\":{},\"group\":{},\"candidate\":{},\"knob_value\":{},\"kernel\":{},\"width_requested\":{width},\"width_effective\":{width},\"layout_class\":{},\"strides\":{},\"row_stride\":{},\"col_stride\":{},\"isa\":{},\"rep\":{},\"residual\":{residual_json},\"passed\":{passed},\"samples_ns\":[{samples_json}]}}",
                json_str(&cell.target),
                json_str(&cell.dtype),
                cell.m,
                cell.n,
                k,
                json_str(&cell.order),
                json_str(&cell.group),
                json_str(cand_name),
                json_str(knob_value),
                json_str(kernel),
                json_str(st.layout),
                st.json,
                c_stride.0,
                c_stride.1,
                json_str(&isa),
                cfg.rep,
            );
            if let Err(e) = write_row(cfg.out.as_deref(), &row) {
                eprintln!("probe_s2: {e}");
                return ExitCode::from(1);
            }
        }
    }
    ExitCode::SUCCESS
}
