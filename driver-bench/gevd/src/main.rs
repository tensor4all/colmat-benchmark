//! Benchmark-only comparison of the two type-1 GEVD reductions.
#![allow(dead_code)] // common.rs also serves the LLT/LU drivers.
use colmat::Side;
use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::gevd::{
    self_adjoint_to_standard_in_place, self_adjoint_to_standard_in_place_scratch,
};
use colmat::linalg::solvers::Llt;
use colmat::prelude::*;
use colmat::traits::ComplexField;
use colmat::traits::ext::ComplexFieldExt;

include!("../../common.rs");

// Mirrors the private self_adjoint_gevd_reduce at ebac4406; the old whole
// solve below calls the actual pinned public API, not this mirror.
fn reduce<T: ComplexField<Real = f64> + Copy>(
    a: &Mat<T>,
    b: &Mat<T>,
    new: bool,
    mut par: Par<'_>,
) -> (Llt<T>, Mat<T>) {
    let n = a.nrows();
    let l = Llt::new(b.as_ref(), Side::Lower, par.reborrow()).unwrap();
    let mut c = Mat::zeros(n, n);
    c.copy_from_triangular_lower(a);
    if new {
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
    mut par: Par<'_>,
) -> (Vec<f64>, Mat<T>) {
    let (l, c) = reduce(a, b, true, par.reborrow());
    let eigen = c.self_adjoint_eigen(Side::Lower, par.reborrow()).unwrap();
    let values = eigen.S().column_vector().iter().map(|x| x.real()).collect();
    let mut u = eigen.U().to_owned();
    l.L().adjoint().solve_upper_triangular_in_place(&mut u, par);
    (values, u)
}

fn run<T: ComplexField<Real = f64> + Copy>(
    dtype: &str,
    n: usize,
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
    let (_, old) = reduce(&a, &b, false, par.reborrow());
    let (_, new) = reduce(&a, &b, true, par.reborrow());
    let base = a
        .self_adjoint_generalized_eigen(&b, par.reborrow())
        .unwrap();
    let (values, _) = solve(&a, &b, par.reborrow());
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
                    let result = std::hint::black_box(solve(&a, &b, par.reborrow()));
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
        args.len() == 3 || (args.len() == 4 && args[3] == "--verify-only"),
        "usage: driver-bench-gevd <f64|c64> <256|1024|2048> <1|8> [--verify-only]"
    );
    if args.len() == 3 {
        assert!(
            args == ["f64", "256", "1"]
                && std::env::var("GEVD_RECORDED").as_deref() == Ok("1")
                && std::env::var("SLURM_JOB_ID")
                    .ok()
                    .and_then(|id| id.parse::<u64>().ok())
                    .is_some_and(|id| id > 0),
            "timing requires the exclusive Slurm recorder (f64 256 1 pilot only)"
        );
    }
    let n = args[1].parse().unwrap();
    let threads = args[2].parse().unwrap();
    assert!([256, 1024, 2048].contains(&n) && [1, 8].contains(&threads));
    let run_cell = |par: Par<'_>| match args[0].as_str() {
        "f64" => run("f64", n, |v| v.0, par, args.len() == 4),
        "c64" => run("c64", n, |v| c64::new(v.0, v.1), par, args.len() == 4),
        _ => panic!("expected f64 or c64"),
    };
    if threads == 1 {
        run_cell(Par::Seq);
    } else {
        colmat::team::with_team(threads, run_cell);
    }
}
