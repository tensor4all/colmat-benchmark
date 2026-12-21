//! Probe class F1: driver call counts on colmat-next-rs (`probe-counters`, #100).
//!
//! Counting only, no timing: one public `llt_in_place` / `lu_in_place` call per cell is wrapped
//! in `colmat_primitives::probe::record` and its deterministic counters are emitted as a raw row.

use colmat_core::{Backend, Mat, NativeBackend, Par, ParShape, c64};
use colmat_lapack::cholesky::{llt_in_place, llt_in_place_scratch};
use colmat_lapack::lu::{lu_in_place, lu_in_place_scratch};
use colmat_primitives::probe::record;
use colmat_traits::ComplexField;
use dyn_stack::{MemBuffer, MemStack};
use next_probes::{detect_isa, write_row};
use std::process::ExitCode;

type C = (f64, f64);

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

fn lu_value(i: usize, j: usize) -> C {
    (h(i, j, 1), h(i, j, 2))
}

fn llt_value(i: usize, j: usize, n: usize) -> C {
    if i == j {
        (n as f64 + 1.0, 0.0)
    } else if i > j {
        (h(i, j, 3), h(i, j, 4))
    } else {
        (h(j, i, 3), -h(j, i, 4))
    }
}

fn cadd(a: C, b: C) -> C {
    (a.0 + b.0, a.1 + b.1)
}
fn cmul(a: C, b: C) -> C {
    (a.0 * b.0 - a.1 * b.1, a.0 * b.1 + a.1 * b.0)
}
fn conj(a: C) -> C {
    (a.0, -a.1)
}
fn abs(a: C) -> f64 {
    a.0.hypot(a.1)
}

fn check_x(n: usize, complex: bool) -> Vec<C> {
    (0..n)
        .map(|i| (h(i, 0, 5), if complex { h(i, 0, 6) } else { 0.0 }))
        .collect()
}

fn scaled(v: &[C], n: usize, a: &dyn Fn(usize, usize) -> C, x: &[C], eps: f64) -> f64 {
    let norm_a = (0..n)
        .map(|i| (0..n).map(|j| abs(a(i, j))).sum::<f64>())
        .fold(0.0, f64::max);
    let norm_x = x.iter().map(|&v| abs(v)).fold(0.0, f64::max);
    let norm_v = v.iter().map(|&v| abs(v)).fold(0.0, f64::max);
    norm_v / (n.max(1) as f64 * norm_a * norm_x * eps)
}

fn lu_residual(
    n: usize,
    a: &dyn Fn(usize, usize) -> C,
    f: &dyn Fn(usize, usize) -> C,
    perm: &[usize],
    complex: bool,
    eps: f64,
) -> f64 {
    let x = check_x(n, complex);
    let y: Vec<C> = (0..n)
        .map(|i| (i..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(f(i, j), x[j]))))
        .collect();
    let v: Vec<C> = (0..n)
        .map(|i| {
            let ly = (0..i).fold(y[i], |s, j| cadd(s, cmul(f(i, j), y[j])));
            let pa = (0..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(a(perm[i], j), x[j])));
            (pa.0 - ly.0, pa.1 - ly.1)
        })
        .collect();
    scaled(&v, n, a, &x, eps)
}

fn llt_residual(
    n: usize,
    a: &dyn Fn(usize, usize) -> C,
    f: &dyn Fn(usize, usize) -> C,
    complex: bool,
    eps: f64,
) -> f64 {
    let x = check_x(n, complex);
    let y: Vec<C> = (0..n)
        .map(|i| (i..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(conj(f(j, i)), x[j]))))
        .collect();
    let v: Vec<C> = (0..n)
        .map(|i| {
            let ly = (0..=i).fold((0.0, 0.0), |s, j| cadd(s, cmul(f(i, j), y[j])));
            let ax = (0..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(a(i, j), x[j])));
            (ax.0 - ly.0, ax.1 - ly.1)
        })
        .collect();
    scaled(&v, n, a, &x, eps)
}

trait S: ComplexField + Copy
where
    NativeBackend: Backend<Self>,
{
    const NAME: &'static str;
    const COMPLEX: bool;
    fn mk(v: C) -> Self;
    fn get(self) -> C;
}

impl S for f64 {
    const NAME: &'static str = "f64";
    const COMPLEX: bool = false;
    fn mk(v: C) -> Self {
        v.0
    }
    fn get(self) -> C {
        (self, 0.0)
    }
}

impl S for c64 {
    const NAME: &'static str = "c64";
    const COMPLEX: bool = true;
    fn mk(v: C) -> Self {
        c64::new(v.0, v.1)
    }
    fn get(self) -> C {
        (self.re, self.im)
    }
}

fn run<T: S + ComplexField>(
    driver: &str,
    n: usize,
    width: usize,
    rep: usize,
    isa: &str,
    out: Option<&str>,
) -> Result<(), String>
where
    NativeBackend: Backend<T>,
{
    let eps = f64::EPSILON;
    let mut row = String::new();
    let (residual, passed, counters) = if driver == "llt" {
        let value = |i: usize, j: usize| {
            let v = llt_value(i, j, n);
            if T::COMPLEX { v } else { (v.0, 0.0) }
        };
        let src = Mat::<T>::from_fn(n, n, |i, j| T::mk(value(i, j)));
        let mut a = src.clone();
        let par = ParShape::Seq;
        let req = llt_in_place_scratch::<T, NativeBackend>(&NativeBackend, n, a.col_stride(), par);
        let mut mem = MemBuffer::new(req.caller_backed(1));
        let (res, counts) = record(|| {
            llt_in_place(
                &NativeBackend,
                a.as_mut(),
                Default::default(),
                Par::Seq,
                MemStack::new(&mut mem),
            )
        });
        let passed = res.is_ok();
        let residual = if passed {
            llt_residual(
                n,
                &value,
                &|i, j| a[(i, j)].get(),
                T::COMPLEX,
                eps,
            )
        } else {
            f64::INFINITY
        };
        let passed = passed && residual.is_finite() && residual <= 100.0;
        (
            residual,
            passed,
            (
                counts.runs.total(),
                counts.plans.total() + counts.driver_plans,
                counts.scratch_queries.total(),
                counts.stack_checks + counts.plan_checks,
                counts.dispatches,
            ),
        )
    } else {
        let value = |i: usize, j: usize| {
            let v = lu_value(i, j);
            if T::COMPLEX { v } else { (v.0, 0.0) }
        };
        let src = Mat::<T>::from_fn(n, n, |i, j| T::mk(value(i, j)));
        let mut a = src.clone();
        let mut perm = vec![0usize; n];
        let mut perm_inv = vec![0usize; n];
        let req = lu_in_place_scratch::<T, NativeBackend>(
            &NativeBackend,
            n,
            n,
            a.col_stride(),
            ParShape::Seq,
        );
        let mut mem = MemBuffer::new(req.caller_backed(1));
        let ((), counts) = record(|| {
            let _ = lu_in_place(
                &NativeBackend,
                a.as_mut(),
                &mut perm,
                &mut perm_inv,
                Par::Seq,
                MemStack::new(&mut mem),
            );
        });
        let residual = lu_residual(
            n,
            &value,
            &|i, j| a[(i, j)].get(),
            &perm,
            T::COMPLEX,
            eps,
        );
        let passed = residual.is_finite() && residual <= 100.0;
        (
            residual,
            passed,
            (
                counts.runs.total(),
                counts.plans.total() + counts.driver_plans,
                counts.scratch_queries.total(),
                counts.stack_checks + counts.plan_checks,
                counts.dispatches,
            ),
        )
    };
    let (calls, plan_builds, scratch_queries, validations, dispatches) = counters;
    let strides = format!("{{\"a\":[1,{n}]}}");
    let residual_json = if residual.is_finite() {
        format!("{residual:.6e}")
    } else {
        "null".to_owned()
    };
    row.push_str(&format!(
        "{{\"driver\":{},\"dtype\":{},\"m\":{n},\"n\":{n},\"k\":null,\"width_requested\":{width},\"width_effective\":{width},\"order\":\"f\",\"group\":\"scaling-check\",\"isa\":{},\"strides\":{strides},\"row_stride\":1,\"col_stride\":{n},\"layout_class\":\"col-major\",\"rep\":{rep},\"counters\":{{\"calls\":{calls},\"plan_builds\":{plan_builds},\"scratch_queries\":{scratch_queries},\"validations\":{validations},\"dispatches\":{dispatches}}},\"residual\":{residual_json},\"passed\":{passed}}}",
        next_probes::json_str(driver),
        next_probes::json_str(T::NAME),
        next_probes::json_str(isa),
    ));
    write_row(out, &row)
}

fn main() -> ExitCode {
    let mut args = std::env::args().skip(1);
    let mut cells_file: Option<String> = None;
    let mut rep = 0usize;
    let mut out: Option<String> = None;
    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--cells-file" => cells_file = args.next(),
            "--rep" => rep = args.next().and_then(|s| s.parse().ok()).unwrap_or(0),
            "--out" => out = args.next(),
            "--help" | "-h" => {
                eprintln!("usage: probe_f1 --cells-file FILE [--rep R] [--out JSONL]");
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("probe_f1: unknown option {other}");
                return ExitCode::from(2);
            }
        }
    }
    let Some(cells_file) = cells_file else {
        eprintln!("probe_f1: --cells-file is required");
        return ExitCode::from(2);
    };
    if let Err(e) = next_probes::truncate_out(out.as_deref()) {
        eprintln!("probe_f1: {e}");
        return ExitCode::from(2);
    }
    let isa = detect_isa();
    let text = match std::fs::read_to_string(&cells_file) {
        Ok(t) => t,
        Err(e) => {
            eprintln!("probe_f1: open {cells_file}: {e}");
            return ExitCode::from(2);
        }
    };
    for (lineno, line) in text.lines().enumerate() {
        let t = line.trim();
        if t.is_empty() || t.starts_with('#') {
            continue;
        }
        let cols: Vec<&str> = t.split('\t').collect();
        if cols.len() != 5 {
            eprintln!("{}:{}: expected 5 columns (driver, dtype, m, n, width)", cells_file, lineno + 1);
            return ExitCode::from(2);
        }
        let driver = cols[0];
        let dtype = cols[1];
        let m: usize = cols[2].parse().unwrap_or_else(|_| {
            eprintln!("bad m at line {}", lineno + 1);
            std::process::exit(2);
        });
        let n: usize = cols[3].parse().unwrap_or_else(|_| {
            eprintln!("bad n at line {}", lineno + 1);
            std::process::exit(2);
        });
        let width: usize = cols[4].parse().unwrap_or(1);
        if m != n {
            eprintln!("probe_f1: drivers are square, got m={m} n={n}");
            return ExitCode::from(2);
        }
        let res = match (dtype, driver) {
            ("f64", "llt") => run::<f64>("llt", n, width, rep, &isa, out.as_deref()),
            ("f64", "lu") => run::<f64>("lu", n, width, rep, &isa, out.as_deref()),
            ("c64", "llt") => run::<c64>("llt", n, width, rep, &isa, out.as_deref()),
            ("c64", "lu") => run::<c64>("lu", n, width, rep, &isa, out.as_deref()),
            _ => Err(format!("unsupported driver/dtype {driver}/{dtype}")),
        };
        if let Err(e) = res {
            eprintln!("probe_f1: {e}");
            return ExitCode::from(1);
        }
    }
    ExitCode::SUCCESS
}
