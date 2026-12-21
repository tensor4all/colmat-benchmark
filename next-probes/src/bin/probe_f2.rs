//! Probe class F2: per-call fixed cost on colmat-next-rs (`#100`).
//!
//! At tiny shapes on one thread, times one of three declared stages of each primitive:
//! `plan` (plan construction), `scratch` (scratch query of a built plan) and `full_entry`
//! (the public entry with a caller-backed stack), then verifies the primitive once outside the
//! timed region.

use colmat_core::{Accum, Backend, Conj, Mat, NativeBackend, Par, ParShape};
use colmat_primitives::backend::{GemmCall, GemmtCall, LuLeafCall, SwapRowsCall, TrsmCall};
use colmat_primitives::gemmt::{Triangle, gemmt_with_scratch};
use colmat_primitives::lu::lu_leaf;
use colmat_primitives::matmul::matmul_with_scratch;
use colmat_primitives::swap::swap_rows;
use colmat_primitives::trsm::{Triangular, trsm_with_scratch};
use dyn_stack::{MemBuffer, MemStack};
use next_probes::{
    TimingArgs, detect_isa, finite_abs_diff, json_str, measure_samples, parse_candidates,
    parse_cells_file, parse_timing_args, truncate_out, write_affinity_file, write_row,
};
use std::hint::black_box;
use std::path::Path;
use std::process::ExitCode;
use std::time::Instant;

fn identity(s: usize) -> Mat<f64> {
    Mat::from_fn(s, s, |i, j| if i == j { 1.0 } else { 0.0 })
}

fn scale(s: usize) -> f64 {
    (s.max(1) as f64) * (s.max(1) as f64).sqrt().max(1.0)
}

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

fn dense(s: usize, salt: u64) -> Mat<f64> {
    Mat::from_fn(s, s, |i, j| h(i, j, salt))
}

fn naive_product(a: &Mat<f64>, b: &Mat<f64>) -> Mat<f64> {
    let m = a.nrows();
    let n = b.ncols();
    let k = a.ncols();
    Mat::from_fn(m, n, |i, j| {
        let mut acc = 0.0f64;
        for p in 0..k {
            acc += a[(i, p)] * b[(p, j)];
        }
        acc
    })
}

fn naive_lu(a: &Mat<f64>) -> (Mat<f64>, Vec<usize>) {
    let m = a.nrows();
    let n = a.ncols();
    let mut lu = Mat::from_fn(m, n, |i, j| a[(i, j)]);
    let mut trans = vec![0usize; n];
    for r in 0..n {
        let mut piv = r;
        let mut best = lu[(r, r)].abs();
        for i in r + 1..m {
            let v = lu[(i, r)].abs();
            if v > best {
                best = v;
                piv = i;
            }
        }
        trans[r] = piv - r;
        if piv != r {
            for j in 0..n {
                let tmp = lu[(r, j)];
                lu[(r, j)] = lu[(piv, j)];
                lu[(piv, j)] = tmp;
            }
        }
        let pivot = lu[(r, r)];
        if pivot != 0.0 {
            let inv = 1.0 / pivot;
            for i in r + 1..m {
                lu[(i, r)] *= inv;
            }
        }
        for j in r + 1..n {
            let u = lu[(r, j)];
            for i in r + 1..m {
                lu[(i, j)] -= lu[(i, r)] * u;
            }
        }
    }
    (lu, trans)
}

fn time_action(
    cfg: &TimingArgs,
    mut action: impl FnMut(),
) -> Vec<u64> {
    measure_samples(
        cfg.prime_ms,
        cfg.samples,
        cfg.min_sample_ms,
        cfg.max_samples,
        || {
            let t0 = Instant::now();
            action();
            t0.elapsed()
        },
    )
}

fn max_diff_mat(a: &Mat<f64>, want: impl Fn(usize, usize) -> f64, lower_only: bool) -> f64 {
    let mut worst = 0.0f64;
    for j in 0..a.ncols() {
        for i in 0..a.nrows() {
            if lower_only && i < j {
                continue;
            }
            let d = finite_abs_diff(a[(i, j)], want(i, j));
            if d > worst {
                worst = d;
            }
        }
    }
    worst
}

fn measure_gemm(
    cfg: &TimingArgs,
    stage: &str,
    s: usize,
) -> Result<(Vec<u64>, f64, bool, String), String> {
    let b = NativeBackend;
    let a = dense(s, 11);
    let rhs = dense(s, 23);
    let expected = naive_product(&a, &rhs);
    let mut c = Mat::from_fn(s, s, |_, _| 0.0);
    let call = GemmCall::new(s, s, s);
    let p = <NativeBackend as Backend<f64>>::gemm_plan(&b, call, ParShape::Seq);
    let req = <NativeBackend as Backend<f64>>::gemm_scratch(&b, &p, 1);
    let mut mem = MemBuffer::new(req.caller_backed(1));
    let mut c2 = Mat::from_fn(s, s, |_, _| 0.0);
    let mut mem2 = MemBuffer::new(req.caller_backed(1));
    matmul_with_scratch(
        &b,
        c2.as_mut(),
        Accum::Replace,
        a.as_ref(),
        Conj::No,
        rhs.as_ref(),
        Conj::No,
        1.0,
        Par::Seq,
        MemStack::new(&mut mem2),
    );
    let residual = max_diff_mat(&c2, |i, j| expected[(i, j)], false) / scale(s);
    let mut action: Box<dyn FnMut() + '_> = match stage {
        "plan" => Box::new(|| {
            black_box(<NativeBackend as Backend<f64>>::gemm_plan(&b, black_box(call), ParShape::Seq));
        }),
        "scratch" => Box::new(|| {
            black_box(<NativeBackend as Backend<f64>>::gemm_scratch(&b, black_box(&p), 1));
        }),
        "full_entry" => Box::new(|| {
            matmul_with_scratch(
                &b,
                c.as_mut(),
                Accum::Replace,
                a.as_ref(),
                Conj::No,
                rhs.as_ref(),
                Conj::No,
                1.0,
                Par::Seq,
                MemStack::new(&mut mem),
            );
        }),
        other => return Err(format!("unknown entry stage {other:?}")),
    };
    let samples = time_action(cfg, || action());
    Ok((samples, residual, residual <= cfg.tol, "{\"a\":[1,S],\"b\":[1,S],\"c\":[1,S]}".replace('S', &s.to_string())))
}

fn measure_gemmt(
    cfg: &TimingArgs,
    stage: &str,
    s: usize,
) -> Result<(Vec<u64>, f64, bool, String), String> {
    let b = NativeBackend;
    let a = dense(s, 11);
    let rhs = dense(s, 23);
    let expected = naive_product(&a, &rhs);
    let mut c = Mat::from_fn(s, s, |_, _| 0.0);
    let call = GemmtCall::new(s, s, false);
    let p = <NativeBackend as Backend<f64>>::gemmt_plan(&b, call, ParShape::Seq);
    let req = <NativeBackend as Backend<f64>>::gemmt_scratch(&b, &p);
    let mut mem = MemBuffer::new(req.caller_backed(1));
    let mut c2 = Mat::from_fn(s, s, |_, _| 0.0);
    let mut mem2 = MemBuffer::new(req.caller_backed(1));
    gemmt_with_scratch(
        &b,
        c2.as_mut(),
        Triangle::Lower,
        Accum::Replace,
        a.as_ref(),
        Conj::No,
        rhs.as_ref(),
        Conj::No,
        1.0,
        Par::Seq,
        MemStack::new(&mut mem2),
    );
    let residual = max_diff_mat(&c2, |i, j| expected[(i, j)], true) / scale(s);
    let mut action: Box<dyn FnMut() + '_> = match stage {
        "plan" => Box::new(|| {
            black_box(<NativeBackend as Backend<f64>>::gemmt_plan(&b, black_box(call), ParShape::Seq));
        }),
        "scratch" => Box::new(|| {
            black_box(<NativeBackend as Backend<f64>>::gemmt_scratch(&b, black_box(&p)));
        }),
        "full_entry" => Box::new(|| {
            gemmt_with_scratch(
                &b,
                c.as_mut(),
                Triangle::Lower,
                Accum::Replace,
                a.as_ref(),
                Conj::No,
                rhs.as_ref(),
                Conj::No,
                1.0,
                Par::Seq,
                MemStack::new(&mut mem),
            );
        }),
        other => return Err(format!("unknown entry stage {other:?}")),
    };
    let samples = time_action(cfg, || action());
    Ok((samples, residual, residual <= cfg.tol, "{\"a\":[1,S],\"b\":[1,S],\"c\":[1,S]}".replace('S', &s.to_string())))
}

fn measure_trsm(
    cfg: &TimingArgs,
    stage: &str,
    s: usize,
) -> Result<(Vec<u64>, f64, bool, String), String> {
    let b = NativeBackend;
    let l = Mat::from_fn(s, s, |i, j| {
        if i > j {
            0.1 * h(i, j, 31)
        } else if i == j {
            1.2 + 0.2 * (0.5 * (h(i, j, 37) + 1.0))
        } else {
            0.0
        }
    });
    let x_true = dense(s, 41);
    let rhs = naive_product(&l, &x_true);
    let mut x = Mat::from_fn(s, s, |i, j| rhs[(i, j)]);
    let call = TrsmCall::new(s, s, false, 1, x.col_stride());
    let p = <NativeBackend as Backend<f64>>::trsm_plan(&b, call, ParShape::Seq);
    let req = <NativeBackend as Backend<f64>>::trsm_scratch(&b, &p);
    let mut mem = MemBuffer::new(req.caller_backed(1));
    let mut x2 = Mat::from_fn(s, s, |i, j| rhs[(i, j)]);
    let mut mem2 = MemBuffer::new(req.caller_backed(1));
    trsm_with_scratch(
        &b,
        l.as_ref(),
        Triangular::Lower,
        Conj::No,
        x2.as_mut(),
        Par::Seq,
        MemStack::new(&mut mem2),
    );
    let residual = max_diff_mat(&x2, |i, j| x_true[(i, j)], false) / scale(s);
    let mut action: Box<dyn FnMut() + '_> = match stage {
        "plan" => Box::new(|| {
            black_box(<NativeBackend as Backend<f64>>::trsm_plan(&b, black_box(call), ParShape::Seq));
        }),
        "scratch" => Box::new(|| {
            black_box(<NativeBackend as Backend<f64>>::trsm_scratch(&b, black_box(&p)));
        }),
        "full_entry" => Box::new(|| {
            trsm_with_scratch(
                &b,
                l.as_ref(),
                Triangular::Lower,
                Conj::No,
                x.as_mut(),
                Par::Seq,
                MemStack::new(&mut mem),
            );
        }),
        other => return Err(format!("unknown entry stage {other:?}")),
    };
    let samples = time_action(cfg, || action());
    Ok((samples, residual, residual <= cfg.tol, "{\"l\":[1,S],\"c\":[1,S]}".replace('S', &s.to_string())))
}

fn measure_swap(
    cfg: &TimingArgs,
    stage: &str,
    s: usize,
) -> Result<(Vec<u64>, f64, bool, String), String> {
    let b = NativeBackend;
    let mut a = identity(s);
    let trans: Vec<usize> = (0..s).map(|j| usize::from(j + 1 < s)).collect();
    let call = SwapRowsCall::new(s, s, s, 1, a.col_stride());
    let p = <NativeBackend as Backend<f64>>::swap_rows_plan(&b, call, ParShape::Seq);
    let req = <NativeBackend as Backend<f64>>::swap_rows_scratch(&b, &p);
    let _mem = MemBuffer::new(req.caller_backed(1));
    let mut a2 = identity(s);
    swap_rows(&b, a2.as_mut(), &trans, Par::Seq);
    let mut perm: Vec<usize> = (0..s).collect();
    for j in 0..s {
        let k = j + trans[j];
        perm.swap(j, k);
    }
    let residual = max_diff_mat(&a2, |i, j| if perm[i] == j { 1.0 } else { 0.0 }, false) / scale(s);
    let mut action: Box<dyn FnMut() + '_> = match stage {
        "plan" => Box::new(|| {
            black_box(<NativeBackend as Backend<f64>>::swap_rows_plan(&b, black_box(call), ParShape::Seq));
        }),
        "scratch" => Box::new(|| {
            black_box(<NativeBackend as Backend<f64>>::swap_rows_scratch(&b, black_box(&p)));
        }),
        "full_entry" => Box::new(|| {
            swap_rows(&b, a.as_mut(), &trans, Par::Seq);
        }),
        other => return Err(format!("unknown entry stage {other:?}")),
    };
    let samples = time_action(cfg, || action());
    Ok((samples, residual, residual <= cfg.tol, "{\"a\":[1,S]}".replace('S', &s.to_string())))
}

fn measure_luleaf(
    cfg: &TimingArgs,
    stage: &str,
    s: usize,
) -> Result<(Vec<u64>, f64, bool, String), String> {
    let b = NativeBackend;
    let input = Mat::from_fn(s, s, |i, j| {
        let base = if i == j {
            2.5 + 0.5 * (0.5 * (h(i, j, 37) + 1.0))
        } else {
            0.2 * h(i, j, 41)
        };
        if s > 1 && i == 1 && j == 0 { base + 4.0 } else { base }
    });
    let (expected_lu, expected_trans) = naive_lu(&input);
    let mut a = Mat::from_fn(s, s, |i, j| input[(i, j)]);
    let mut trans = vec![0usize; s];
    let call = LuLeafCall::new(s, s, 0, s, 1, a.col_stride());
    let p = <NativeBackend as Backend<f64>>::lu_leaf_plan(&b, call, ParShape::Seq);
    let req = <NativeBackend as Backend<f64>>::lu_leaf_scratch(&b, &p);
    let _mem = MemBuffer::new(req.caller_backed(1));
    let mut a2 = Mat::from_fn(s, s, |i, j| input[(i, j)]);
    let mut trans2 = vec![0usize; s];
    black_box(lu_leaf(&b, a2.as_mut(), 0, s, &mut trans2));
    let bad_trans = trans2 != expected_trans;
    let residual = max_diff_mat(&a2, |i, j| expected_lu[(i, j)], false) / scale(s)
        + if bad_trans { 1.0 } else { 0.0 };
    let mut action: Box<dyn FnMut() + '_> = match stage {
        "plan" => Box::new(|| {
            black_box(<NativeBackend as Backend<f64>>::lu_leaf_plan(&b, black_box(call), ParShape::Seq));
        }),
        "scratch" => Box::new(|| {
            black_box(<NativeBackend as Backend<f64>>::lu_leaf_scratch(&b, black_box(&p)));
        }),
        "full_entry" => Box::new(|| {
            black_box(lu_leaf(&b, a.as_mut(), 0, s, &mut trans));
        }),
        other => return Err(format!("unknown entry stage {other:?}")),
    };
    let samples = time_action(cfg, || action());
    Ok((samples, residual, residual <= cfg.tol, "{\"a\":[1,S]}".replace('S', &s.to_string())))
}

fn main() -> ExitCode {
    let cfg = match parse_timing_args() {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_f2: {e}");
            return ExitCode::from(2);
        }
    };
    if let Err(e) = truncate_out(cfg.out.as_deref()) {
        eprintln!("probe_f2: {e}");
        return ExitCode::from(2);
    }
    if let Some(p) = cfg.affinity_out.as_deref() {
        if let Err(e) = write_affinity_file(Path::new(p)) {
            eprintln!("probe_f2: {e}");
            return ExitCode::from(2);
        }
    }
    let cells = match parse_cells_file(Path::new(&cfg.cells_file), false) {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_f2: {e}");
            return ExitCode::from(2);
        }
    };
    let cands = match parse_candidates(&cfg.candidates) {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_f2: {e}");
            return ExitCode::from(2);
        }
    };
    let isa = detect_isa();
    for cell in &cells {
        let s = cell.m;
        for (cand_name, knob_value) in &cands {
            let measured = match cell.target.as_str() {
                "gemm" => measure_gemm(&cfg, knob_value, s),
                "gemmt" => measure_gemmt(&cfg, knob_value, s),
                "trsm" => measure_trsm(&cfg, knob_value, s),
                "swap_rows" => measure_swap(&cfg, knob_value, s),
                "lu_leaf" => measure_luleaf(&cfg, knob_value, s),
                other => Err(format!("unsupported primitive {other:?}")),
            };
            let (samples, residual, passed, strides) = match measured {
                Ok(v) => v,
                Err(e) => {
                    eprintln!("probe_f2: {e}");
                    return ExitCode::from(1);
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
                "{{\"primitive\":{},\"dtype\":\"f64\",\"m\":{},\"n\":{},\"k\":{},\"order\":{},\"group\":{},\"candidate\":{},\"knob_value\":{},\"width_requested\":1,\"width_effective\":1,\"layout_class\":\"col-major\",\"strides\":{},\"row_stride\":1,\"col_stride\":{},\"isa\":{},\"rep\":{},\"residual\":{residual_json},\"passed\":{passed},\"samples_ns\":[{samples_json}]}}",
                json_str(&cell.target),
                cell.m,
                cell.n,
                cell.k.unwrap_or(cell.m),
                json_str(&cell.order),
                json_str(&cell.group),
                json_str(cand_name),
                json_str(knob_value),
                strides,
                cell.m,
                json_str(&isa),
                cfg.rep,
            );
            if let Err(e) = write_row(cfg.out.as_deref(), &row) {
                eprintln!("probe_f2: {e}");
                return ExitCode::from(1);
            }
        }
    }
    ExitCode::SUCCESS
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn max_diff_mat_rejects_non_finite_entries() {
        let a = Mat::from_fn(2, 2, |i, j| if i == 0 && j == 0 { f64::NAN } else { 0.0 });
        let d = max_diff_mat(&a, |_, _| 0.0, false);
        assert!(!d.is_finite());
        assert!(!(d <= 1.0e-10));
    }
}
