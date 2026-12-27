//! Benchmark-only comparison of the two type-1 GEVD reductions.
//!
//! Adapted in part from `faer/src/linalg/solvers.rs` in tensor4all/colmat-rs
//! (`ebac44063cd95bf2a701f29536fe10fb1c409b8e`, MIT License):
//!
//! MIT License
//!
//! Copyright (c) 2026 sarah quiñones el kazdadi
//!
//! Permission is hereby granted, free of charge, to any person obtaining a copy
//! of this software and associated documentation files (the "Software"), to deal
//! in the Software without restriction, including without limitation the rights
//! to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
//! copies of the Software, and to permit persons to whom the Software is
//! furnished to do so, subject to the following conditions:
//!
//! The above copyright notice and this permission notice shall be included in all
//! copies or substantial portions of the Software.
//!
//! THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
//! IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
//! FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
//! AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
//! LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
//! OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
//! SOFTWARE.
#![allow(dead_code)] // common.rs also serves the LLT/LU drivers.
use colmat::Accum;
use colmat::Side;
use colmat::diag::Diag;
use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::evd::{ComputeEigenvectors, self_adjoint_evd, self_adjoint_evd_scratch};
use colmat::linalg::gevd::{
    self_adjoint_to_standard_in_place, self_adjoint_to_standard_in_place_scratch,
};
use colmat::complex::Complex;
use colmat::hacks;
use colmat::linalg::matmul::matmul;
use colmat::linalg::matmul::triangular::{self, BlockStructure};
use colmat::linalg::solvers::Llt;
use colmat::linalg::triangular_solve::solve_lower_triangular_in_place;
use colmat::mat::AsMatMut;
use colmat::prelude::*;
use colmat::traits::ComplexField;
use colmat::traits::ext::ComplexFieldExt;

include!("../../common.rs");

// The only block width the pinned public API exposes: colmat-rs ebac4406
// keeps `BLOCK_SIZE = 64` private in `gevd::to_standard`.
const BLOCK_WIDTH: usize = 64;

// The block-width diagnostics mirror `gevd::to_standard::{blocked, unblocked}`
// from tensor4all/colmat-rs `ebac44063cd95bf2a701f29536fe10fb1c409b8e` (adapted
// there from LAPACK 3.12.1 `?sygst` / `?hegst`, BSD-3-Clause) with the block
// size as a parameter. The BSD-3-Clause notice is in COPYING.LAPACK.BSD beside
// this file. Width 64 stays on the pinned public API; widths 32 and 128 are
// explicitly labelled benchmark-only variants of that revision.
fn div_real<T: ComplexField<Real = f64>>(x: &T, s: &f64) -> T {
    let re = x.real() / s;
    if T::IS_REAL {
        T::from_real_impl(&re)
    } else {
        let im = x.imag() / s;
        if hacks::nonstatic_typeid::<T>() == hacks::nonstatic_typeid::<Complex<f64>>() {
            // SAFETY: T and Complex<f64> have the same TypeId.
            unsafe { hacks::coerce::<Complex<f64>, T>(Complex { re, im }) }
        } else {
            T::from_real_impl(&re) + T::from_f64_impl(-1.0).sqrt().mul_real(&im)
        }
    }
}

fn unblocked<T: ComplexField<Real = f64> + Copy>(mut a: MatMut<'_, T>, l: MatRef<'_, T>) {
    let n = a.nrows();
    for k in 0..n {
        let lkk = l[(k, k)].real();
        let akk = (a[(k, k)].real() / lkk) / lkk;
        a[(k, k)] = T::from_real_impl(&akk);
        if k + 1 == n {
            break;
        }
        let ct = T::from_f64_impl(-0.5).mul_real(&akk);
        let (_, _, bot_left, mut trailing) = a.rb_mut().split_at_mut(k + 1, k + 1);
        let mut x = bot_left.col_mut(k);
        let y = l.col(k).get(k + 1..);
        zip!(x.rb_mut(), y).for_each(|unzip!(x, y)| {
            *x = div_real(x, &lkk) + ct * y;
        });
        for j in 0..n - k - 1 {
            let xj = x[j].conj();
            let yj = y[j].conj();
            zip!(
                trailing.rb_mut().col_mut(j).get_mut(j..),
                x.rb().get(j..),
                y.get(j..)
            )
            .for_each(|unzip!(t, x, y)| {
                *t = *t - x * yj - y * xj;
            });
        }
        zip!(x.rb_mut(), y).for_each(|unzip!(x, y)| {
            *x = *x + ct * y;
        });
        solve_lower_triangular_in_place(
            l.get(k + 1.., k + 1..),
            x.as_mat_mut(),
            Par::Seq,
        );
    }
}

fn blocked_mirror<T: ComplexField<Real = f64> + Copy>(
    mut a: MatMut<'_, T>,
    l: MatRef<'_, T>,
    block_size: usize,
    mut par: Par<'_>,
    stack: &mut MemStack,
) {
    let n = a.nrows();
    if n <= block_size {
        unblocked(a, l);
        return;
    }
    let (mut full, _) =
        unsafe { colmat::linalg::temp_mat_uninit::<T, _, _>(block_size, block_size, stack) };
    let mut full = full.as_mat_mut();
    let minus_half = T::from_f64_impl(-0.5);
    let minus_one = T::from_f64_impl(-1.0);
    let mut k0 = 0;
    while k0 < n {
        let bs = Ord::min(block_size, n - k0);
        let k = k0 + bs;
        unblocked(a.rb_mut().get_mut(k0..k, k0..k), l.get(k0..k, k0..k));
        if k == n {
            break;
        }
        let l11 = l.get(k0..k, k0..k);
        let l21 = l.get(k.., k0..k);
        let l22 = l.get(k.., k..);
        let (top, bot) = a.rb_mut().get_mut(k0.., k0..).split_at_row_mut(bs);
        let a11 = top.rb().get(.., ..bs);
        let (a21, a22) = bot.split_at_col_mut(bs);
        let mut a21 = a21;
        let mut a22 = a22;

        solve_lower_triangular_in_place(
            l11.conjugate(),
            a21.rb_mut().transpose_mut(),
            par.reborrow(),
        );

        let mut full = full.rb_mut().get_mut(..bs, ..bs);
        for j in 0..bs {
            for i in j..bs {
                full[(i, j)] = a11[(i, j)].copy();
                full[(j, i)] = a11[(i, j)].conj();
            }
        }
        let full = full.rb();

        matmul(
            a21.rb_mut(),
            Accum::Add,
            l21,
            full,
            minus_half,
            par.reborrow(),
        );
        triangular::matmul(
            a22.rb_mut(),
            BlockStructure::TriangularLower,
            Accum::Add,
            a21.rb(),
            BlockStructure::Rectangular,
            l21.adjoint(),
            BlockStructure::Rectangular,
            minus_one,
            par.reborrow(),
        );
        triangular::matmul(
            a22.rb_mut(),
            BlockStructure::TriangularLower,
            Accum::Add,
            l21,
            BlockStructure::Rectangular,
            a21.rb().adjoint(),
            BlockStructure::Rectangular,
            minus_one,
            par.reborrow(),
        );
        matmul(
            a21.rb_mut(),
            Accum::Add,
            l21,
            full,
            minus_half,
            par.reborrow(),
        );
        solve_lower_triangular_in_place(l22, a21, par.reborrow());
        k0 = k;
    }
}

// Mirrors the private self_adjoint_gevd_reduce at ebac4406; the old whole
// solve below calls the actual pinned public API, not this mirror. `block_width`
// selects the benchmark-only candidate; only the width-64 public-API variant
// exists at this revision.
fn reduce<T: ComplexField<Real = f64> + Copy>(
    a: &Mat<T>,
    b: &Mat<T>,
    new: bool,
    block_width: usize,
    mut par: Par<'_>,
) -> (Llt<T>, Mat<T>) {
    let n = a.nrows();
    let l = Llt::new(b.as_ref(), Side::Lower, par.reborrow()).unwrap();
    let mut c = Mat::zeros(n, n);
    c.copy_from_triangular_lower(a);
    if new {
        if block_width == BLOCK_WIDTH {
            let mut mem = MemBuffer::new(self_adjoint_to_standard_in_place_scratch::<T>(
                n,
                par.shape(),
            ));
            self_adjoint_to_standard_in_place(c.as_mut(), l.L(), par, MemStack::new(&mut mem));
        } else {
            let nb = if n > block_width { block_width } else { 0 };
            let mut mem = MemBuffer::new(colmat::linalg::temp_mat_scratch::<T>(nb, nb));
            blocked_mirror(c.as_mut(), l.L(), block_width, par, MemStack::new(&mut mem));
        }
    } else {
        for j in 0..n {
            for i in 0..j {
                c[(i, j)] = c[(j, i)].conj();
            }
        }
        l.L()
            .solve_lower_triangular_in_place(&mut c, par.reborrow());
        l.L()
            .conjugate()
            .solve_lower_triangular_in_place(c.as_mut().transpose_mut(), par);
    }
    (l, c)
}

fn solve<T: ComplexField<Real = f64> + Copy>(
    a: &Mat<T>,
    b: &Mat<T>,
    block_width: usize,
    mut par: Par<'_>,
) -> (Vec<f64>, Mat<T>) {
    let (l, c) = reduce(a, b, true, block_width, par.reborrow());
    let n = c.nrows();
    let mut s = Diag::zeros(n);
    let mut u = Mat::zeros(n, n);
    let mut mem = MemBuffer::new(self_adjoint_evd_scratch::<T>(
        n,
        ComputeEigenvectors::Yes,
        par.shape(),
        default(),
    ));
    self_adjoint_evd(
        c.as_ref(),
        s.as_mut(),
        Some(u.as_mut()),
        par.reborrow(),
        MemStack::new(&mut mem),
        default(),
    )
    .unwrap();
    let values = s.column_vector().iter().map(|x| x.real()).collect();
    l.L().adjoint().solve_upper_triangular_in_place(&mut u, par);
    (values, u)
}

/// Relative Frobenius residual of one reduction arm:
///   `||A - L C L^H||_F / ||A||_F`.
/// `C` is that arm's reduced matrix; only its lower triangle is read, so the
/// upper triangle is mirrored from it before reconstructing `A`.
fn reduce_relative_residual<T: ComplexField<Real = f64> + Copy>(
    a: &Mat<T>,
    l: &Llt<T>,
    c: &Mat<T>,
    mut par: Par<'_>,
) -> f64 {
    let n = a.nrows();
    let one = T::from_f64_impl(1.0);
    let mut c_herm = Mat::zeros(n, n);
    c_herm.as_mut().copy_from_triangular_lower(c.as_ref());
    for j in 0..n {
        for i in 0..j {
            c_herm[(i, j)] = c_herm[(j, i)].conj();
        }
    }
    let mut l_dense = Mat::zeros(n, n);
    l_dense.as_mut().copy_from_triangular_lower(l.L());
    let mut lc = Mat::zeros(n, n);
    matmul(
        lc.as_mut(),
        Accum::Replace,
        l_dense.as_ref(),
        c_herm.as_ref(),
        one,
        par.reborrow(),
    );
    let mut recon = Mat::zeros(n, n);
    matmul(
        recon.as_mut(),
        Accum::Replace,
        lc.as_ref(),
        l_dense.as_ref().adjoint(),
        one,
        par,
    );
    let mut diff_sq = 0.0_f64;
    let mut a_sq = 0.0_f64;
    for j in 0..n {
        for i in 0..n {
            let diff = (a[(i, j)] - recon[(i, j)]).abs();
            assert!(diff.is_finite());
            diff_sq += diff * diff;
            let a_abs = a[(i, j)].abs();
            a_sq += a_abs * a_abs;
        }
    }
    diff_sq.sqrt() / a_sq.sqrt()
}

/// Relative residual of one solve arm, max over eigenpairs:
///   `max_j ||A u_j - lambda_j B u_j||_2
///          / (||A u_j||_2 + |lambda_j| ||B u_j||_2)`.
fn solve_relative_residual<T: ComplexField<Real = f64> + Copy>(
    a: &Mat<T>,
    b: &Mat<T>,
    values: &[f64],
    u: MatRef<'_, T>,
    mut par: Par<'_>,
) -> f64 {
    let n = a.nrows();
    let one = T::from_f64_impl(1.0);
    let mut au = Mat::zeros(n, n);
    matmul(
        au.as_mut(),
        Accum::Replace,
        a.as_ref(),
        u,
        one,
        par.reborrow(),
    );
    let mut bu = Mat::zeros(n, n);
    matmul(
        bu.as_mut(),
        Accum::Replace,
        b.as_ref(),
        u,
        one,
        par,
    );
    let mut worst = 0.0_f64;
    for j in 0..n {
        let lambda = values[j];
        let mut error_sq = 0.0_f64;
        let mut au_sq = 0.0_f64;
        let mut bu_sq = 0.0_f64;
        for i in 0..n {
            let au_ij = au[(i, j)];
            let bu_ij = bu[(i, j)];
            let lambda_bu = bu_ij.mul_real(&lambda);
            let error = (au_ij - lambda_bu).abs();
            assert!(error.is_finite());
            error_sq += error * error;
            let au_abs = au_ij.abs();
            let bu_abs = bu_ij.abs();
            au_sq += au_abs * au_abs;
            bu_sq += bu_abs * bu_abs;
        }
        let denom = au_sq.sqrt() + lambda.abs() * bu_sq.sqrt();
        let residual = if denom == 0.0 {
            0.0
        } else {
            error_sq.sqrt() / denom
        };
        worst = worst.max(residual);
    }
    worst
}

fn run<T: ComplexField<Real = f64> + Copy>(
    dtype: &str,
    n: usize,
    threads: usize,
    block_width: usize,
    make: impl Fn(C) -> T,
    mut par: Par<'_>,
    verify_only: bool,
) {
    let a = Mat::from_fn(n, n, |i, j| {
        make(if i == j {
            (h(i, j, 9), 0.0)
        } else if i > j {
            lu_value(i, j)
        } else {
            conj(lu_value(j, i))
        })
    });
    let b = Mat::from_fn(n, n, |i, j| make(llt_value(i, j, n)));
    let (l_old, old) = reduce(&a, &b, false, block_width, par.reborrow());
    let (l_new, new) = reduce(&a, &b, true, block_width, par.reborrow());
    let base = a
        .self_adjoint_generalized_eigen(&b, par.reborrow())
        .unwrap();
    let (values, u) = solve(&a, &b, block_width, par.reborrow());
    let reduction_residual_old =
        reduce_relative_residual(&a, &l_old, &old, par.reborrow());
    let reduction_residual_new =
        reduce_relative_residual(&a, &l_new, &new, par.reborrow());
    let solve_residual_old =
        solve_relative_residual(&a, &b, base.values(), base.U(), par.reborrow());
    let solve_residual_new =
        solve_relative_residual(&a, &b, &values, u.as_ref(), par.reborrow());
    let mut reduction_error = 0.0_f64;
    let mut scale = 0.0_f64;
    for j in 0..n {
        for i in j..n {
            let error = (old[(i, j)] - new[(i, j)]).abs();
            assert!(error.is_finite());
            reduction_error = reduction_error.max(error);
            scale = scale.max(old[(i, j)].abs());
        }
    }
    let eig_error = values
        .iter()
        .zip(base.values())
        .map(|(x, y)| {
            let error = (x - y).abs();
            assert!(error.is_finite());
            error
        })
        .fold(0.0_f64, f64::max);
    let scale = scale * n as f64 * f64::EPSILON;
    assert!(reduction_error / scale <= RESIDUAL_LIMIT && eig_error / scale <= RESIDUAL_LIMIT);
    let one = make((1.0, 0.0));
    let mut au = Mat::zeros(n, n);
    matmul(
        au.as_mut(),
        Accum::Replace,
        a.as_ref(),
        u.as_ref(),
        one,
        par.reborrow(),
    );
    let mut bu = Mat::zeros(n, n);
    matmul(
        bu.as_mut(),
        Accum::Replace,
        b.as_ref(),
        u.as_ref(),
        one,
        par.reborrow(),
    );
    let mut vector_error = 0.0_f64;
    let mut vector_scale = 0.0_f64;
    for j in 0..n {
        for i in 0..n {
            let scaled = bu[(i, j)].mul_real(&values[j]);
            let error = (au[(i, j)] - scaled).abs();
            assert!(error.is_finite());
            vector_error = vector_error.max(error);
            vector_scale = vector_scale.max(au[(i, j)].abs() + scaled.abs());
        }
    }
    let mut gram = Mat::zeros(n, n);
    matmul(
        gram.as_mut(),
        Accum::Replace,
        u.as_ref().adjoint(),
        bu.as_ref(),
        one,
        par.reborrow(),
    );
    let mut ortho_diag_error = 0.0_f64;
    let mut ortho_offdiag_error = 0.0_f64;
    for j in 0..n {
        for k in 0..n {
            let error = if k == j {
                (gram[(k, j)] - one).abs()
            } else {
                gram[(k, j)].abs()
            };
            assert!(error.is_finite());
            if k == j {
                ortho_diag_error = ortho_diag_error.max(error);
            } else {
                ortho_offdiag_error = ortho_offdiag_error.max(error);
            }
        }
    }
    let vector_scale = vector_scale * n as f64 * f64::EPSILON;
    let ortho_scale = n as f64 * f64::EPSILON;
    assert!(
        vector_error / vector_scale <= RESIDUAL_LIMIT
            && ortho_diag_error / ortho_scale <= RESIDUAL_LIMIT
            && ortho_offdiag_error / ortho_scale <= RESIDUAL_LIMIT,
        "gevd vectors: residual {:.3e}, B-orthonormality diag {:.3e}, off-diag {:.3e}",
        vector_error / vector_scale,
        ortho_diag_error / ortho_scale,
        ortho_offdiag_error / ortho_scale
    );
    if verify_only {
        for (primitive, residual) in [
            ("gevd-reduce-old", reduction_residual_old),
            ("gevd-reduce-new", reduction_residual_new),
            ("gevd-solve-old", solve_residual_old),
            ("gevd-solve-new", solve_residual_new),
        ] {
            println!(
                "{{\"primitive\":\"{primitive}\",\"dtype\":\"{dtype}\",\"n\":{n},\"threads\":{threads},\"block_width\":{block_width},\"residual\":{residual:e}}}"
            );
        }
        return;
    }
    let isa = isa();
    for (primitive, residual) in [
        ("gevd-reduce-old", reduction_residual_old),
        ("gevd-reduce-new", reduction_residual_new),
        ("gevd-solve-old", solve_residual_old),
        ("gevd-solve-new", solve_residual_new),
    ] {
        let samples = measure(|| {
            let start = Instant::now();
            let elapsed;
            match primitive {
                "gevd-reduce-old" | "gevd-reduce-new" => {
                    let result = std::hint::black_box(reduce(
                        &a,
                        &b,
                        primitive == "gevd-reduce-new",
                        block_width,
                        par.reborrow(),
                    ));
                    elapsed = start.elapsed();
                    drop(result);
                }
                "gevd-solve-old" => {
                    let result = std::hint::black_box(
                        a.self_adjoint_generalized_eigen(&b, par.reborrow())
                            .unwrap(),
                    );
                    elapsed = start.elapsed();
                    drop(result);
                }
                _ => {
                    let result = std::hint::black_box(solve(&a, &b, block_width, par.reborrow()));
                    elapsed = start.elapsed();
                    drop(result);
                }
            }
            elapsed
        });
        emit(
            &Cell {
                primitive,
                dtype,
                n,
                col_stride: a.col_stride(),
                scratch_bytes: 0,
                residual,
                width: threads,
            },
            &samples,
            &isa,
        );
    }
}

fn main() {
    let args: Vec<_> = std::env::args().skip(1).collect();
    if args == ["--version"] {
        println!("driver-bench-gevd colmat-rs {LIB_REVISION}");
        return;
    }
    assert!(
        args.len() == 4 || (args.len() == 5 && args[4] == "--verify-only"),
        "usage: driver-bench-gevd <f64|c64> <256|384|512|768|1024|2048> <1|2|4|8|16> <32|64|128> [--verify-only]"
    );
    if args.len() == 4 {
        assert!(
            std::env::var("GEVD_RECORDED").as_deref() == Ok("1")
                && std::env::var("SLURM_JOB_ID")
                    .ok()
                    .and_then(|id| id.parse::<u64>().ok())
                    .is_some_and(|id| id > 0),
            "timing requires the exclusive Slurm recorder (GEVD_RECORDED=1 and positive SLURM_JOB_ID)"
        );
    }
    assert!(["f64", "c64"].contains(&args[0].as_str()));
    let n = args[1].parse().unwrap();
    let threads = args[2].parse().unwrap();
    let block_width: usize = args[3].parse().unwrap();
    assert!([256, 384, 512, 768, 1024, 2048].contains(&n));
    assert!([1, 2, 4, 8, 16].contains(&threads));
    match block_width {
        32 | 64 | 128 => {}
        _ => panic!("expected block width 32, 64 or 128"),
    }
    let verify_only = args.len() == 5;
    let run_cell = |par: Par<'_>| match args[0].as_str() {
        "f64" => run("f64", n, threads, block_width, |v| v.0, par, verify_only),
        "c64" => run(
            "c64",
            n,
            threads,
            block_width,
            |v| c64::new(v.0, v.1),
            par,
            verify_only,
        ),
        _ => unreachable!(),
    };
    if threads == 1 {
        run_cell(Par::Seq);
    } else {
        colmat::team::with_team(threads, run_cell);
    }
}
