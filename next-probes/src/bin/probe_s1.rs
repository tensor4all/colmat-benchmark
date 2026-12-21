//! Probe class S1: GEMM kernel route from `trace-plans` (counting only, #59/#101).
//!
//! One public `matmul_with_scratch` call per cell is wrapped in `trace::record` and
//! `probe::record`; each traced `GemmPlan` names its kernel family and its team tile grid, so the
//! per-tile route counters add the grid's tiles under that kernel.

use colmat_base::utils::team::with_team;
use colmat_core::{Accum, Backend, Conj, GemmPath, GemmPlan, MatMut, MatRef, NativeBackend, Par};
use colmat_primitives::matmul::{matmul_scratch, matmul_with_scratch};
use colmat_primitives::probe::record as probe_record;
use colmat_primitives::trace::{Primitive, record as trace_record};
use colmat_traits::ComplexField;
use dyn_stack::{MemBuffer, MemStack};
use next_probes::{
    detect_isa, json_str, truncate_out, write_affinity_file, write_row,
};
use std::collections::BTreeMap;
use std::path::Path;
use std::process::ExitCode;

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

fn path_name(path: GemmPath) -> &'static str {
    match path {
        GemmPath::Generic => "generic",
        GemmPath::NanoGemm => "nano_gemm",
        GemmPath::T4aGemm => "t4a_gemm",
        GemmPath::X86Avx2 => "x86_avx2",
        GemmPath::X86Avx512 => "x86_avx512",
        _ => "unknown",
    }
}

fn fill<T: ComplexField>(v: &mut [T], rows: usize, cols: usize, rs: isize, cs: isize, salt: u64) {
    for j in 0..cols {
        for i in 0..rows {
            let off = (i as isize * rs + j as isize * cs) as usize;
            v[off] = T::from_f64_impl(h(i, j, salt));
        }
    }
}

fn run_cell<T: ComplexField + Copy>(
    dtype: &str,
    m: usize,
    n: usize,
    k: usize,
    order: &str,
    width: usize,
    rep: usize,
    isa: &str,
    out: Option<&str>,
) -> Result<(), String>
where
    NativeBackend: Backend<T>,
{
    let (a_rs, a_cs, b_rs, b_cs, c_rs, c_cs, layout, strides) = match order {
        "f" => (
            1isize,
            m as isize,
            1isize,
            k as isize,
            1isize,
            m as isize,
            "col-major",
            format!("{{\"a\":[1,{m}],\"b\":[1,{k}],\"c\":[1,{m}]}}"),
        ),
        "c" => (
            k as isize,
            1isize,
            n as isize,
            1isize,
            n as isize,
            1isize,
            "row-major",
            format!("{{\"a\":[{k},1],\"b\":[{n},1],\"c\":[{n},1]}}"),
        ),
        other => return Err(format!("unsupported order {other:?}")),
    };
    let mut a = vec![T::zero_impl(); m * k];
    let mut b = vec![T::zero_impl(); k * n];
    let mut c = vec![T::zero_impl(); m * n];
    fill(&mut a, m, k, a_rs, a_cs, 11);
    fill(&mut b, k, n, b_rs, b_cs, 23);

    let (counts, plans) = trace_record(|| {
        let ((), counts) = probe_record(|| {
            let shape = if width <= 1 {
                colmat_core::ParShape::Seq
            } else {
                colmat_core::ParShape::team(width)
            };
            let req = matmul_scratch::<T, NativeBackend>(&NativeBackend, m, n, k, shape);
            let mut mem = MemBuffer::new(req.caller_backed(shape.degree()));
            let c_ptr = c.as_mut_ptr();
            let a_ptr = a.as_ptr();
            let b_ptr = b.as_ptr();
            let one = T::one_impl();
            // SAFETY: buffers are valid for the shapes and strides for the whole call.
            unsafe {
                let c_mut = MatMut::from_raw_parts_mut(c_ptr, m, n, c_rs, c_cs);
                let a_ref = MatRef::from_raw_parts(a_ptr, m, k, a_rs, a_cs);
                let b_ref = MatRef::from_raw_parts(b_ptr, k, n, b_rs, b_cs);
                if width <= 1 {
                    matmul_with_scratch(
                        &NativeBackend,
                        c_mut,
                        Accum::Replace,
                        a_ref,
                        Conj::No,
                        b_ref,
                        Conj::No,
                        one,
                        Par::Seq,
                        MemStack::new(&mut mem),
                    );
                } else {
                    with_team(width, |mut par| {
                        matmul_with_scratch(
                            &NativeBackend,
                            c_mut,
                            Accum::Replace,
                            a_ref,
                            Conj::No,
                            b_ref,
                            Conj::No,
                            one,
                            par.reborrow(),
                            MemStack::new(&mut mem),
                        );
                    });
                }
            }
        });
        counts
    });

    let mut routes: BTreeMap<String, u64> = BTreeMap::new();
    let mut calls = 0u64;
    for plan in &plans {
        if plan.primitive() != Primitive::Gemm {
            continue;
        }
        if let Some(gp) = plan.plan::<GemmPlan>() {
            calls += 1;
            let (gr, gc) = gp.grid();
            let tiles = (gr.max(1) * gc.max(1)) as u64;
            *routes.entry(path_name(gp.path()).to_owned()).or_insert(0) += tiles;
        }
    }
    let passed = calls >= 1 && !routes.is_empty();
    let kernel = if routes.is_empty() {
        "none".to_owned()
    } else {
        routes.keys().cloned().collect::<Vec<_>>().join("+")
    };
    let routes_json = routes
        .iter()
        .map(|(k, v)| format!("{}:{}", json_str(k), v))
        .collect::<Vec<_>>()
        .join(",");
    let row = format!(
        "{{\"primitive\":\"gemm\",\"dtype\":{},\"m\":{m},\"n\":{n},\"k\":{k},\"order\":{},\"group\":\"route-buckets\",\"candidate\":\"auto-route\",\"knob_value\":\"auto\",\"kernel\":{},\"width_requested\":{width},\"width_effective\":{width},\"layout_class\":{},\"strides\":{strides},\"row_stride\":{c_rs},\"col_stride\":{c_cs},\"isa\":{},\"rep\":{rep},\"counters\":{{\"calls\":{calls},\"dispatches\":{},\"routes\":{{{routes_json}}}}},\"residual\":null,\"passed\":{passed}}}",
        json_str(dtype),
        json_str(order),
        json_str(&kernel),
        json_str(layout),
        json_str(isa),
        counts.dispatches,
    );
    write_row(out, &row)
}

fn main() -> ExitCode {
    let mut args = std::env::args().skip(1);
    let mut cells_file: Option<String> = None;
    let mut rep = 0usize;
    let mut out: Option<String> = None;
    let mut affinity_out: Option<String> = None;
    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--cells-file" => cells_file = args.next(),
            "--rep" => rep = args.next().and_then(|s| s.parse().ok()).unwrap_or(0),
            "--out" => out = args.next(),
            "--affinity-out" => affinity_out = args.next(),
            "--help" | "-h" => {
                eprintln!("usage: probe_s1 --cells-file FILE [--rep R] [--out JSONL] [--affinity-out FILE]");
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("probe_s1: unknown option {other}");
                return ExitCode::from(2);
            }
        }
    }
    let Some(cells_file) = cells_file else {
        eprintln!("probe_s1: --cells-file is required");
        return ExitCode::from(2);
    };
    if let Err(e) = truncate_out(out.as_deref()) {
        eprintln!("probe_s1: {e}");
        return ExitCode::from(2);
    }
    if let Some(p) = affinity_out.as_deref() {
        if let Err(e) = write_affinity_file(Path::new(p)) {
            eprintln!("probe_s1: {e}");
            return ExitCode::from(2);
        }
    }
    let text = match std::fs::read_to_string(&cells_file) {
        Ok(t) => t,
        Err(e) => {
            eprintln!("probe_s1: open {cells_file}: {e}");
            return ExitCode::from(2);
        }
    };
    let isa = detect_isa();
    for (lineno, line) in text.lines().enumerate() {
        let t = line.trim();
        if t.is_empty() || t.starts_with('#') {
            continue;
        }
        let cols: Vec<&str> = t.split('\t').collect();
        if cols.len() != 8 {
            eprintln!("{}:{}: expected 8 columns (primitive, dtype, m, n, k, order, group, width)", cells_file, lineno + 1);
            return ExitCode::from(2);
        }
        let dtype = cols[1];
        let m: usize = cols[2].parse().unwrap_or_else(|_| std::process::exit(2));
        let n: usize = cols[3].parse().unwrap_or_else(|_| std::process::exit(2));
        let k: usize = cols[4].parse().unwrap_or_else(|_| std::process::exit(2));
        let order = cols[5];
        let width: usize = cols[7].parse().unwrap_or(1);
        let res = match dtype {
            "f64" => run_cell::<f64>(dtype, m, n, k, order, width, rep, &isa, out.as_deref()),
            "f32" => run_cell::<f32>(dtype, m, n, k, order, width, rep, &isa, out.as_deref()),
            other => Err(format!("unsupported dtype {other:?}")),
        };
        if let Err(e) = res {
            eprintln!("probe_s1: {e}");
            return ExitCode::from(1);
        }
    }
    ExitCode::SUCCESS
}
