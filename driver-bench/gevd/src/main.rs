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
use colmat::linalg::matmul::matmul;
use colmat::linalg::solvers::Llt;
use colmat::prelude::*;
use colmat::traits::ComplexField;
use colmat::traits::ext::ComplexFieldExt;

include!("../../common.rs");

// The only block width the pinned public API exposes: colmat-rs ebac4406
// keeps `BLOCK_SIZE = 64` private in `gevd::to_standard`.
const BLOCK_WIDTH: usize = 64;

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
        assert_eq!(
            block_width, BLOCK_WIDTH,
            "only the pinned width-64 public reduction is implemented"
        );
        let mut mem = MemBuffer::new(self_adjoint_to_standard_in_place_scratch::<T>(
            n,
            par.shape(),
        ));
        self_adjoint_to_standard_in_place(c.as_mut(), l.L(), par, MemStack::new(&mut mem));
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
    let (_, old) = reduce(&a, &b, false, block_width, par.reborrow());
    let (_, new) = reduce(&a, &b, true, block_width, par.reborrow());
    let base = a
        .self_adjoint_generalized_eigen(&b, par.reborrow())
        .unwrap();
    let (values, u) = solve(&a, &b, block_width, par.reborrow());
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
        return;
    }
    let isa = isa();
    for (primitive, error) in [
        ("gevd-reduce-old", reduction_error),
        ("gevd-reduce-new", reduction_error),
        ("gevd-solve-old", eig_error),
        ("gevd-solve-new", eig_error),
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
                residual: error / scale,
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
        "usage: driver-bench-gevd <f64|c64> <256|1024|2048> <1|8|16> <32|64|128> [--verify-only]"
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
    assert!([256, 1024, 2048].contains(&n));
    assert!([1, 8, 16].contains(&threads));
    match block_width {
        64 => {}
        32 | 128 => panic!(
            "block width {block_width} is pending: colmat-rs ebac4406 keeps BLOCK_SIZE = 64 private and exposes no block-width parameter for self_adjoint_to_standard_in_place"
        ),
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
