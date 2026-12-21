//! Probe class K2: leaf kernels on colmat-next-rs (`potrf_leaf`, `lu_leaf`, `swap_rows`,
//! small `trsm`; #281).
//!
//! One call of each leaf primitive at the declared leaf sizes, with the plan and its scratch
//! built once per cell. The two declared arms are the native default leaf selection and the
//! forced scalar / in-place candidate selected through the `tuning` feature
//! (`COLMAT_FORCE_KERNEL`). `trsm_small` is the small-order triangular solve primitive: the
//! library has no separate small-trsm leaf entry, so the primitive itself is timed at leaf
//! sizes.

use colmat_core::{Backend, Conj, Mat, NativeBackend, Par, ParShape, c64};
use colmat_primitives::backend::{LuLeafCall, PotrfLeafCall, SwapRowsCall, TrsmCall};
use colmat_primitives::potrf::Regularization;
use colmat_primitives::tuning::{
    ENV_FORCE_KERNEL, HostCaps, LuLeafKernel, PotrfLeafKernel, TrsmKernel, TuningConfig,
    with_config,
};
use colmat_traits::ComplexField;
use dyn_stack::{MemBuffer, MemStack};
use next_probes::{
    TimingArgs, detect_isa, finite_abs_diff, json_str, measure_samples, parse_candidates,
    parse_cells_file, parse_timing_args, truncate_out, write_affinity_file, write_row,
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

fn copy_mat<T: Copy>(src: &Mat<T>) -> Mat<T> {
    Mat::from_fn(src.nrows(), src.ncols(), |i, j| src[(i, j)])
}

fn max_abs(a: &Mat<impl S>) -> f64 {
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

fn max_diff(a: &Mat<impl S>, want: &dyn Fn(usize, usize) -> C) -> f64 {
    let mut worst = 0.0f64;
    for j in 0..a.ncols() {
        for i in 0..a.nrows() {
            let got = a[(i, j)].get();
            let w = want(i, j);
            let d = finite_abs_diff(got.0, w.0).max(finite_abs_diff(got.1, w.1));
            if d > worst {
                worst = d;
            }
        }
    }
    worst
}

fn max_diff_pair(
    n: usize,
    got: &dyn Fn(usize, usize) -> C,
    want: &dyn Fn(usize, usize) -> C,
) -> f64 {
    let mut worst = 0.0f64;
    for j in 0..n {
        for i in 0..n {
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

fn tuning_for(knob_value: &str) -> Result<TuningConfig, String> {
    match knob_value {
        "default" => Ok(TuningConfig::default()),
        "candidate" => TuningConfig::parse_with(
            |var| {
                if var == ENV_FORCE_KERNEL {
                    Ok(Some(
                        "potrf_leaf:scalar,lu_leaf:scalar,swap_rows:default,trsm:in_place".to_owned(),
                    ))
                } else {
                    Ok(None)
                }
            },
            HostCaps::current(),
        )
        .map_err(|e| e.to_string()),
        other => Err(format!("unknown K2 candidate knob_value {other:?}")),
    }
}

struct Measured {
    samples: Vec<u64>,
    residual: f64,
    passed: bool,
    kernel: String,
    strides: String,
}

fn measure_cell<T: S>(
    cfg: &TimingArgs,
    target: &str,
    n: usize,
    tuning: TuningConfig,
) -> Result<Measured, String>
where
    NativeBackend: Backend<T>,
{
    let b = NativeBackend;
    let scale = (n.max(1) as f64) * (n.max(1) as f64).sqrt().max(1.0);
    let run = || -> Result<Measured, String> {
        match target {
            "potrf_leaf" => {
                let input = Mat::<T>::from_fn(n, n, |i, j| {
                    let v = if i == j {
                        (n as f64 + 2.0, 0.0)
                    } else if i > j {
                        (0.05 * h(i, j, 3), if T::COMPLEX { 0.05 * h(i, j, 4) } else { 0.0 })
                    } else {
                        (0.0, 0.0)
                    };
                    T::mk(v)
                });
                let call = PotrfLeafCall::new(n, 1, n as isize);
                let plan = <NativeBackend as Backend<T>>::potrf_leaf_plan(&b, call, ParShape::Seq);
                let kernel = if tuning.potrf_leaf == Some(PotrfLeafKernel::Scalar) {
                    "scalar"
                } else {
                    "simd"
                }
                .to_owned();
                let req = <NativeBackend as Backend<T>>::potrf_leaf_scratch(&b, &plan);
                let mut mem = MemBuffer::new(req.caller_backed(1));
                let mut a = copy_mat(&input);
                let samples = measure_samples(
                    cfg.prime_ms,
                    cfg.samples,
                    cfg.min_sample_ms,
                    cfg.max_samples,
                    || {
                        a = copy_mat(&input);
                        let t0 = Instant::now();
                        let r = <NativeBackend as Backend<T>>::potrf_leaf_run(
                            &b,
                            &plan,
                            a.as_mut(),
                            Regularization::default(),
                            Par::Seq,
                            MemStack::new(&mut mem),
                        );
                        let d = t0.elapsed();
                        black_box(r.is_ok());
                        d
                    },
                );
                let mut a2 = copy_mat(&input);
                let res = <NativeBackend as Backend<T>>::potrf_leaf_run(
                    &b,
                    &plan,
                    a2.as_mut(),
                    Regularization::default(),
                    Par::Seq,
                    MemStack::new(&mut mem),
                );
                let residual = if res.is_ok() {
                    max_diff_pair(
                        n,
                        &|i, j| {
                            if i < j {
                                return (0.0, 0.0);
                            }
                            let mut acc = (0.0, 0.0);
                            for p in 0..=j {
                                acc = cadd(
                                    acc,
                                    cmul(a2[(i, p)].get(), cconj(a2[(j, p)].get())),
                                );
                            }
                            acc
                        },
                        &|i, j| input[(i, j)].get(),
                    ) / scale
                } else {
                    f64::INFINITY
                };
                let want = max_abs(&input);
                let residual = residual / want.max(1.0);
                Ok(Measured {
                    samples,
                    residual,
                    passed: res.is_ok() && residual.is_finite() && residual <= cfg.tol,
                    kernel,
                    strides: format!("{{\"a\":[1,{n}]}}"),
                })
            }
            "lu_leaf" => {
                let input = Mat::<T>::from_fn(n, n, |i, j| {
                    let base = if i == j {
                        2.5 + 0.5 * (0.5 * (h(i, j, 37) + 1.0))
                    } else {
                        0.2 * h(i, j, 41)
                    };
                    let v = if T::COMPLEX {
                        (base, 0.2 * h(i, j, 43))
                    } else {
                        (base, 0.0)
                    };
                    T::mk(v)
                });
                let call = LuLeafCall::new(n, n, 0, n, 1, n as isize);
                let plan = <NativeBackend as Backend<T>>::lu_leaf_plan(&b, call, ParShape::Seq);
                let kernel = if T::NAME == "f64" && tuning.lu_leaf != Some(LuLeafKernel::Scalar) {
                    "simd"
                } else {
                    "scalar"
                }
                .to_owned();
                let req = <NativeBackend as Backend<T>>::lu_leaf_scratch(&b, &plan);
                let mut mem = MemBuffer::new(req.caller_backed(1));
                let mut trans = vec![0usize; n];
                let mut a = copy_mat(&input);
                let samples = measure_samples(
                    cfg.prime_ms,
                    cfg.samples,
                    cfg.min_sample_ms,
                    cfg.max_samples,
                    || {
                        a = copy_mat(&input);
                        trans.fill(0);
                        let t0 = Instant::now();
                        let r = <NativeBackend as Backend<T>>::lu_leaf_run(
                            &b,
                            &plan,
                            a.as_mut(),
                            0,
                            n,
                            &mut trans,
                            Par::Seq,
                            MemStack::new(&mut mem),
                        );
                        let d = t0.elapsed();
                        black_box(r);
                        d
                    },
                );
                let mut a2 = copy_mat(&input);
                let mut trans2 = vec![0usize; n];
                let _ = <NativeBackend as Backend<T>>::lu_leaf_run(
                    &b,
                    &plan,
                    a2.as_mut(),
                    0,
                    n,
                    &mut trans2,
                    Par::Seq,
                    MemStack::new(&mut mem),
                );
                let mut perm: Vec<usize> = (0..n).collect();
                for j in 0..n {
                    let k = j + trans2[j];
                    perm.swap(j, k);
                }
                let residual = max_diff_pair(
                    n,
                    &|i, j| {
                        let mut acc = (0.0, 0.0);
                        let top = i.min(j);
                        for p in 0..=top {
                            let l = if p == i { (1.0, 0.0) } else { a2[(i, p)].get() };
                            let u = a2[(p, j)].get();
                            acc = cadd(acc, cmul(l, u));
                        }
                        acc
                    },
                    &|i, j| input[(perm[i], j)].get(),
                ) / scale;
                let residual = residual / max_abs(&input).max(1.0);
                Ok(Measured {
                    samples,
                    residual,
                    passed: residual.is_finite() && residual <= cfg.tol,
                    kernel,
                    strides: format!("{{\"a\":[1,{n}]}}"),
                })
            }
            "swap_rows" => {
                let input = Mat::<T>::from_fn(n, n, |i, j| {
                    let v = (h(i, j, 51), if T::COMPLEX { h(i, j, 53) } else { 0.0 });
                    T::mk(v)
                });
                let trans: Vec<usize> = (0..n)
                    .map(|j| usize::from(j + 1 < n && j % 2 == 0))
                    .collect();
                let call = SwapRowsCall::new(n, n, n, 1, n as isize);
                let plan =
                    <NativeBackend as Backend<T>>::swap_rows_plan(&b, call, ParShape::Seq);
                let req = <NativeBackend as Backend<T>>::swap_rows_scratch(&b, &plan);
                let mut mem = MemBuffer::new(req.caller_backed(1));
                let mut a = copy_mat(&input);
                let samples = measure_samples(
                    cfg.prime_ms,
                    cfg.samples,
                    cfg.min_sample_ms,
                    cfg.max_samples,
                    || {
                        a = copy_mat(&input);
                        let t0 = Instant::now();
                        <NativeBackend as Backend<T>>::swap_rows_run(
                            &b,
                            &plan,
                            a.as_mut(),
                            &trans,
                            Par::Seq,
                            MemStack::new(&mut mem),
                        );
                        let d = t0.elapsed();
                        black_box(a[(0, 0)]);
                        d
                    },
                );
                let mut perm: Vec<usize> = (0..n).collect();
                for j in 0..n {
                    let k = j + trans[j];
                    perm.swap(j, k);
                }
                let residual = max_diff(&a, &|i, j| input[(perm[i], j)].get())
                    / scale
                    / max_abs(&input).max(1.0);
                Ok(Measured {
                    samples,
                    residual,
                    passed: residual.is_finite() && residual <= cfg.tol,
                    kernel: "default".to_owned(),
                    strides: format!("{{\"a\":[1,{n}]}}"),
                })
            }
            "trsm_small" => {
                let l = Mat::<T>::from_fn(n, n, |i, j| {
                    let v = if i > j {
                        (0.05 * h(i, j, 61), if T::COMPLEX { 0.05 * h(i, j, 63) } else { 0.0 })
                    } else if i == j {
                        (2.0 + 0.2 * (0.5 * (h(i, j, 67) + 1.0)), 0.0)
                    } else {
                        (0.0, 0.0)
                    };
                    T::mk(v)
                });
                let x_true = Mat::<T>::from_fn(n, n, |i, j| {
                    let v = (h(i, j, 71), if T::COMPLEX { h(i, j, 73) } else { 0.0 });
                    T::mk(v)
                });
                let mut rhs = Mat::<T>::from_fn(n, n, |i, j| {
                    let mut acc = (0.0, 0.0);
                    for p in 0..=i {
                        acc = cadd(acc, cmul(l[(i, p)].get(), x_true[(p, j)].get()));
                    }
                    T::mk(acc)
                });
                let call = TrsmCall::new(n, n, false, 1, n as isize);
                let plan = <NativeBackend as Backend<T>>::trsm_plan(&b, call, ParShape::Seq);
                let kernel = if tuning.trsm == Some(TrsmKernel::InPlace) {
                    "in_place"
                } else {
                    "staged"
                }
                .to_owned();
                let req = <NativeBackend as Backend<T>>::trsm_scratch(&b, &plan);
                let mut mem = MemBuffer::new(req.caller_backed(1));
                let rhs0 = copy_mat(&rhs);
                let samples = measure_samples(
                    cfg.prime_ms,
                    cfg.samples,
                    cfg.min_sample_ms,
                    cfg.max_samples,
                    || {
                        rhs = copy_mat(&rhs0);
                        let t0 = Instant::now();
                        <NativeBackend as Backend<T>>::trsm_run(
                            &b,
                            &plan,
                            l.as_ref(),
                            Conj::No,
                            rhs.as_mut(),
                            Par::Seq,
                            MemStack::new(&mut mem),
                        );
                        let d = t0.elapsed();
                        black_box(rhs[(0, 0)]);
                        d
                    },
                );
                let residual = max_diff(&rhs, &|i, j| x_true[(i, j)].get())
                    / scale
                    / max_abs(&x_true).max(1.0);
                Ok(Measured {
                    samples,
                    residual,
                    passed: residual.is_finite() && residual <= cfg.tol,
                    kernel,
                    strides: format!("{{\"l\":[1,{n}],\"c\":[1,{n}]}}"),
                })
            }
            other => Err(format!("unsupported K2 primitive {other:?}")),
        }
    };
    with_config(tuning, run)
}

fn main() -> ExitCode {
    let cfg = match parse_timing_args() {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_k2: {e}");
            return ExitCode::from(2);
        }
    };
    if let Err(e) = truncate_out(cfg.out.as_deref()) {
        eprintln!("probe_k2: {e}");
        return ExitCode::from(2);
    }
    if let Some(p) = cfg.affinity_out.as_deref() {
        if let Err(e) = write_affinity_file(Path::new(p)) {
            eprintln!("probe_k2: {e}");
            return ExitCode::from(2);
        }
    }
    let cells = match parse_cells_file(Path::new(&cfg.cells_file), true) {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_k2: {e}");
            return ExitCode::from(2);
        }
    };
    let cands = match parse_candidates(&cfg.candidates) {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_k2: {e}");
            return ExitCode::from(2);
        }
    };
    let isa = detect_isa();
    let width = cfg.width_requested;
    if width != 1 {
        eprintln!("probe_k2: leaf probes run on one thread, got width={width}");
        return ExitCode::from(2);
    }
    for cell in &cells {
        if cell.m != cell.n {
            eprintln!("probe_k2: leaf shapes are square, got m={} n={}", cell.m, cell.n);
            return ExitCode::from(2);
        }
        let n = cell.m;
        for (cand_name, knob_value) in &cands {
            let tuning = match tuning_for(knob_value) {
                Ok(t) => t,
                Err(e) => {
                    eprintln!("probe_k2: {e}");
                    return ExitCode::from(1);
                }
            };
            let measured = match cell.dtype.as_str() {
                "f64" => measure_cell::<f64>(&cfg, &cell.target, n, tuning),
                "c64" => measure_cell::<c64>(&cfg, &cell.target, n, tuning),
                other => Err(format!("unsupported dtype {other:?}")),
            };
            let m = match measured {
                Ok(v) => v,
                Err(e) => {
                    eprintln!("probe_k2: {e}");
                    return ExitCode::from(1);
                }
            };
            let samples_json = m
                .samples
                .iter()
                .map(|v| v.to_string())
                .collect::<Vec<_>>()
                .join(",");
            let residual_json = if m.residual.is_finite() {
                format!("{:.6e}", m.residual)
            } else {
                "null".to_owned()
            };
            let row = format!(
                "{{\"primitive\":{},\"dtype\":{},\"m\":{n},\"n\":{n},\"k\":null,\"order\":{},\"group\":{},\"candidate\":{},\"knob_value\":{},\"kernel\":{},\"width_requested\":{width},\"width_effective\":{width},\"layout_class\":\"col-major\",\"strides\":{},\"row_stride\":1,\"col_stride\":{n},\"isa\":{},\"rep\":{},\"residual\":{residual_json},\"passed\":{},\"samples_ns\":[{samples_json}]}}",
                json_str(&cell.target),
                json_str(&cell.dtype),
                json_str(&cell.order),
                json_str(&cell.group),
                json_str(cand_name),
                json_str(knob_value),
                json_str(&m.kernel),
                m.strides,
                json_str(&isa),
                cfg.rep,
                m.passed,
            );
            if let Err(e) = write_row(cfg.out.as_deref(), &row) {
                eprintln!("probe_k2: {e}");
                return ExitCode::from(1);
            }
        }
    }
    ExitCode::SUCCESS
}
