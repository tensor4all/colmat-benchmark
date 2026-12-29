//! Class V support (#272): one primitive call of the LLT / LU driver (`f64`, one thread),
//! rebuilt from its shape and the driver's strides, with operands to run it on.
//!
//! `probe_v_calls` traces these, `probe_v_time` times them. A call is one line of `calls.tsv`.

use colmat_core::{Accum, Backend, Conj, Mat, NativeBackend, Par, ParShape};
use colmat_primitives::backend::{
    GemmCall, GemmtCall, LuLeafCall, PotrfLeafCall, SwapRowsCall, TrsmCall,
};
use dyn_stack::{MemBuffer, MemStack};
use std::hint::black_box;
use std::time::{Duration, Instant};

type B = NativeBackend;
/// `MatRef` / `MatMut` come from `colmat_base`, the crate the backend's signatures use.
use colmat_base::mat::{MatMut, MatRef};

/// A value in [-1, 1] hashed from (i, j, salt): the generator of `driver-bench/common.rs`.
pub fn h(i: usize, j: usize, salt: u64) -> f64 {
    let mut x = (i as u64).wrapping_mul(0x9e37_79b9_7f4a_7c15)
        ^ (j as u64).wrapping_mul(0xc2b2_ae3d_27d4_eb4f)
        ^ salt.wrapping_mul(0x1656_67b1_9e37_79f9);
    x ^= x >> 29;
    x = x.wrapping_mul(0xbf58_476d_1ce4_e5b9);
    x ^= x >> 32;
    ((x % 2001) as f64 - 1000.0) / 1000.0
}

/// Runs `f` below `k` more stack frames.
///
/// The time of a call depends on where the stack is: on an Apple M1 Pro, another length of the
/// environment made some calls of the drivers a quarter to almost a half slower, in steps (#272).
/// A probe that runs at one position repeats that position's time, and its small spread does not
/// show it.
#[inline(never)]
pub fn deeper(k: usize, f: &mut dyn FnMut()) {
    let pad = black_box([0u8; 16]);
    if k == 0 {
        f();
    } else {
        deeper(k - 1, f);
    }
    black_box(&pad);
}

/// The depth of the `i`-th block or repetition: scattered over 0..256 frames.
pub fn depth(i: usize) -> usize {
    i.wrapping_mul(157) % 256
}

/// The loops of `probe_v_time` and of `probe_v_split`: their number and length.
pub const REPS: usize = 11;
pub const TARGET: Duration = Duration::from_millis(2);

/// The median time per call in nanoseconds over `reps` loops of about `target` each, every loop at
/// another stack depth.
pub fn time(reps: usize, target: Duration, mut f: impl FnMut()) -> f64 {
    let mut iters = 1u64;
    loop {
        let start = Instant::now();
        for _ in 0..iters {
            f();
        }
        let took = start.elapsed();
        if took >= target / 4 || iters >= 1 << 30 {
            iters = ((target.as_secs_f64() / took.as_secs_f64().max(1e-9) * iters as f64) as u64)
                .max(1);
            break;
        }
        iters *= 2;
    }
    let mut per: Vec<f64> = (0..reps)
        .map(|i| {
            let mut ns = 0.0;
            deeper(depth(i), &mut || {
                let start = Instant::now();
                for _ in 0..iters {
                    f();
                }
                ns = start.elapsed().as_nanos() as f64 / iters as f64;
            });
            ns
        })
        .collect();
    per.sort_by(f64::total_cmp);
    per[per.len() / 2]
}

/// The time of `restore` in nanoseconds, to subtract from a loop of `restore` and `run`: what a
/// second `restore` adds to that loop, the median over pairs of short loops at different stack
/// depths.
///
/// It is not timed in a loop of its own, because the copy alone has two speeds on an Apple M1 Pro:
/// 148 or 294 ns for 32 columns of 32 `f64`, in about one process in eight the slow one, while the
/// loop with the call in it stays within 1 % (#272). Why is not known.
pub fn restore_time(mut restore: impl FnMut(), mut run: impl FnMut()) -> f64 {
    const LOOP: Duration = Duration::from_micros(50);
    let mut lap = |copies: usize, iters: u64| {
        let start = Instant::now();
        for _ in 0..iters {
            for _ in 0..copies {
                restore();
            }
            run();
        }
        start.elapsed().as_nanos() as f64 / iters as f64
    };
    // the first laps warm the caches; the last gives the length of a loop
    let ns = [1, 1, 16].map(|iters| lap(1, iters))[2].max(1.0);
    let iters = (LOOP.as_nanos() as f64 / ns).ceil() as u64;
    let pair = 2.0 * ns * iters as f64;
    let pairs = ((2 * REPS) as f64 * TARGET.as_nanos() as f64 / pair).ceil() as usize;
    let mut per: Vec<f64> = (0..pairs.max(REPS))
        .map(|i| {
            let mut t = [0.0; 2];
            deeper(depth(i), &mut || {
                // the order alternates
                for k in [i % 2, 1 - i % 2] {
                    t[k] = lap(k + 1, iters);
                }
            });
            t[1] - t[0]
        })
        .collect();
    per.sort_by(f64::total_cmp);
    per[per.len() / 2]
}

/// Spins for a second, as `driver-bench` primes a cell: the first loops of a process can be slow.
pub fn prime() {
    let until = Instant::now() + Duration::from_secs(1);
    let mut x = 0u64;
    while Instant::now() < until {
        for _ in 0..1000 {
            x = black_box(x.wrapping_mul(6364136223846793005).wrapping_add(1));
        }
    }
}

/// The shape of one call. Fields a primitive does not have are zero.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Hash)]
pub struct Shape {
    pub m: usize,
    pub n: usize,
    pub k: usize,
    /// `gemmt`: strict triangle. `trsm`: unit diagonal.
    pub flag: bool,
    /// The strides of the written matrix (`rhs` for `trsm`); the driver's matrix for products.
    pub rs: isize,
    pub cs: isize,
    pub start: usize,
    pub end: usize,
    /// `swap_rows`: the number of transpositions.
    pub len: usize,
}

/// A call: primitive name and shape. `Display` / `parse` are the columns of `calls.tsv`.
#[derive(Clone, Debug, PartialEq, Eq, Hash)]
pub struct Call {
    pub primitive: String,
    pub shape: Shape,
}

impl Call {
    pub fn columns(&self) -> String {
        let s = &self.shape;
        format!(
            "{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}",
            self.primitive, s.m, s.n, s.k, s.flag as u8, s.rs, s.cs, s.start, s.end, s.len
        )
    }

    pub fn parse(cols: &[&str]) -> Result<Self, String> {
        if cols.len() != 10 {
            return Err(format!("a call has 10 columns, got {}", cols.len()));
        }
        let num = |i: usize| {
            cols[i]
                .parse::<usize>()
                .map_err(|e| format!("{}: {e}", cols[i]))
        };
        let int = |i: usize| {
            cols[i]
                .parse::<isize>()
                .map_err(|e| format!("{}: {e}", cols[i]))
        };
        Ok(Self {
            primitive: cols[0].to_owned(),
            shape: Shape {
                m: num(1)?,
                n: num(2)?,
                k: num(3)?,
                flag: num(4)? != 0,
                rs: int(5)?,
                cs: int(6)?,
                start: num(7)?,
                end: num(8)?,
                len: num(9)?,
            },
        })
    }
}

/// A strided `m x n` matrix in its own buffer (positive strides).
struct Buf {
    data: Vec<f64>,
    m: usize,
    n: usize,
    rs: isize,
    cs: isize,
}

impl Buf {
    fn new(m: usize, n: usize, rs: isize, cs: isize, f: impl Fn(usize, usize) -> f64) -> Self {
        assert!(rs > 0 && cs > 0, "positive strides only: {rs} {cs}");
        let len = m.saturating_sub(1) * rs as usize + n.saturating_sub(1) * cs as usize + 1;
        let mut data = vec![0.0; len];
        for j in 0..n {
            for i in 0..m {
                data[i * rs as usize + j * cs as usize] = f(i, j);
            }
        }
        Self { data, m, n, rs, cs }
    }

    fn view(&self) -> MatRef<'_, f64, usize, usize> {
        // SAFETY: `new` sized `data` to hold every `(i, j)` at these positive strides.
        unsafe { MatRef::from_raw_parts(self.data.as_ptr(), self.m, self.n, self.rs, self.cs) }
    }

    fn view_mut(&mut self) -> MatMut<'_, f64, usize, usize> {
        // SAFETY: as `view`; the buffer is borrowed mutably and no two `(i, j)` alias.
        unsafe {
            MatMut::from_raw_parts_mut(self.data.as_mut_ptr(), self.m, self.n, self.rs, self.cs)
        }
    }
}

/// One call with its operands, plan and stack. `run` executes it on the built plan, `restore`
/// puts back what `run` overwrote (only what a repetition would otherwise feed on).
pub struct Op {
    run: Box<dyn FnMut(&mut Buf, &mut [usize])>,
    out: Buf,
    saved: Vec<f64>,
    restore_cols: (usize, usize),
    index: Vec<usize>,
}

impl Op {
    pub fn run(&mut self) {
        (self.run)(&mut self.out, &mut self.index);
    }

    pub fn restore(&mut self) {
        let (a, b) = self.restore_cols;
        let (rs, cs) = (self.out.rs as usize, self.out.cs as usize);
        for j in a..b {
            if rs == 1 {
                let r = j * cs..j * cs + self.out.m;
                self.out.data[r.clone()].copy_from_slice(&self.saved[r]);
            } else {
                for i in 0..self.out.m {
                    self.out.data[i * rs + j * cs] = self.saved[i * rs + j * cs];
                }
            }
        }
    }

    /// The call as the LLT (`llt`) or LU driver makes it on a matrix of column stride `cs0`.
    pub fn new(call: &Call) -> Result<Self, String> {
        let s = call.shape;
        let b = NativeBackend;
        let cs0 = s.cs;
        let dense = |m: usize, n: usize, rs: isize, cs: isize, salt: u64| {
            Buf::new(m, n, rs, cs, move |i, j| h(i, j, salt))
        };
        let mut index = Vec::new();
        let (out, restore_cols, run): (
            Buf,
            (usize, usize),
            Box<dyn FnMut(&mut Buf, &mut [usize])>,
        ) = match call.primitive.as_str() {
            "gemm" => {
                let p =
                    <B as Backend<f64>>::gemm_plan(&b, GemmCall::new(s.m, s.n, s.k), ParShape::Seq);
                let req = <B as Backend<f64>>::gemm_scratch(&b, &p, 1);
                let mut mem = MemBuffer::new(req.caller_backed(1));
                let lhs = dense(s.m, s.k, 1, cs0, 11);
                let rhs = dense(s.k, s.n, 1, cs0, 12);
                let out = dense(s.m, s.n, 1, cs0, 13);
                (
                    out,
                    (0, 0),
                    Box::new(move |c, _| {
                        <B as Backend<f64>>::gemm_run_prechecked(
                            &b,
                            &p,
                            c.view_mut(),
                            Accum::Add,
                            lhs.view(),
                            Conj::No,
                            rhs.view(),
                            Conj::No,
                            &-1.0,
                            Par::Seq,
                            MemStack::new(&mut mem),
                        );
                    }),
                )
            }
            // LLT's trailing update: `A11 -= A10 * A10^H`, the right operand a transposed view
            "gemmt" => {
                let p = <B as Backend<f64>>::gemmt_plan(
                    &b,
                    GemmtCall::new(s.n, s.k, s.flag),
                    ParShape::Seq,
                );
                let req = <B as Backend<f64>>::gemmt_scratch(&b, &p);
                let mut mem = MemBuffer::new(req.caller_backed(1));
                let lhs = dense(s.n, s.k, 1, cs0, 11);
                let rhs = dense(s.k, s.n, cs0, 1, 12);
                let out = dense(s.n, s.n, 1, cs0, 13);
                (
                    out,
                    (0, 0),
                    Box::new(move |c, _| {
                        <B as Backend<f64>>::gemmt_run_prechecked(
                            &b,
                            &p,
                            c.view_mut(),
                            Accum::Add,
                            lhs.view(),
                            Conj::No,
                            rhs.view(),
                            Conj::No,
                            &-1.0,
                            Par::Seq,
                            MemStack::new(&mut mem),
                        );
                    }),
                )
            }
            // `n` is the order of the triangle, `k` the right-hand sides; `rs`, `cs` are the
            // right-hand side's. The triangle is column-major in the driver's matrix.
            "trsm" => {
                let tc = TrsmCall::new(s.n, s.k, s.flag, s.rs, s.cs);
                let p = <B as Backend<f64>>::trsm_plan(&b, tc, ParShape::Seq);
                let req = <B as Backend<f64>>::trsm_scratch(&b, &p);
                let mut mem = MemBuffer::new(req.caller_backed(1));
                let tri_cs = s.rs.max(s.cs);
                let tri = Buf::new(s.n, s.n, 1, tri_cs, |i, j| {
                    if i == j {
                        2.0
                    } else {
                        h(i, j, 31) / s.n as f64
                    }
                });
                let out = dense(s.n, s.k, s.rs, s.cs, 32);
                (
                    out,
                    (0, s.k),
                    Box::new(move |x, _| {
                        <B as Backend<f64>>::trsm_run_prechecked(
                            &b,
                            &p,
                            tri.view(),
                            Conj::No,
                            x.view_mut(),
                            Par::Seq,
                            MemStack::new(&mut mem),
                        );
                    }),
                )
            }
            "potrf_leaf" => {
                let pc = PotrfLeafCall::new(s.n, s.rs, s.cs);
                let p = <B as Backend<f64>>::potrf_leaf_plan(&b, pc, ParShape::Seq);
                let req = <B as Backend<f64>>::potrf_leaf_scratch(&b, &p);
                let mut mem = MemBuffer::new(req.caller_backed(1));
                let out = Buf::new(s.n, s.n, s.rs, s.cs, |i, j| {
                    if i == j {
                        s.n as f64 + 1.0
                    } else {
                        h(i.max(j), i.min(j), 3)
                    }
                });
                (
                    out,
                    (0, s.n),
                    Box::new(move |a, _| {
                        <B as Backend<f64>>::potrf_leaf_run(
                            &b,
                            &p,
                            a.view_mut(),
                            Default::default(),
                            Par::Seq,
                            MemStack::new(&mut mem),
                        )
                        .expect("positive definite");
                    }),
                )
            }
            // only the panel's columns are restored: the other columns are just permuted
            "lu_leaf" => {
                let lc = LuLeafCall::new(s.m, s.n, s.start, s.end, s.rs, s.cs);
                let p = <B as Backend<f64>>::lu_leaf_plan(&b, lc, ParShape::Seq);
                let req = <B as Backend<f64>>::lu_leaf_scratch(&b, &p);
                let mut mem = MemBuffer::new(req.caller_backed(1));
                index = vec![0; s.end - s.start];
                let out = dense(s.m, s.n, s.rs, s.cs, 1);
                (
                    out,
                    (s.start, s.end),
                    Box::new(move |a, t| {
                        <B as Backend<f64>>::lu_leaf_run(
                            &b,
                            &p,
                            a.view_mut(),
                            s.start,
                            s.end,
                            t,
                            Par::Seq,
                            MemStack::new(&mut mem),
                        );
                    }),
                )
            }
            "swap_rows" => {
                let sc = SwapRowsCall::new(s.m, s.n, s.len, s.rs, s.cs);
                let p = <B as Backend<f64>>::swap_rows_plan(&b, sc, ParShape::Seq);
                let req = <B as Backend<f64>>::swap_rows_scratch(&b, &p);
                let mut mem = MemBuffer::new(req.caller_backed(1));
                // offsets as partial pivoting produces them: anywhere at or below row `j`
                index = (0..s.len)
                    .map(|j| ((h(j, 0, 7) + 1.0) * 0.5 * (s.m - j - 1) as f64) as usize)
                    .collect();
                let out = dense(s.m, s.n, s.rs, s.cs, 5);
                (
                    out,
                    (0, 0),
                    Box::new(move |a, t| {
                        <B as Backend<f64>>::swap_rows_run(
                            &b,
                            &p,
                            a.view_mut(),
                            t,
                            Par::Seq,
                            MemStack::new(&mut mem),
                        );
                    }),
                )
            }
            other => return Err(format!("unknown primitive {other:?}")),
        };
        let saved = out.data.clone();
        Ok(Self {
            run,
            out,
            saved,
            restore_cols,
            index,
        })
    }
}

/// The input of the `llt` or `lu` driver of order `n`, as `driver-bench` builds it.
pub fn driver_input(driver: &str, n: usize) -> Mat<f64> {
    if driver == "llt" {
        Mat::from_fn(n, n, |i, j| {
            if i == j {
                n as f64 + 1.0
            } else {
                h(i.max(j), i.min(j), 3)
            }
        })
    } else {
        Mat::from_fn(n, n, |i, j| h(i, j, 1))
    }
}
