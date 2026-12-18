//! Probe class C: deterministic backend conformance contract probe (`C-contract`, #267/#281).
//!
//! Counting-only (no timing, CI-safe). For every declared `(target, dtype, m, n, k, width)` cell:
//! - Counts heap allocations during a warm call via a `#[global_allocator]` wrapper;
//! - Measures `scratch_bytes` and `scratch_high_water_bytes` (dual-sentinel `MemStack` scan for
//!   `llt`/`lu` drivers; 0/0 for `gemm`/`trsm` which take no `MemStack` in `colmat`);
//! - Checks bitwise same-width repeatability (`run1 == run2` bit-for-bit);
//! - Checks numerical correctness against reference (`width == 1`) and cross-width agreement
//!   (`width > 1` against `width == 1`);
//! - Reads `XINUSE` on x86_64 after the call to verify clean upper vector state.

#![allow(clippy::needless_range_loop)]

#[path = "../probe_common.rs"]
mod probe_common;

use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::cholesky::llt::factor as llt_factor;
use colmat::linalg::lu::partial_pivoting::factor as lu_factor;
use colmat::linalg::matmul::matmul;
use colmat::linalg::triangular_solve::solve_lower_triangular_in_place;
use colmat::{Accum, MatMut, MatRef, Par, ParShape};
use num_complex::Complex64;
use probe_common::{
    build_lower_tri_c64, build_lower_tri_f64, build_spd_c64, build_spd_f64, check_gemm_c64,
    check_gemm_f64, check_trsm_c64, check_trsm_f64, detect_isa, fill_c64, fill_f64, js,
    llt_residual, lu_residual, measure_scratch_high_water, read_xinuse, reference_gemm_c64,
    reference_gemm_f64, xinuse_upper_dirty, MatrixLayout, Order,
};
use std::alloc::{GlobalAlloc, Layout, System};
use std::fs::File;
use std::io::{self, BufRead, BufReader, Write};
use std::path::PathBuf;
use std::process::ExitCode;
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};

struct CountingAlloc;

static COUNTING: AtomicBool = AtomicBool::new(false);
static ALLOCATIONS: AtomicUsize = AtomicUsize::new(0);

unsafe impl GlobalAlloc for CountingAlloc {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        if COUNTING.load(Ordering::Relaxed) {
            ALLOCATIONS.fetch_add(1, Ordering::Relaxed);
        }
        unsafe { System.alloc(layout) }
    }

    unsafe fn alloc_zeroed(&self, layout: Layout) -> *mut u8 {
        if COUNTING.load(Ordering::Relaxed) {
            ALLOCATIONS.fetch_add(1, Ordering::Relaxed);
        }
        unsafe { System.alloc_zeroed(layout) }
    }

    unsafe fn realloc(&self, ptr: *mut u8, layout: Layout, new_size: usize) -> *mut u8 {
        if COUNTING.load(Ordering::Relaxed) {
            ALLOCATIONS.fetch_add(1, Ordering::Relaxed);
        }
        unsafe { System.realloc(ptr, layout, new_size) }
    }

    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
        unsafe { System.dealloc(ptr, layout) }
    }
}

#[global_allocator]
static GLOBAL: CountingAlloc = CountingAlloc;

fn count_allocs(mut f: impl FnMut()) -> usize {
    ALLOCATIONS.store(0, Ordering::SeqCst);
    COUNTING.store(true, Ordering::SeqCst);
    f();
    COUNTING.store(false, Ordering::SeqCst);
    ALLOCATIONS.load(Ordering::SeqCst)
}

fn with_width<R: Send>(width: usize, f: impl Send + FnOnce(Par<'_>) -> R) -> Result<R, String> {
    if width == 0 {
        return Err("width must be >= 1".to_owned());
    }
    if width == 1 {
        return Ok(f(Par::Seq));
    }
    #[cfg(feature = "fork-team")]
    {
        Ok(colmat::team::with_team(width, f))
    }
    #[cfg(not(feature = "fork-team"))]
    {
        Err(format!(
            "cannot run width={width}: fbench built without 'fork-team'"
        ))
    }
}

fn par_shape_for(width: usize) -> ParShape {
    if width <= 1 {
        ParShape::Seq
    } else {
        #[cfg(feature = "fork-team")]
        {
            ParShape::team(width)
        }
        #[cfg(not(feature = "fork-team"))]
        {
            ParShape::Seq
        }
    }
}

fn f64_slice_eq_bits(a: &[f64], b: &[f64]) -> bool {
    a.len() == b.len()
        && a.iter()
            .zip(b.iter())
            .all(|(x, y)| x.to_bits() == y.to_bits())
}

fn c64_slice_eq_bits(a: &[Complex64], b: &[Complex64]) -> bool {
    a.len() == b.len()
        && a.iter()
            .zip(b.iter())
            .all(|(x, y)| x.re.to_bits() == y.re.to_bits() && x.im.to_bits() == y.im.to_bits())
}

fn max_rel_diff_f64(a: &[f64], b: &[f64]) -> f64 {
    let mut norm_sq = 0.0_f64;
    let mut max_diff = 0.0_f64;
    for (&x, &y) in a.iter().zip(b.iter()) {
        if !x.is_finite() || !y.is_finite() {
            return f64::INFINITY;
        }
        max_diff = max_diff.max((x - y).abs());
        norm_sq += y * y;
    }
    max_diff / norm_sq.sqrt().max(1.0)
}

fn max_rel_diff_c64(a: &[Complex64], b: &[Complex64]) -> f64 {
    let mut norm_sq = 0.0_f64;
    let mut max_diff = 0.0_f64;
    for (&x, &y) in a.iter().zip(b.iter()) {
        if !x.re.is_finite() || !x.im.is_finite() || !y.re.is_finite() || !y.im.is_finite() {
            return f64::INFINITY;
        }
        max_diff = max_diff.max((x - y).norm());
        norm_sq += y.norm_sqr();
    }
    max_diff / norm_sq.sqrt().max(1.0)
}

#[derive(Clone, Debug)]
struct CellSpec {
    kind: String,   // "primitive" or "driver"
    target: String, // "gemm", "trsm", "llt", "lu"
    dtype: String,  // "f64" or "c64"
    m: usize,
    n: usize,
    k: Option<usize>,
    width: usize,
    tol: f64,
}

#[derive(Debug)]
struct ContractOutcome {
    allocations: usize,
    scratch_bytes: usize,
    scratch_high_water_bytes: usize,
    bitwise_repeatable: bool,
    cross_width_ok: bool,
    high_water_within_bound: bool,
    upper_vector_clean: bool,
    xinuse: Option<u64>,
    residual: f64,
    passed: bool,
    strides_json: String,
    error: Option<String>,
}

fn run_gemm_f64_contract(cell: &CellSpec) -> Result<ContractOutcome, String> {
    let m = cell.m;
    let n = cell.n;
    let k = cell.k.ok_or("gemm requires k")?;
    let la = MatrixLayout::new(m, k, Order::F, 0);
    let lb = MatrixLayout::new(k, n, Order::F, 0);
    let lc = MatrixLayout::new(m, n, Order::F, 0);
    let a = fill_f64(la, 11);
    let b = fill_f64(lb, 13);
    let c_ref = reference_gemm_f64(m, n, k, &a, la, &b, lb, lc);

    let mut c_seq = vec![0.0_f64; lc.len];
    {
        let a_ref = unsafe { MatRef::from_raw_parts(a.as_ptr(), m, k, la.row_stride, la.col_stride) };
        let b_ref = unsafe { MatRef::from_raw_parts(b.as_ptr(), k, n, lb.row_stride, lb.col_stride) };
        let c_mut =
            unsafe { MatMut::from_raw_parts_mut(c_seq.as_mut_ptr(), m, n, lc.row_stride, lc.col_stride) };
        matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, Par::Seq);
    }

    let (allocations, c1, c2, xinuse) = with_width(cell.width, |mut par| {
        let mut c1 = vec![0.0_f64; lc.len];
        let mut c2 = vec![0.0_f64; lc.len];
        let a_ref = unsafe { MatRef::from_raw_parts(a.as_ptr(), m, k, la.row_stride, la.col_stride) };
        let b_ref = unsafe { MatRef::from_raw_parts(b.as_ptr(), k, n, lb.row_stride, lb.col_stride) };

        // Warm-up (initializes thread-local tables outside counted interval).
        {
            let c_mut = unsafe {
                MatMut::from_raw_parts_mut(c1.as_mut_ptr(), m, n, lc.row_stride, lc.col_stride)
            };
            matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, par.reborrow());
        }
        c1.fill(0.0);
        let allocs = count_allocs(|| {
            let c_mut = unsafe {
                MatMut::from_raw_parts_mut(c1.as_mut_ptr(), m, n, lc.row_stride, lc.col_stride)
            };
            matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, par.reborrow());
        });
        let xin = read_xinuse();
        {
            let c_mut = unsafe {
                MatMut::from_raw_parts_mut(c2.as_mut_ptr(), m, n, lc.row_stride, lc.col_stride)
            };
            matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, par.reborrow());
        }
        (allocs, c1, c2, xin)
    })?;

    let (ref_ok, ref_res) = check_gemm_f64(m, n, k, &c1, &c_ref, lc, cell.tol);
    let cw_res = max_rel_diff_f64(&c1, &c_seq);
    let cw_limit = cell.tol * m.max(n).max(k).max(1) as f64;
    let cross_width_ok = ref_ok && cw_res.is_finite() && cw_res <= cw_limit;
    let bitwise_repeatable = f64_slice_eq_bits(&c1, &c2);
    let upper_vector_clean = !xinuse.map(xinuse_upper_dirty).unwrap_or(false);
    let passed = allocations == 0 && bitwise_repeatable && cross_width_ok;
    let error = if passed {
        None
    } else {
        Some(format!(
            "contract failed: allocs={allocations} repeat={bitwise_repeatable} cw_ok={cross_width_ok} xinuse_clean={upper_vector_clean}"
        ))
    };
    Ok(ContractOutcome {
        allocations,
        scratch_bytes: 0,
        scratch_high_water_bytes: 0,
        bitwise_repeatable,
        cross_width_ok,
        high_water_within_bound: true,
        upper_vector_clean,
        xinuse,
        residual: ref_res.max(cw_res),
        passed,
        strides_json: format!(
            "{{\"a\":[{},{}],\"b\":[{},{}],\"c\":[{},{}]}}",
            la.row_stride, la.col_stride, lb.row_stride, lb.col_stride, lc.row_stride, lc.col_stride
        ),
        error,
    })
}

fn run_gemm_c64_contract(cell: &CellSpec) -> Result<ContractOutcome, String> {
    let m = cell.m;
    let n = cell.n;
    let k = cell.k.ok_or("gemm requires k")?;
    let la = MatrixLayout::new(m, k, Order::F, 0);
    let lb = MatrixLayout::new(k, n, Order::F, 0);
    let lc = MatrixLayout::new(m, n, Order::F, 0);
    let a = fill_c64(la, 17);
    let b = fill_c64(lb, 19);
    let c_ref = reference_gemm_c64(m, n, k, &a, la, &b, lb, lc);

    let mut c_seq = vec![Complex64::new(0.0, 0.0); lc.len];
    {
        let a_ref = unsafe { MatRef::from_raw_parts(a.as_ptr(), m, k, la.row_stride, la.col_stride) };
        let b_ref = unsafe { MatRef::from_raw_parts(b.as_ptr(), k, n, lb.row_stride, lb.col_stride) };
        let c_mut =
            unsafe { MatMut::from_raw_parts_mut(c_seq.as_mut_ptr(), m, n, lc.row_stride, lc.col_stride) };
        matmul(
            c_mut,
            Accum::Replace,
            a_ref,
            b_ref,
            Complex64::new(1.0, 0.0),
            Par::Seq,
        );
    }

    let (allocations, c1, c2, xinuse) = with_width(cell.width, |mut par| {
        let mut c1 = vec![Complex64::new(0.0, 0.0); lc.len];
        let mut c2 = vec![Complex64::new(0.0, 0.0); lc.len];
        let a_ref = unsafe { MatRef::from_raw_parts(a.as_ptr(), m, k, la.row_stride, la.col_stride) };
        let b_ref = unsafe { MatRef::from_raw_parts(b.as_ptr(), k, n, lb.row_stride, lb.col_stride) };
        {
            let c_mut = unsafe {
                MatMut::from_raw_parts_mut(c1.as_mut_ptr(), m, n, lc.row_stride, lc.col_stride)
            };
            matmul(
                c_mut,
                Accum::Replace,
                a_ref,
                b_ref,
                Complex64::new(1.0, 0.0),
                par.reborrow(),
            );
        }
        c1.fill(Complex64::new(0.0, 0.0));
        let allocs = count_allocs(|| {
            let c_mut = unsafe {
                MatMut::from_raw_parts_mut(c1.as_mut_ptr(), m, n, lc.row_stride, lc.col_stride)
            };
            matmul(
                c_mut,
                Accum::Replace,
                a_ref,
                b_ref,
                Complex64::new(1.0, 0.0),
                par.reborrow(),
            );
        });
        let xin = read_xinuse();
        {
            let c_mut = unsafe {
                MatMut::from_raw_parts_mut(c2.as_mut_ptr(), m, n, lc.row_stride, lc.col_stride)
            };
            matmul(
                c_mut,
                Accum::Replace,
                a_ref,
                b_ref,
                Complex64::new(1.0, 0.0),
                par.reborrow(),
            );
        }
        (allocs, c1, c2, xin)
    })?;

    let (ref_ok, ref_res) = check_gemm_c64(m, n, k, &c1, &c_ref, lc, cell.tol);
    let cw_res = max_rel_diff_c64(&c1, &c_seq);
    let cw_limit = cell.tol * m.max(n).max(k).max(1) as f64;
    let cross_width_ok = ref_ok && cw_res.is_finite() && cw_res <= cw_limit;
    let bitwise_repeatable = c64_slice_eq_bits(&c1, &c2);
    let upper_vector_clean = !xinuse.map(xinuse_upper_dirty).unwrap_or(false);
    let passed = allocations == 0 && bitwise_repeatable && cross_width_ok;
    let error = if passed {
        None
    } else {
        Some(format!(
            "contract failed: allocs={allocations} repeat={bitwise_repeatable} cw_ok={cross_width_ok} xinuse_clean={upper_vector_clean}"
        ))
    };
    Ok(ContractOutcome {
        allocations,
        scratch_bytes: 0,
        scratch_high_water_bytes: 0,
        bitwise_repeatable,
        cross_width_ok,
        high_water_within_bound: true,
        upper_vector_clean,
        xinuse,
        residual: ref_res.max(cw_res),
        passed,
        strides_json: format!(
            "{{\"a\":[{},{}],\"b\":[{},{}],\"c\":[{},{}]}}",
            la.row_stride, la.col_stride, lb.row_stride, lb.col_stride, lc.row_stride, lc.col_stride
        ),
        error,
    })
}

fn run_trsm_f64_contract(cell: &CellSpec) -> Result<ContractOutcome, String> {
    let m = cell.m;
    let n = cell.n;
    let ll = MatrixLayout::new(m, m, Order::F, 0);
    let lx = MatrixLayout::new(m, n, Order::F, 0);
    let l = build_lower_tri_f64(ll);
    let b_orig = fill_f64(lx, 23);

    let mut x_seq = b_orig.clone();
    {
        let l_ref = unsafe { MatRef::from_raw_parts(l.as_ptr(), m, m, ll.row_stride, ll.col_stride) };
        let x_mut =
            unsafe { MatMut::from_raw_parts_mut(x_seq.as_mut_ptr(), m, n, lx.row_stride, lx.col_stride) };
        solve_lower_triangular_in_place(l_ref, x_mut, Par::Seq);
    }

    let (allocations, x1, x2, xinuse) = with_width(cell.width, |mut par| {
        let mut x1 = b_orig.clone();
        let mut x2 = b_orig.clone();
        let l_ref = unsafe { MatRef::from_raw_parts(l.as_ptr(), m, m, ll.row_stride, ll.col_stride) };
        {
            let x_mut = unsafe {
                MatMut::from_raw_parts_mut(x1.as_mut_ptr(), m, n, lx.row_stride, lx.col_stride)
            };
            solve_lower_triangular_in_place(l_ref, x_mut, par.reborrow());
        }
        x1.copy_from_slice(&b_orig);
        let allocs = count_allocs(|| {
            let x_mut = unsafe {
                MatMut::from_raw_parts_mut(x1.as_mut_ptr(), m, n, lx.row_stride, lx.col_stride)
            };
            solve_lower_triangular_in_place(l_ref, x_mut, par.reborrow());
        });
        let xin = read_xinuse();
        {
            let x_mut = unsafe {
                MatMut::from_raw_parts_mut(x2.as_mut_ptr(), m, n, lx.row_stride, lx.col_stride)
            };
            solve_lower_triangular_in_place(l_ref, x_mut, par.reborrow());
        }
        (allocs, x1, x2, xin)
    })?;

    let (ref_ok, ref_res) = check_trsm_f64(m, n, &l, ll, &x1, &b_orig, lx, cell.tol);
    let cw_res = max_rel_diff_f64(&x1, &x_seq);
    let cw_limit = cell.tol * m.max(n).max(1) as f64;
    let cross_width_ok = ref_ok && cw_res.is_finite() && cw_res <= cw_limit;
    let bitwise_repeatable = f64_slice_eq_bits(&x1, &x2);
    let upper_vector_clean = !xinuse.map(xinuse_upper_dirty).unwrap_or(false);
    let passed = allocations == 0 && bitwise_repeatable && cross_width_ok;
    let error = if passed {
        None
    } else {
        Some(format!(
            "contract failed: allocs={allocations} repeat={bitwise_repeatable} cw_ok={cross_width_ok} xinuse_clean={upper_vector_clean}"
        ))
    };
    Ok(ContractOutcome {
        allocations,
        scratch_bytes: 0,
        scratch_high_water_bytes: 0,
        bitwise_repeatable,
        cross_width_ok,
        high_water_within_bound: true,
        upper_vector_clean,
        xinuse,
        residual: ref_res.max(cw_res),
        passed,
        strides_json: format!(
            "{{\"l\":[{},{}],\"c\":[{},{}]}}",
            ll.row_stride, ll.col_stride, lx.row_stride, lx.col_stride
        ),
        error,
    })
}

fn run_trsm_c64_contract(cell: &CellSpec) -> Result<ContractOutcome, String> {
    let m = cell.m;
    let n = cell.n;
    let ll = MatrixLayout::new(m, m, Order::F, 0);
    let lx = MatrixLayout::new(m, n, Order::F, 0);
    let l = build_lower_tri_c64(ll);
    let b_orig = fill_c64(lx, 29);

    let mut x_seq = b_orig.clone();
    {
        let l_ref = unsafe { MatRef::from_raw_parts(l.as_ptr(), m, m, ll.row_stride, ll.col_stride) };
        let x_mut =
            unsafe { MatMut::from_raw_parts_mut(x_seq.as_mut_ptr(), m, n, lx.row_stride, lx.col_stride) };
        solve_lower_triangular_in_place(l_ref, x_mut, Par::Seq);
    }

    let (allocations, x1, x2, xinuse) = with_width(cell.width, |mut par| {
        let mut x1 = b_orig.clone();
        let mut x2 = b_orig.clone();
        let l_ref = unsafe { MatRef::from_raw_parts(l.as_ptr(), m, m, ll.row_stride, ll.col_stride) };
        {
            let x_mut = unsafe {
                MatMut::from_raw_parts_mut(x1.as_mut_ptr(), m, n, lx.row_stride, lx.col_stride)
            };
            solve_lower_triangular_in_place(l_ref, x_mut, par.reborrow());
        }
        x1.copy_from_slice(&b_orig);
        let allocs = count_allocs(|| {
            let x_mut = unsafe {
                MatMut::from_raw_parts_mut(x1.as_mut_ptr(), m, n, lx.row_stride, lx.col_stride)
            };
            solve_lower_triangular_in_place(l_ref, x_mut, par.reborrow());
        });
        let xin = read_xinuse();
        {
            let x_mut = unsafe {
                MatMut::from_raw_parts_mut(x2.as_mut_ptr(), m, n, lx.row_stride, lx.col_stride)
            };
            solve_lower_triangular_in_place(l_ref, x_mut, par.reborrow());
        }
        (allocs, x1, x2, xin)
    })?;

    let (ref_ok, ref_res) = check_trsm_c64(m, n, &l, ll, &x1, &b_orig, lx, cell.tol);
    let cw_res = max_rel_diff_c64(&x1, &x_seq);
    let cw_limit = cell.tol * m.max(n).max(1) as f64;
    let cross_width_ok = ref_ok && cw_res.is_finite() && cw_res <= cw_limit;
    let bitwise_repeatable = c64_slice_eq_bits(&x1, &x2);
    let upper_vector_clean = !xinuse.map(xinuse_upper_dirty).unwrap_or(false);
    let passed = allocations == 0 && bitwise_repeatable && cross_width_ok;
    let error = if passed {
        None
    } else {
        Some(format!(
            "contract failed: allocs={allocations} repeat={bitwise_repeatable} cw_ok={cross_width_ok} xinuse_clean={upper_vector_clean}"
        ))
    };
    Ok(ContractOutcome {
        allocations,
        scratch_bytes: 0,
        scratch_high_water_bytes: 0,
        bitwise_repeatable,
        cross_width_ok,
        high_water_within_bound: true,
        upper_vector_clean,
        xinuse,
        residual: ref_res.max(cw_res),
        passed,
        strides_json: format!(
            "{{\"l\":[{},{}],\"c\":[{},{}]}}",
            ll.row_stride, ll.col_stride, lx.row_stride, lx.col_stride
        ),
        error,
    })
}

fn run_llt_f64_contract(cell: &CellSpec) -> Result<ContractOutcome, String> {
    let n = cell.m;
    let layout = MatrixLayout::new(n, n, Order::F, 0);
    let a_orig = build_spd_f64(layout);
    let req = llt_factor::cholesky_in_place_scratch::<f64>(
        n,
        par_shape_for(cell.width),
        Default::default(),
    );

    let mut a_seq = a_orig.clone();
    {
        let mut mem = MemBuffer::new(llt_factor::cholesky_in_place_scratch::<f64>(
            n,
            ParShape::Seq,
            Default::default(),
        ));
        let a_mut = unsafe {
            MatMut::from_raw_parts_mut(a_seq.as_mut_ptr(), n, n, layout.row_stride, layout.col_stride)
        };
        llt_factor::cholesky_in_place(
            a_mut,
            Default::default(),
            Par::Seq,
            MemStack::new(&mut mem),
            Default::default(),
        )
        .map_err(|e| format!("llt seq failed: {e}"))?;
    }

    let (allocations, a1, a2, scratch_bytes, high_water, xinuse) =
        with_width(cell.width, |mut par| {
            let mut mem = MemBuffer::new(req);
            let mut a1 = a_orig.clone();
            let mut a2 = a_orig.clone();
            {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a1.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                llt_factor::cholesky_in_place(
                    a_mut,
                    Default::default(),
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                )
                .expect("llt warmup");
            }
            a1.copy_from_slice(&a_orig);
            let allocs = count_allocs(|| {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a1.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                llt_factor::cholesky_in_place(
                    a_mut,
                    Default::default(),
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                )
                .expect("llt counted");
            });
            let xin = read_xinuse();
            {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a2.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                llt_factor::cholesky_in_place(
                    a_mut,
                    Default::default(),
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                )
                .expect("llt repeat");
            }
            let mut tmp = a_orig.clone();
            let (sb, hw) = measure_scratch_high_water(req, |stack| {
                tmp.copy_from_slice(&a_orig);
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        tmp.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                llt_factor::cholesky_in_place(
                    a_mut,
                    Default::default(),
                    par.reborrow(),
                    stack,
                    Default::default(),
                )
                .expect("llt hw");
            });
            (allocs, a1, a2, sb, hw, xin)
        })?;

    let drv_res = llt_residual(
        n,
        &|i, j| (a_orig[layout.offset(i, j)], 0.0),
        &|i, j| (a1[layout.offset(i, j)], 0.0),
        false,
    );
    let cw_res = max_rel_diff_f64(&a1, &a_seq);
    let cw_limit = cell.tol * n.max(1) as f64;
    let cross_width_ok =
        drv_res.is_finite() && drv_res <= 100.0 && cw_res.is_finite() && cw_res <= cw_limit;
    let bitwise_repeatable = f64_slice_eq_bits(&a1, &a2);
    let high_water_within_bound = high_water <= scratch_bytes;
    let upper_vector_clean = !xinuse.map(xinuse_upper_dirty).unwrap_or(false);
    let passed = allocations == 0
        && bitwise_repeatable
        && cross_width_ok
        && high_water_within_bound;
    let error = if passed {
        None
    } else {
        Some(format!(
            "contract failed: allocs={allocations} repeat={bitwise_repeatable} cw_ok={cross_width_ok} hw={high_water}/{scratch_bytes} xinuse_clean={upper_vector_clean}"
        ))
    };
    Ok(ContractOutcome {
        allocations,
        scratch_bytes,
        scratch_high_water_bytes: high_water,
        bitwise_repeatable,
        cross_width_ok,
        high_water_within_bound,
        upper_vector_clean,
        xinuse,
        residual: cw_res,
        passed,
        strides_json: format!("{{\"a\":[{},{}]}}", layout.row_stride, layout.col_stride),
        error,
    })
}

fn run_llt_c64_contract(cell: &CellSpec) -> Result<ContractOutcome, String> {
    let n = cell.m;
    let layout = MatrixLayout::new(n, n, Order::F, 0);
    let a_orig = build_spd_c64(layout);
    let req = llt_factor::cholesky_in_place_scratch::<Complex64>(
        n,
        par_shape_for(cell.width),
        Default::default(),
    );

    let mut a_seq = a_orig.clone();
    {
        let mut mem = MemBuffer::new(llt_factor::cholesky_in_place_scratch::<Complex64>(
            n,
            ParShape::Seq,
            Default::default(),
        ));
        let a_mut = unsafe {
            MatMut::from_raw_parts_mut(a_seq.as_mut_ptr(), n, n, layout.row_stride, layout.col_stride)
        };
        llt_factor::cholesky_in_place(
            a_mut,
            Default::default(),
            Par::Seq,
            MemStack::new(&mut mem),
            Default::default(),
        )
        .map_err(|e| format!("llt c64 seq failed: {e}"))?;
    }

    let (allocations, a1, a2, scratch_bytes, high_water, xinuse) =
        with_width(cell.width, |mut par| {
            let mut mem = MemBuffer::new(req);
            let mut a1 = a_orig.clone();
            let mut a2 = a_orig.clone();
            {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a1.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                llt_factor::cholesky_in_place(
                    a_mut,
                    Default::default(),
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                )
                .expect("llt c64 warmup");
            }
            a1.copy_from_slice(&a_orig);
            let allocs = count_allocs(|| {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a1.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                llt_factor::cholesky_in_place(
                    a_mut,
                    Default::default(),
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                )
                .expect("llt c64 counted");
            });
            let xin = read_xinuse();
            {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a2.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                llt_factor::cholesky_in_place(
                    a_mut,
                    Default::default(),
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                )
                .expect("llt c64 repeat");
            }
            let mut tmp = a_orig.clone();
            let (sb, hw) = measure_scratch_high_water(req, |stack| {
                tmp.copy_from_slice(&a_orig);
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        tmp.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                llt_factor::cholesky_in_place(
                    a_mut,
                    Default::default(),
                    par.reborrow(),
                    stack,
                    Default::default(),
                )
                .expect("llt c64 hw");
            });
            (allocs, a1, a2, sb, hw, xin)
        })?;

    let drv_res = llt_residual(
        n,
        &|i, j| {
            let v = a_orig[layout.offset(i, j)];
            (v.re, v.im)
        },
        &|i, j| {
            let v = a1[layout.offset(i, j)];
            (v.re, v.im)
        },
        true,
    );
    let cw_res = max_rel_diff_c64(&a1, &a_seq);
    let cw_limit = cell.tol * n.max(1) as f64;
    let cross_width_ok =
        drv_res.is_finite() && drv_res <= 100.0 && cw_res.is_finite() && cw_res <= cw_limit;
    let bitwise_repeatable = c64_slice_eq_bits(&a1, &a2);
    let high_water_within_bound = high_water <= scratch_bytes;
    let upper_vector_clean = !xinuse.map(xinuse_upper_dirty).unwrap_or(false);
    let passed = allocations == 0
        && bitwise_repeatable
        && cross_width_ok
        && high_water_within_bound;
    let error = if passed {
        None
    } else {
        Some(format!(
            "contract failed: allocs={allocations} repeat={bitwise_repeatable} cw_ok={cross_width_ok} hw={high_water}/{scratch_bytes} xinuse_clean={upper_vector_clean}"
        ))
    };
    Ok(ContractOutcome {
        allocations,
        scratch_bytes,
        scratch_high_water_bytes: high_water,
        bitwise_repeatable,
        cross_width_ok,
        high_water_within_bound,
        upper_vector_clean,
        xinuse,
        residual: cw_res,
        passed,
        strides_json: format!("{{\"a\":[{},{}]}}", layout.row_stride, layout.col_stride),
        error,
    })
}

fn run_lu_f64_contract(cell: &CellSpec) -> Result<ContractOutcome, String> {
    let n = cell.m;
    let layout = MatrixLayout::new(n, n, Order::F, 0);
    let a_orig = fill_f64(layout, 1);
    let req = lu_factor::lu_in_place_scratch::<usize, f64>(
        n,
        n,
        par_shape_for(cell.width),
        Default::default(),
    );

    let mut a_seq = a_orig.clone();
    {
        let mut perm = vec![0usize; n];
        let mut perm_inv = vec![0usize; n];
        let mut mem = MemBuffer::new(lu_factor::lu_in_place_scratch::<usize, f64>(
            n,
            n,
            ParShape::Seq,
            Default::default(),
        ));
        let a_mut = unsafe {
            MatMut::from_raw_parts_mut(a_seq.as_mut_ptr(), n, n, layout.row_stride, layout.col_stride)
        };
        let _ = lu_factor::lu_in_place(
            a_mut,
            &mut perm,
            &mut perm_inv,
            Par::Seq,
            MemStack::new(&mut mem),
            Default::default(),
        );
    }

    let (allocations, a1, a2, perm1, scratch_bytes, high_water, xinuse) =
        with_width(cell.width, |mut par| {
            let mut mem = MemBuffer::new(req);
            let mut a1 = a_orig.clone();
            let mut a2 = a_orig.clone();
            let mut perm1 = vec![0usize; n];
            let mut perm_inv1 = vec![0usize; n];
            let mut perm2 = vec![0usize; n];
            let mut perm_inv2 = vec![0usize; n];
            {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a1.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                let _ = lu_factor::lu_in_place(
                    a_mut,
                    &mut perm1,
                    &mut perm_inv1,
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                );
            }
            a1.copy_from_slice(&a_orig);
            let allocs = count_allocs(|| {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a1.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                let _ = lu_factor::lu_in_place(
                    a_mut,
                    &mut perm1,
                    &mut perm_inv1,
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                );
            });
            let xin = read_xinuse();
            {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a2.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                let _ = lu_factor::lu_in_place(
                    a_mut,
                    &mut perm2,
                    &mut perm_inv2,
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                );
            }
            let mut tmp = a_orig.clone();
            let mut p_tmp = vec![0usize; n];
            let mut pi_tmp = vec![0usize; n];
            let (sb, hw) = measure_scratch_high_water(req, |stack| {
                tmp.copy_from_slice(&a_orig);
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        tmp.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                let _ = lu_factor::lu_in_place(
                    a_mut,
                    &mut p_tmp,
                    &mut pi_tmp,
                    par.reborrow(),
                    stack,
                    Default::default(),
                );
            });
            (allocs, a1, a2, perm1, sb, hw, xin)
        })?;

    let drv_res = lu_residual(
        n,
        &|i, j| (a_orig[layout.offset(i, j)], 0.0),
        &|i, j| (a1[layout.offset(i, j)], 0.0),
        &perm1,
        false,
    );
    let cw_res = max_rel_diff_f64(&a1, &a_seq);
    let cw_limit = cell.tol * n.max(1) as f64;
    let cross_width_ok =
        drv_res.is_finite() && drv_res <= 100.0 && cw_res.is_finite() && cw_res <= cw_limit;
    let bitwise_repeatable = f64_slice_eq_bits(&a1, &a2);
    let high_water_within_bound = high_water <= scratch_bytes;
    let upper_vector_clean = !xinuse.map(xinuse_upper_dirty).unwrap_or(false);
    let passed = allocations == 0
        && bitwise_repeatable
        && cross_width_ok
        && high_water_within_bound;
    let error = if passed {
        None
    } else {
        Some(format!(
            "contract failed: allocs={allocations} repeat={bitwise_repeatable} cw_ok={cross_width_ok} hw={high_water}/{scratch_bytes} xinuse_clean={upper_vector_clean}"
        ))
    };
    Ok(ContractOutcome {
        allocations,
        scratch_bytes,
        scratch_high_water_bytes: high_water,
        bitwise_repeatable,
        cross_width_ok,
        high_water_within_bound,
        upper_vector_clean,
        xinuse,
        residual: cw_res,
        passed,
        strides_json: format!("{{\"a\":[{},{}]}}", layout.row_stride, layout.col_stride),
        error,
    })
}

fn run_lu_c64_contract(cell: &CellSpec) -> Result<ContractOutcome, String> {
    let n = cell.m;
    let layout = MatrixLayout::new(n, n, Order::F, 0);
    let a_orig = fill_c64(layout, 1);
    let req = lu_factor::lu_in_place_scratch::<usize, Complex64>(
        n,
        n,
        par_shape_for(cell.width),
        Default::default(),
    );

    let mut a_seq = a_orig.clone();
    {
        let mut perm = vec![0usize; n];
        let mut perm_inv = vec![0usize; n];
        let mut mem = MemBuffer::new(lu_factor::lu_in_place_scratch::<usize, Complex64>(
            n,
            n,
            ParShape::Seq,
            Default::default(),
        ));
        let a_mut = unsafe {
            MatMut::from_raw_parts_mut(a_seq.as_mut_ptr(), n, n, layout.row_stride, layout.col_stride)
        };
        let _ = lu_factor::lu_in_place(
            a_mut,
            &mut perm,
            &mut perm_inv,
            Par::Seq,
            MemStack::new(&mut mem),
            Default::default(),
        );
    }

    let (allocations, a1, a2, perm1, scratch_bytes, high_water, xinuse) =
        with_width(cell.width, |mut par| {
            let mut mem = MemBuffer::new(req);
            let mut a1 = a_orig.clone();
            let mut a2 = a_orig.clone();
            let mut perm1 = vec![0usize; n];
            let mut perm_inv1 = vec![0usize; n];
            let mut perm2 = vec![0usize; n];
            let mut perm_inv2 = vec![0usize; n];
            {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a1.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                let _ = lu_factor::lu_in_place(
                    a_mut,
                    &mut perm1,
                    &mut perm_inv1,
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                );
            }
            a1.copy_from_slice(&a_orig);
            let allocs = count_allocs(|| {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a1.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                let _ = lu_factor::lu_in_place(
                    a_mut,
                    &mut perm1,
                    &mut perm_inv1,
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                );
            });
            let xin = read_xinuse();
            {
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        a2.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                let _ = lu_factor::lu_in_place(
                    a_mut,
                    &mut perm2,
                    &mut perm_inv2,
                    par.reborrow(),
                    MemStack::new(&mut mem),
                    Default::default(),
                );
            }
            let mut tmp = a_orig.clone();
            let mut p_tmp = vec![0usize; n];
            let mut pi_tmp = vec![0usize; n];
            let (sb, hw) = measure_scratch_high_water(req, |stack| {
                tmp.copy_from_slice(&a_orig);
                let a_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        tmp.as_mut_ptr(),
                        n,
                        n,
                        layout.row_stride,
                        layout.col_stride,
                    )
                };
                let _ = lu_factor::lu_in_place(
                    a_mut,
                    &mut p_tmp,
                    &mut pi_tmp,
                    par.reborrow(),
                    stack,
                    Default::default(),
                );
            });
            (allocs, a1, a2, perm1, sb, hw, xin)
        })?;

    let drv_res = lu_residual(
        n,
        &|i, j| {
            let v = a_orig[layout.offset(i, j)];
            (v.re, v.im)
        },
        &|i, j| {
            let v = a1[layout.offset(i, j)];
            (v.re, v.im)
        },
        &perm1,
        true,
    );
    let cw_res = max_rel_diff_c64(&a1, &a_seq);
    let cw_limit = cell.tol * n.max(1) as f64;
    let cross_width_ok =
        drv_res.is_finite() && drv_res <= 100.0 && cw_res.is_finite() && cw_res <= cw_limit;
    let bitwise_repeatable = c64_slice_eq_bits(&a1, &a2);
    let high_water_within_bound = high_water <= scratch_bytes;
    let upper_vector_clean = !xinuse.map(xinuse_upper_dirty).unwrap_or(false);
    let passed = allocations == 0
        && bitwise_repeatable
        && cross_width_ok
        && high_water_within_bound;
    let error = if passed {
        None
    } else {
        Some(format!(
            "contract failed: allocs={allocations} repeat={bitwise_repeatable} cw_ok={cross_width_ok} hw={high_water}/{scratch_bytes} xinuse_clean={upper_vector_clean}"
        ))
    };
    Ok(ContractOutcome {
        allocations,
        scratch_bytes,
        scratch_high_water_bytes: high_water,
        bitwise_repeatable,
        cross_width_ok,
        high_water_within_bound,
        upper_vector_clean,
        xinuse,
        residual: cw_res,
        passed,
        strides_json: format!("{{\"a\":[{},{}]}}", layout.row_stride, layout.col_stride),
        error,
    })
}

fn eval_cell(cell: &CellSpec) -> Result<ContractOutcome, String> {
    match (cell.target.as_str(), cell.dtype.as_str()) {
        ("gemm", "f64") => run_gemm_f64_contract(cell),
        ("gemm", "c64") => run_gemm_c64_contract(cell),
        ("trsm", "f64") => run_trsm_f64_contract(cell),
        ("trsm", "c64") => run_trsm_c64_contract(cell),
        ("llt", "f64") => run_llt_f64_contract(cell),
        ("llt", "c64") => run_llt_c64_contract(cell),
        ("lu", "f64") => run_lu_f64_contract(cell),
        ("lu", "c64") => run_lu_c64_contract(cell),
        (t, d) => Err(format!("unsupported target={t:?} dtype={d:?}")),
    }
}

fn parse_cells_file(path: &PathBuf) -> Result<Vec<CellSpec>, String> {
    let fh = File::open(path).map_err(|e| format!("open {}: {e}", path.display()))?;
    let mut cells = Vec::new();
    for (lineno, line) in BufReader::new(fh).lines().enumerate() {
        let line = line.map_err(|e| format!("read {}: {e}", path.display()))?;
        let trimmed = line.trim();
        if trimmed.is_empty() || trimmed.starts_with('#') {
            continue;
        }
        let cols: Vec<&str> = trimmed.split('\t').collect();
        if cols.len() != 8 {
            return Err(format!(
                "{}:{}: expected 8 tab-separated columns, got {}",
                path.display(),
                lineno + 1,
                cols.len()
            ));
        }
        let m: usize = cols[3].parse().map_err(|e| format!("bad m: {e}"))?;
        let n: usize = cols[4].parse().map_err(|e| format!("bad n: {e}"))?;
        let k: Option<usize> = if cols[5] == "-" || cols[5] == "null" {
            None
        } else {
            Some(cols[5].parse().map_err(|e| format!("bad k: {e}"))?)
        };
        let width: usize = cols[6].parse().map_err(|e| format!("bad width: {e}"))?;
        let tol: f64 = cols[7].parse().map_err(|e| format!("bad tol: {e}"))?;
        cells.push(CellSpec {
            kind: cols[0].to_owned(),
            target: cols[1].to_owned(),
            dtype: cols[2].to_owned(),
            m,
            n,
            k,
            width,
            tol,
        });
    }
    Ok(cells)
}

fn main() -> ExitCode {
    let mut args = std::env::args().skip(1);
    let mut cells_file: Option<PathBuf> = None;
    let mut out_path: Option<PathBuf> = None;
    let mut fail_on_dirty_xinuse = false;
    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--cells-file" => {
                cells_file = args.next().map(PathBuf::from);
            }
            "--out" => {
                out_path = args.next().map(PathBuf::from);
            }
            "--fail-on-dirty-xinuse" => {
                fail_on_dirty_xinuse = true;
            }
            "--help" | "-h" => {
                eprintln!("usage: probe_c --cells-file <tsv> [--out <jsonl>] [--fail-on-dirty-xinuse]");
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("probe_c: unknown option {other}");
                return ExitCode::from(2);
            }
        }
    }
    let Some(cells_file) = cells_file else {
        eprintln!("probe_c: --cells-file is required");
        return ExitCode::from(2);
    };
    let cells = match parse_cells_file(&cells_file) {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_c: {e}");
            return ExitCode::from(2);
        }
    };

    let isa = detect_isa();
    let mut writer: Box<dyn Write> = match out_path {
        Some(p) => match File::create(&p) {
            Ok(f) => Box::new(io::BufWriter::new(f)),
            Err(e) => {
                eprintln!("probe_c: cannot open {}: {e}", p.display());
                return ExitCode::from(1);
            }
        },
        None => Box::new(io::BufWriter::new(io::stdout().lock())),
    };

    let mut any_failed = false;
    for cell in &cells {
        let out = match eval_cell(cell) {
            Ok(o) => o,
            Err(e) => {
                eprintln!("probe_c: cell {:?} error: {e}", cell);
                return ExitCode::from(1);
            }
        };
        let cell_passed = out.passed && (!fail_on_dirty_xinuse || out.upper_vector_clean);
        if !cell_passed {
            any_failed = true;
        }
        let k_json = match cell.k {
            Some(v) => v.to_string(),
            None => "null".to_owned(),
        };
        let xin_json = match out.xinuse {
            Some(v) => v.to_string(),
            None => "null".to_owned(),
        };
        let err_json = match &out.error {
            Some(e) => js(e),
            None => "null".to_owned(),
        };
        let res_json = if out.residual.is_finite() {
            format!("{:e}", out.residual)
        } else {
            "null".to_owned()
        };
        let line = format!(
            concat!(
                "{{\"kind\":{},\"target\":{},\"dtype\":{},\"m\":{},\"n\":{},\"k\":{},",
                "\"width_requested\":{},\"width_effective\":{},\"isa\":{},\"strides\":{},",
                "\"allocations\":{},\"scratch_bytes\":{},\"scratch_high_water_bytes\":{},",
                "\"bitwise_repeatable\":{},\"cross_width_ok\":{},\"high_water_within_bound\":{},",
                "\"upper_vector_clean\":{},\"xinuse\":{},\"residual\":{},\"passed\":{},\"error\":{}}}"
            ),
            js(&cell.kind),
            js(&cell.target),
            js(&cell.dtype),
            cell.m,
            cell.n,
            k_json,
            cell.width,
            cell.width,
            js(&isa),
            out.strides_json,
            out.allocations,
            out.scratch_bytes,
            out.scratch_high_water_bytes,
            out.bitwise_repeatable,
            out.cross_width_ok,
            out.high_water_within_bound,
            out.upper_vector_clean,
            xin_json,
            res_json,
            cell_passed,
            err_json,
        );
        if let Err(e) = writeln!(writer, "{line}") {
            eprintln!("probe_c: write failed: {e}");
            return ExitCode::from(1);
        }
    }
    let _ = writer.flush();
    if any_failed {
        ExitCode::from(1)
    } else {
        ExitCode::SUCCESS
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn contract_passes_for_small_shapes_f64_and_c64() {
        for (kind, target, k) in [
            ("primitive", "gemm", Some(16)),
            ("primitive", "trsm", Some(16)),
            ("driver", "llt", Some(16)),
            ("driver", "lu", Some(16)),
        ] {
            for dtype in ["f64", "c64"] {
                let cell = CellSpec {
                    kind: kind.to_owned(),
                    target: target.to_owned(),
                    dtype: dtype.to_owned(),
                    m: 16,
                    n: 16,
                    k,
                    width: 1,
                    tol: 1.0e-10,
                };
                let out = eval_cell(&cell).expect("eval");
                assert!(
                    out.passed,
                    "expected pass for {target} {dtype}: {:?}",
                    out
                );
                assert_eq!(out.allocations, 0, "{target} {dtype} allocated on heap");
                assert!(out.bitwise_repeatable);
                assert!(out.high_water_within_bound);
                assert!(out.cross_width_ok);
                if kind == "driver" {
                    assert!(out.scratch_bytes > 0);
                    assert!(out.scratch_high_water_bytes > 0);
                }
            }
        }
    }
}
