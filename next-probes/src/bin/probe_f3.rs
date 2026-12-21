//! Probe class F3: scratch bounds on colmat-next-rs (#281).
//!
//! For each declared `(target, dtype, shape, width)` cell:
//! - times the scratch-bound query (`matmul_scratch`, `trsm_scratch`, `llt_in_place_scratch`,
//!   `lu_in_place_scratch`), which is the bound computation time;
//! - reports the requested `scratch_bytes` (`ScratchReq::caller_backed`) against the actual
//!   `scratch_high_water_bytes` measured with the dual-sentinel `MemStack` scan;
//! - verifies the numerical result once against a reference.

use colmat_base::utils::team::with_team;
use colmat_core::{Accum, Backend, Conj, Mat, NativeBackend, Par, c64};
use colmat_lapack::cholesky::llt_in_place_scratch;
use colmat_lapack::lu::lu_in_place_scratch;
use colmat_primitives::matmul::{matmul_scratch, matmul_with_scratch};
use colmat_primitives::trsm::{Triangular, trsm_scratch, trsm_with_scratch};
use colmat_traits::ComplexField;
use next_probes::{
    TimingArgs, detect_isa, finite_abs_diff, json_str, measure_samples, measure_scratch_high_water,
    parse_candidates, parse_timing_args, truncate_out, write_affinity_file, write_row,
};
use std::hint::black_box;
use std::path::Path;
use std::process::ExitCode;
use std::time::Instant;

type C = (f64, f64);

fn cadd(a: C, b: C) -> C {
    (a.0 + b.0, a.1 + b.1)
}
fn cmul(a: C, b: C) -> C {
    (a.0 * b.0 - a.1 * b.1, a.0 * b.1 + a.1 * b.0)
}
fn cconj(a: C) -> C {
    (a.0, -a.1)
}
fn cabs(a: C) -> f64 {
    a.0.hypot(a.1)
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

trait S: ComplexField + Copy {
    const COMPLEX: bool;
    fn mk(v: C) -> Self;
    fn get(self) -> C;
}

impl S for f64 {
    const COMPLEX: bool = false;
    fn mk(v: C) -> Self {
        v.0
    }
    fn get(self) -> C {
        (self, 0.0)
    }
}

impl S for c64 {
    const COMPLEX: bool = true;
    fn mk(v: C) -> Self {
        c64::new(v.0, v.1)
    }
    fn get(self) -> C {
        (self.re, self.im)
    }
}

fn copy_mat<T: Copy>(src: &Mat<T>) -> Mat<T> {
    Mat::from_fn(src.nrows(), src.ncols(), |i, j| src[(i, j)])
}

fn max_abs<T: S>(a: &Mat<T>) -> f64 {
    let mut m = 0.0f64;
    for j in 0..a.ncols() {
        for i in 0..a.nrows() {
            let v = cabs(a[(i, j)].get());
            if v > m {
                m = v;
            }
        }
    }
    m
}

fn max_diff_pair(
    rows: usize,
    cols: usize,
    got: &dyn Fn(usize, usize) -> C,
    want: &dyn Fn(usize, usize) -> C,
) -> f64 {
    let mut worst = 0.0f64;
    for j in 0..cols {
        for i in 0..rows {
            let g = got(i, j);
            let w = want(i, j);
            let d = finite_abs_diff(g.0, w.0).max(finite_abs_diff(g.1, w.1));
            if d > worst {
                worst = d;
            }
        }
    }
    worst
}

struct Row {
    residual: f64,
    passed: bool,
    scratch_bytes: usize,
    high_water: usize,
    samples: Vec<u64>,
    strides: String,
}

fn measure_with_par<T: S>(
    cfg: &TimingArgs,
    target_kind: &str,
    target: &str,
    m: usize,
    n: usize,
    k: usize,
    mut par: Par<'_>,
) -> Result<Row, String>
where
    NativeBackend: Backend<T>,
{
    let b = NativeBackend;
    let shape = par.shape();
    let degree = shape.degree().max(1);
    match (target_kind, target) {
        ("primitive", "gemm") => {
            let a0 = Mat::<T>::from_fn(m, k, |i, j| {
                T::mk((h(i, j, 11), if T::COMPLEX { h(i, j, 13) } else { 0.0 }))
            });
            let b0 = Mat::<T>::from_fn(k, n, |i, j| {
                T::mk((h(i, j, 17), if T::COMPLEX { h(i, j, 19) } else { 0.0 }))
            });
            let c0 = Mat::<T>::from_fn(m, n, |_, _| T::mk((0.0, 0.0)));
            let c_ref = Mat::<T>::from_fn(m, n, |i, j| {
                let mut acc = (0.0, 0.0);
                for p in 0..k {
                    acc = cadd(acc, cmul(a0[(i, p)].get(), b0[(p, j)].get()));
                }
                T::mk(acc)
            });
            let query = || matmul_scratch::<T, NativeBackend>(&b, m, n, k, shape);
            let req = query();
            let stack_req = req.caller_backed(degree);
            let scratch_bytes = stack_req.size_bytes();
            let samples = measure_samples(
                cfg.prime_ms,
                cfg.samples,
                cfg.min_sample_ms,
                cfg.max_samples,
                || {
                    let t0 = Instant::now();
                    let r = query();
                    let d = t0.elapsed();
                    black_box(r);
                    d
                },
            );
            let mut a = copy_mat(&a0);
            let mut rhs = copy_mat(&b0);
            let mut c = copy_mat(&c0);
            let (_, high_water) = measure_scratch_high_water(stack_req, |stack| {
                a = copy_mat(&a0);
                rhs = copy_mat(&b0);
                c = copy_mat(&c0);
                matmul_with_scratch(
                    &b,
                    c.as_mut(),
                    Accum::Replace,
                    a.as_ref(),
                    Conj::No,
                    rhs.as_ref(),
                    Conj::No,
                    T::mk((1.0, 0.0)),
                    par.reborrow(),
                    stack,
                );
            });
            let scale = max_abs(&c_ref).max(1.0) * m.max(n).max(k) as f64;
            let residual = max_diff_pair(
                m,
                n,
                &|i, j| c[(i, j)].get(),
                &|i, j| c_ref[(i, j)].get(),
            ) / scale;
            let passed = residual.is_finite()
                && residual <= cfg.tol
                && high_water <= scratch_bytes;
            Ok(Row {
                residual,
                passed,
                scratch_bytes,
                high_water,
                samples,
                strides: format!("{{\"a\":[1,{m}],\"b\":[1,{k}],\"c\":[1,{m}]}}"),
            })
        }
        ("primitive", "trsm") => {
            let order = m;
            let nrhs = n;
            let l0 = Mat::<T>::from_fn(order, order, |i, j| {
                let v = if i > j {
                    (0.05 * h(i, j, 23), if T::COMPLEX { 0.05 * h(i, j, 29) } else { 0.0 })
                } else if i == j {
                    (2.0 + 0.2 * (0.5 * (h(i, j, 31) + 1.0)), 0.0)
                } else {
                    (0.0, 0.0)
                };
                T::mk(v)
            });
            let x_true = Mat::<T>::from_fn(order, nrhs, |i, j| {
                T::mk((h(i, j, 37), if T::COMPLEX { h(i, j, 41) } else { 0.0 }))
            });
            let rhs0 = Mat::<T>::from_fn(order, nrhs, |i, j| {
                let mut acc = (0.0, 0.0);
                for p in 0..=i {
                    acc = cadd(acc, cmul(l0[(i, p)].get(), x_true[(p, j)].get()));
                }
                T::mk(acc)
            });
            let query = || {
                trsm_scratch::<T, NativeBackend>(
                    &b,
                    Triangular::Lower,
                    order,
                    nrhs,
                    (1, order as isize),
                    shape,
                )
            };
            let req = query();
            let stack_req = req.caller_backed(degree);
            let scratch_bytes = stack_req.size_bytes();
            let samples = measure_samples(
                cfg.prime_ms,
                cfg.samples,
                cfg.min_sample_ms,
                cfg.max_samples,
                || {
                    let t0 = Instant::now();
                    let r = query();
                    let d = t0.elapsed();
                    black_box(r);
                    d
                },
            );
            let l = copy_mat(&l0);
            let mut rhs = copy_mat(&rhs0);
            let (_, high_water) = measure_scratch_high_water(stack_req, |stack| {
                rhs = copy_mat(&rhs0);
                trsm_with_scratch(
                    &b,
                    l.as_ref(),
                    Triangular::Lower,
                    Conj::No,
                    rhs.as_mut(),
                    par.reborrow(),
                    stack,
                );
            });
            let scale = max_abs(&x_true).max(1.0) * order.max(nrhs) as f64;
            let residual = max_diff_pair(
                order,
                nrhs,
                &|i, j| rhs[(i, j)].get(),
                &|i, j| x_true[(i, j)].get(),
            ) / scale;
            let passed = residual.is_finite()
                && residual <= cfg.tol
                && high_water <= scratch_bytes;
            Ok(Row {
                residual,
                passed,
                scratch_bytes,
                high_water,
                samples,
                strides: format!("{{\"l\":[1,{order}],\"c\":[1,{order}]}}"),
            })
        }
        ("driver", "llt") => {
            let order = m;
            let input = Mat::<T>::from_fn(order, order, |i, j| {
                let v = if i == j {
                    (order as f64 + 2.0, 0.0)
                } else if i > j {
                    (0.05 * h(i, j, 43), if T::COMPLEX { 0.05 * h(i, j, 47) } else { 0.0 })
                } else {
                    (0.0, 0.0)
                };
                T::mk(v)
            });
            let query = || {
                llt_in_place_scratch::<T, NativeBackend>(&b, order, order as isize, shape)
            };
            let req = query();
            let stack_req = req.caller_backed(degree);
            let scratch_bytes = stack_req.size_bytes();
            let samples = measure_samples(
                cfg.prime_ms,
                cfg.samples,
                cfg.min_sample_ms,
                cfg.max_samples,
                || {
                    let t0 = Instant::now();
                    let r = query();
                    let d = t0.elapsed();
                    black_box(r);
                    d
                },
            );
            let mut a = copy_mat(&input);
            let (_, high_water) = measure_scratch_high_water(stack_req, |stack| {
                a = copy_mat(&input);
                let _ = colmat_lapack::cholesky::llt_in_place(
                    &b,
                    a.as_mut(),
                    Default::default(),
                    par.reborrow(),
                    stack,
                );
            });
            let scale = max_abs(&input).max(1.0) * order as f64;
            let residual = max_diff_pair(
                order,
                order,
                &|i, j| {
                    if i < j {
                        return (0.0, 0.0);
                    }
                    let mut acc = (0.0, 0.0);
                    for p in 0..=j {
                        acc = cadd(acc, cmul(a[(i, p)].get(), cconj(a[(j, p)].get())));
                    }
                    acc
                },
                &|i, j| input[(i, j)].get(),
            ) / scale;
            let passed = residual.is_finite()
                && residual <= cfg.tol
                && high_water <= scratch_bytes;
            Ok(Row {
                residual,
                passed,
                scratch_bytes,
                high_water,
                samples,
                strides: format!("{{\"a\":[1,{order}]}}"),
            })
        }
        ("driver", "lu") => {
            let order = m;
            let input = Mat::<T>::from_fn(order, order, |i, j| {
                let base = if i == j {
                    2.5 + 0.5 * (0.5 * (h(i, j, 53) + 1.0))
                } else {
                    0.2 * h(i, j, 59)
                };
                let v = if T::COMPLEX {
                    (base, 0.2 * h(i, j, 61))
                } else {
                    (base, 0.0)
                };
                T::mk(v)
            });
            let query = || {
                lu_in_place_scratch::<T, NativeBackend>(&b, order, order, order as isize, shape)
            };
            let req = query();
            let stack_req = req.caller_backed(degree);
            let scratch_bytes = stack_req.size_bytes();
            let samples = measure_samples(
                cfg.prime_ms,
                cfg.samples,
                cfg.min_sample_ms,
                cfg.max_samples,
                || {
                    let t0 = Instant::now();
                    let r = query();
                    let d = t0.elapsed();
                    black_box(r);
                    d
                },
            );
            let mut a = copy_mat(&input);
            let mut perm = vec![0usize; order];
            let mut perm_inv = vec![0usize; order];
            let (_, high_water) = measure_scratch_high_water(stack_req, |stack| {
                a = copy_mat(&input);
                perm.fill(0);
                perm_inv.fill(0);
                let _ = colmat_lapack::lu::lu_in_place(
                    &b,
                    a.as_mut(),
                    &mut perm,
                    &mut perm_inv,
                    par.reborrow(),
                    stack,
                );
            });
            let scale = max_abs(&input).max(1.0) * order as f64;
            let residual = max_diff_pair(
                order,
                order,
                &|i, j| {
                    let mut acc = (0.0, 0.0);
                    let top = i.min(j);
                    for p in 0..=top {
                        let l = if p == i { (1.0, 0.0) } else { a[(i, p)].get() };
                        let u = a[(p, j)].get();
                        acc = cadd(acc, cmul(l, u));
                    }
                    acc
                },
                &|i, j| input[(perm[i], j)].get(),
            ) / scale;
            let passed = residual.is_finite()
                && residual <= cfg.tol
                && high_water <= scratch_bytes;
            Ok(Row {
                residual,
                passed,
                scratch_bytes,
                high_water,
                samples,
                strides: format!("{{\"a\":[1,{order}]}}"),
            })
        }
        (kind, target) => Err(format!("unsupported F3 target {kind}/{target}")),
    }
}

fn measure_cell<T: S>(
    cfg: &TimingArgs,
    target_kind: &str,
    target: &str,
    m: usize,
    n: usize,
    k: usize,
    width: usize,
) -> Result<Row, String>
where
    NativeBackend: Backend<T>,
{
    if width <= 1 {
        measure_with_par::<T>(cfg, target_kind, target, m, n, k, Par::Seq)
    } else {
        with_team(width, |par| {
            measure_with_par::<T>(cfg, target_kind, target, m, n, k, par)
        })
    }
}

fn main() -> ExitCode {
    let cfg = match parse_timing_args() {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_f3: {e}");
            return ExitCode::from(2);
        }
    };
    if let Err(e) = truncate_out(cfg.out.as_deref()) {
        eprintln!("probe_f3: {e}");
        return ExitCode::from(2);
    }
    if let Some(p) = cfg.affinity_out.as_deref() {
        if let Err(e) = write_affinity_file(Path::new(p)) {
            eprintln!("probe_f3: {e}");
            return ExitCode::from(2);
        }
    }
    let text = match std::fs::read_to_string(&cfg.cells_file) {
        Ok(t) => t,
        Err(e) => {
            eprintln!("probe_f3: open {}: {e}", cfg.cells_file);
            return ExitCode::from(2);
        }
    };
    let cands = match parse_candidates(&cfg.candidates) {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_f3: {e}");
            return ExitCode::from(2);
        }
    };
    let isa = detect_isa();
    let width = cfg.width_requested;
    for (lineno, line) in text.lines().enumerate() {
        let t = line.trim();
        if t.is_empty() || t.starts_with('#') {
            continue;
        }
        let cols: Vec<&str> = t.split('\t').collect();
        if cols.len() != 8 {
            eprintln!(
                "{}:{}: expected 8 columns (kind, target, dtype, m, n, k, order, group)",
                cfg.cells_file,
                lineno + 1
            );
            return ExitCode::from(2);
        }
        let kind = cols[0];
        let target = cols[1];
        let dtype = cols[2];
        let m: usize = cols[3].parse().unwrap_or_else(|_| {
            eprintln!("bad m at line {}", lineno + 1);
            std::process::exit(2);
        });
        let n: usize = cols[4].parse().unwrap_or_else(|_| {
            eprintln!("bad n at line {}", lineno + 1);
            std::process::exit(2);
        });
        let k: usize = cols[5].parse().unwrap_or_else(|_| {
            eprintln!("bad k at line {}", lineno + 1);
            std::process::exit(2);
        });
        let order = cols[6];
        let group = cols[7];
        for (cand_name, knob_value) in &cands {
            let measured = match dtype {
                "f64" => measure_cell::<f64>(&cfg, kind, target, m, n, k, width),
                "c64" => measure_cell::<c64>(&cfg, kind, target, m, n, k, width),
                other => Err(format!("unsupported dtype {other:?}")),
            };
            let row = match measured {
                Ok(v) => v,
                Err(e) => {
                    eprintln!("probe_f3: {e}");
                    return ExitCode::from(1);
                }
            };
            let samples_json = row
                .samples
                .iter()
                .map(|v| v.to_string())
                .collect::<Vec<_>>()
                .join(",");
            let residual_json = if row.residual.is_finite() {
                format!("{:.6e}", row.residual)
            } else {
                "null".to_owned()
            };
            let target_field = if kind == "driver" {
                format!("\"driver\":{}", json_str(target))
            } else {
                format!("\"primitive\":{}", json_str(target))
            };
            let row_json = format!(
                "{{{target_field},\"dtype\":{},\"m\":{m},\"n\":{n},\"k\":{k},\"order\":{},\"group\":{},\"candidate\":{},\"knob_value\":{},\"width_requested\":{width},\"width_effective\":{width},\"layout_class\":\"col-major\",\"strides\":{},\"row_stride\":1,\"col_stride\":{m},\"isa\":{},\"rep\":{},\"scratch_bytes\":{},\"counters\":{{\"scratch_bytes\":{},\"scratch_high_water_bytes\":{}}},\"residual\":{residual_json},\"passed\":{},\"samples_ns\":[{samples_json}]}}",
                json_str(dtype),
                json_str(order),
                json_str(group),
                json_str(cand_name),
                json_str(knob_value),
                row.strides,
                json_str(&isa),
                cfg.rep,
                row.scratch_bytes,
                row.scratch_bytes,
                row.high_water,
                row.passed,
            );
            if let Err(e) = write_row(cfg.out.as_deref(), &row_json) {
                eprintln!("probe_f3: {e}");
                return ExitCode::from(1);
            }
        }
    }
    ExitCode::SUCCESS
}
