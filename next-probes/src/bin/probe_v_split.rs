//! Class V (#272): where the residual of the LLT and LU drivers goes (`f64`, one thread,
//! `driver-bench`'s input). The driver runs on a backend that forwards to `NativeBackend` and
//! records its calls; eight times are then compared, in ns:
//!
//! - `whole`: `llt_in_place` or `lu_in_place` on the plain `NativeBackend`;
//! - `replay`: the recorded kernel calls alone, in the driver's order, on the driver's matrix,
//!   with built plans and no clock between them;
//! - `real`: the sum of the calls timed one by one in a loop, on the operands and pivots they
//!   have in the driver;
//! - `kept`: as `real`, but the destinations of `gemm`, `gemmt` and `swap_rows` stay as the last
//!   repetition left them;
//! - `direct`: as `real`, with the views built once outside the loop and the backend called without
//!   the replay's dispatch;
//! - `hashed`: the same sum on hashed operands and pivots, each call at the place in the matrix it
//!   has in the driver, through the same code as `real`;
//! - `apart`: as `hashed`, with every operand of a call in a copy of the matrix of its own,
//!   where the driver has them in one matrix (LLT's product even reads one block twice);
//! - `probe`: the same sum as `probe_v_time` times it (`next_probes::v::Op`, the prediction).
//!
//! The replay costs something of its own per call (it finds the call's kind and rebuilds its
//! views). That is `overhead`: the median of `real - direct` over the calls, times their number;
//! a sum of the differences would add up the noise of the large calls. The terms are then
//!
//! - own time of the driver (plans, pivots, recursion): `whole - replay + overhead`;
//! - sequence, what the calls cost more in the driver's order than alone: `replay - real`;
//! - operands, the error of hashed values and pivots: `real - hashed`;
//! - place, that of operands in separate buffers: `apart - hashed`.
//!
//! Their sum without the last is `whole - (hashed - overhead)`. `whole` and `replay` both contain
//! one reading of the clock (`clock`). `probe - apart` is the error of the probe's own copy of the
//! code and of its smaller buffers. `forwarded` is a control: the driver on the forwarding backend
//! with recording off.
//!
//! Every operand a call writes is put back before each repetition, and the time of that alone is
//! subtracted. The copy also passes through the caches, which the subtraction does not see:
//! `real - kept` shows how much a call's time depends on this. `probe` is the exception: it is the prediction's own timing, which leaves the
//! destinations of `gemm`, `gemmt` and `swap_rows` as the last repetition left them.
//!
//! `whole`, `forwarded` and `replay` are one call per sample, in rotating blocks, with the
//! input copied back outside the timed region, as in `driver-bench`; a block gives its mean,
//! since the clock may tick in 41.7 ns.
//!
//! The time of a call depends on where the stack is: with the same binary, a longer path or
//! environment moved the replay at n = 16 from 890 to 1180 ns. So every block of samples and
//! every repetition of a loop runs at another stack depth, and the medians are over the depths;
//! `*_lo` and `*_hi` are the 10 and 90 % points of the blocks of one process, not a spread between
//! runs.
//!
//! One JSON line per call, then one per cell (driver, order, column stride) and one per primitive.
//!
//! Usage: `probe_v_split [--driver llt|lu|both] [--orders 16,32] [--pad 0,8] [--check]`.
//! `--pad` adds that many elements to the column stride, to tell a cost of the calls from one of
//! a stride that is a power of two. With `--check` nothing is timed: the replay is compared with
//! the driver bit by bit and the recorded calls are printed as in `calls.tsv`.

use colmat_base::mat::{MatMut, MatRef};
use colmat_base::workspace::ScratchReq;
use colmat_core::{Accum, Backend, Conj, Mat, NativeBackend, Par, ParShape};
use colmat_lapack::cholesky::{LltPlan, llt_in_place, llt_in_place_scratch};
use colmat_lapack::lu::{LuPlan, lu_in_place, lu_in_place_scratch};
use colmat_primitives::backend::{
    Estimate, GemmCall, GemmtCall, LuLeafCall, PotrfLeafCall, SwapRowsCall, TrsmCall,
};
use colmat_primitives::potrf::{LeafInfo, NonPositivePivot, Regularization};
use dyn_stack::{MemBuffer, MemStack};
use next_probes::v::{Call, Op, REPS, Shape, TARGET, deeper, depth, driver_input, h};
use std::collections::HashMap;
use std::hint::black_box;
use std::process::ExitCode;
use std::sync::Mutex;
use std::sync::atomic::{AtomicBool, Ordering};
use std::time::{Duration, Instant};

type N = NativeBackend;
type GemmPlan = <N as Backend<f64>>::GemmPlan;
type GemmtPlan = <N as Backend<f64>>::GemmtPlan;
type TrsmPlan = <N as Backend<f64>>::TrsmPlan;
type PotrfPlan = <N as Backend<f64>>::PotrfLeafPlan;
type SwapPlan = <N as Backend<f64>>::SwapRowsPlan;
type LeafPlan = <N as Backend<f64>>::LuLeafPlan;

/// A view as the driver passed it.
#[derive(Clone, Copy)]
struct V {
    ptr: usize,
    m: usize,
    n: usize,
    rs: isize,
    cs: isize,
}

impl V {
    fn of(a: MatRef<'_, f64, usize, usize>) -> Self {
        Self {
            ptr: a.as_ptr() as usize,
            m: a.nrows(),
            n: a.ncols(),
            rs: a.row_stride(),
            cs: a.col_stride(),
        }
    }
    /// The same view of the matrix at `to`, when this one is of the matrix at `from`.
    fn moved(mut self, from: usize, to: usize) -> Self {
        self.ptr = self.ptr - from + to;
        self
    }
    /// # Safety
    /// The view's matrix is alive, and no mutable view of these elements is.
    unsafe fn get<'a>(self) -> MatRef<'a, f64, usize, usize> {
        unsafe { MatRef::from_raw_parts(self.ptr as *const f64, self.m, self.n, self.rs, self.cs) }
    }
    /// # Safety
    /// The view's matrix is alive, and no other view of these elements is.
    unsafe fn get_mut<'a>(self) -> MatMut<'a, f64, usize, usize> {
        unsafe {
            MatMut::from_raw_parts_mut(self.ptr as *mut f64, self.m, self.n, self.rs, self.cs)
        }
    }
}

#[derive(Clone, Copy)]
enum What {
    Gemm(GemmPlan, V, V, V, f64),
    Gemmt(GemmtPlan, V, V, V, f64),
    /// The solve, and whether the triangle is conjugated (which `f64` does not notice).
    Trsm(TrsmPlan, V, Conj, V),
    Potrf(PotrfPlan, V),
    Swap(SwapPlan, V, usize, usize),
    Leaf(LeafPlan, V, usize, usize, usize, usize),
}

/// One recorded call: what it was, and the matrix and transpositions just before it.
struct Rec {
    what: What,
    before: Vec<f64>,
    trans: Vec<usize>,
}

struct Forward {
    on: AtomicBool,
    base: usize,
    len: usize,
    log: Mutex<Vec<Rec>>,
}

impl Forward {
    fn note(&self, what: What, trans: &[usize]) {
        if self.on.load(Ordering::Relaxed) {
            // SAFETY: `base` is the driver's matrix, `len` elements long; the call that is being
            // recorded has not started, and its views are not used while this copy is made
            let before =
                unsafe { std::slice::from_raw_parts(self.base as *const f64, self.len) }.to_vec();
            self.log.lock().unwrap().push(Rec {
                what,
                before,
                trans: trans.to_vec(),
            });
        }
    }
}

const NATIVE: N = NativeBackend;

macro_rules! fwd {
    ($name:ident($($a:ident: $t:ty),*) -> $r:ty) => {
        #[inline]
        fn $name(&self, $($a: $t),*) -> $r {
            <N as Backend<f64>>::$name(&NATIVE, $($a),*)
        }
    };
}

impl Backend<f64> for Forward {
    type GemmPlan = GemmPlan;
    type GemmtPlan = GemmtPlan;
    type TrsmPlan = TrsmPlan;
    type PotrfLeafPlan = PotrfPlan;
    type SwapRowsPlan = SwapPlan;
    type LuLeafPlan = LeafPlan;

    fwd!(gemm_plan(c: GemmCall, p: ParShape) -> GemmPlan);
    fwd!(gemm_scratch(p: &GemmPlan, w: usize) -> ScratchReq);
    fwd!(gemm_estimate(p: &GemmPlan) -> Estimate);
    fwd!(gemmt_plan(c: GemmtCall, p: ParShape) -> GemmtPlan);
    fwd!(gemmt_scratch(p: &GemmtPlan) -> ScratchReq);
    fwd!(gemmt_estimate(p: &GemmtPlan) -> Estimate);
    fwd!(trsm_plan(c: TrsmCall, p: ParShape) -> TrsmPlan);
    fwd!(trsm_scratch(p: &TrsmPlan) -> ScratchReq);
    fwd!(trsm_estimate(p: &TrsmPlan) -> Estimate);
    fwd!(potrf_leaf_plan(c: PotrfLeafCall, p: ParShape) -> PotrfPlan);
    fwd!(potrf_leaf_scratch(p: &PotrfPlan) -> ScratchReq);
    fwd!(potrf_leaf_estimate(p: &PotrfPlan) -> Estimate);
    fwd!(swap_rows_plan(c: SwapRowsCall, p: ParShape) -> SwapPlan);
    fwd!(swap_rows_scratch(p: &SwapPlan) -> ScratchReq);
    fwd!(swap_rows_estimate(p: &SwapPlan) -> Estimate);
    fwd!(lu_leaf_plan(c: LuLeafCall, p: ParShape) -> LeafPlan);
    fwd!(lu_leaf_scratch(p: &LeafPlan) -> ScratchReq);
    fwd!(lu_leaf_estimate(p: &LeafPlan) -> Estimate);

    fn gemm_run(
        &self,
        _: &GemmPlan,
        _: MatMut<'_, f64, usize, usize>,
        _: Accum,
        _: MatRef<'_, f64, usize, usize>,
        _: Conj,
        _: MatRef<'_, f64, usize, usize>,
        _: Conj,
        _: &f64,
        _: Par<'_>,
        _: &mut MemStack,
    ) {
        unreachable!("the LU driver calls the prechecked run");
    }
    #[inline]
    fn gemm_run_prechecked(
        &self,
        plan: &GemmPlan,
        dst: MatMut<'_, f64, usize, usize>,
        accum: Accum,
        lhs: MatRef<'_, f64, usize, usize>,
        cl: Conj,
        rhs: MatRef<'_, f64, usize, usize>,
        cr: Conj,
        alpha: &f64,
        par: Par<'_>,
        stack: &mut MemStack,
    ) {
        assert!(matches!(accum, Accum::Add));
        self.note(
            What::Gemm(*plan, V::of(dst.as_ref()), V::of(lhs), V::of(rhs), *alpha),
            &[],
        );
        NATIVE.gemm_run_prechecked(plan, dst, accum, lhs, cl, rhs, cr, alpha, par, stack)
    }
    fn gemmt_run(
        &self,
        _: &GemmtPlan,
        _: MatMut<'_, f64, usize, usize>,
        _: Accum,
        _: MatRef<'_, f64, usize, usize>,
        _: Conj,
        _: MatRef<'_, f64, usize, usize>,
        _: Conj,
        _: &f64,
        _: Par<'_>,
        _: &mut MemStack,
    ) {
        unreachable!("the LLT driver calls the prechecked run");
    }
    #[inline]
    fn gemmt_run_prechecked(
        &self,
        plan: &GemmtPlan,
        dst: MatMut<'_, f64, usize, usize>,
        accum: Accum,
        lhs: MatRef<'_, f64, usize, usize>,
        cl: Conj,
        rhs: MatRef<'_, f64, usize, usize>,
        cr: Conj,
        alpha: &f64,
        par: Par<'_>,
        stack: &mut MemStack,
    ) {
        assert!(matches!((accum, cl, cr), (Accum::Add, Conj::No, Conj::Yes)));
        self.note(
            What::Gemmt(*plan, V::of(dst.as_ref()), V::of(lhs), V::of(rhs), *alpha),
            &[],
        );
        NATIVE.gemmt_run_prechecked(plan, dst, accum, lhs, cl, rhs, cr, alpha, par, stack)
    }
    fn trsm_run(
        &self,
        _: &TrsmPlan,
        _: MatRef<'_, f64, usize, usize>,
        _: Conj,
        _: MatMut<'_, f64, usize, usize>,
        _: Par<'_>,
        _: &mut MemStack,
    ) {
        unreachable!("the LU driver calls the prechecked run");
    }
    #[inline]
    fn trsm_run_prechecked(
        &self,
        plan: &TrsmPlan,
        tri: MatRef<'_, f64, usize, usize>,
        conj: Conj,
        rhs: MatMut<'_, f64, usize, usize>,
        par: Par<'_>,
        stack: &mut MemStack,
    ) {
        self.note(
            What::Trsm(*plan, V::of(tri), conj, V::of(rhs.as_ref())),
            &[],
        );
        NATIVE.trsm_run_prechecked(plan, tri, conj, rhs, par, stack)
    }
    #[inline]
    fn potrf_leaf_run(
        &self,
        plan: &PotrfPlan,
        a: MatMut<'_, f64, usize, usize>,
        regularization: Regularization<f64>,
        par: Par<'_>,
        stack: &mut MemStack,
    ) -> Result<LeafInfo, NonPositivePivot> {
        self.note(What::Potrf(*plan, V::of(a.as_ref())), &[]);
        NATIVE.potrf_leaf_run(plan, a, regularization, par, stack)
    }
    #[inline]
    fn swap_rows_run(
        &self,
        plan: &SwapPlan,
        mat: MatMut<'_, f64, usize, usize>,
        trans: &[usize],
        par: Par<'_>,
        stack: &mut MemStack,
    ) {
        self.note(
            What::Swap(
                *plan,
                V::of(mat.as_ref()),
                trans.as_ptr() as usize,
                trans.len(),
            ),
            trans,
        );
        <N as Backend<f64>>::swap_rows_run(&NATIVE, plan, mat, trans, par, stack)
    }
    #[inline]
    fn lu_leaf_run(
        &self,
        plan: &LeafPlan,
        a: MatMut<'_, f64, usize, usize>,
        start: usize,
        end: usize,
        trans: &mut [usize],
        par: Par<'_>,
        stack: &mut MemStack,
    ) -> usize {
        self.note(
            What::Leaf(
                *plan,
                V::of(a.as_ref()),
                start,
                end,
                trans.as_ptr() as usize,
                trans.len(),
            ),
            trans,
        );
        <N as Backend<f64>>::lu_leaf_run(&NATIVE, plan, a, start, end, trans, par, stack)
    }
}

/// Runs a recorded call; its transpositions are at `trans`.
///
/// # Safety
/// The views' matrix is alive and not otherwise borrowed.
///
/// Never inlined, so that the replay and the calls timed alone run the same machine code.
#[inline(never)]
unsafe fn exec(what: &What, trans: &mut [usize], stack: &mut MemStack) {
    unsafe {
        match *what {
            What::Gemm(p, d, l, r, alpha) => NATIVE.gemm_run_prechecked(
                &p,
                d.get_mut(),
                Accum::Add,
                l.get(),
                Conj::No,
                r.get(),
                Conj::No,
                &alpha,
                Par::Seq,
                stack,
            ),
            What::Gemmt(p, d, l, r, alpha) => NATIVE.gemmt_run_prechecked(
                &p,
                d.get_mut(),
                Accum::Add,
                l.get(),
                Conj::No,
                r.get(),
                Conj::Yes,
                &alpha,
                Par::Seq,
                stack,
            ),
            What::Trsm(p, t, conj, x) => {
                NATIVE.trsm_run_prechecked(&p, t.get(), conj, x.get_mut(), Par::Seq, stack)
            }
            What::Potrf(p, a) => {
                let run =
                    NATIVE.potrf_leaf_run(&p, a.get_mut(), Default::default(), Par::Seq, stack);
                black_box(run.expect("positive definite"));
            }
            What::Swap(p, a, _, _) => {
                <N as Backend<f64>>::swap_rows_run(&NATIVE, &p, a.get_mut(), trans, Par::Seq, stack)
            }
            What::Leaf(p, a, s, e, _, _) => {
                black_box(<N as Backend<f64>>::lu_leaf_run(
                    &NATIVE,
                    &p,
                    a.get_mut(),
                    s,
                    e,
                    trans,
                    Par::Seq,
                    stack,
                ));
            }
        }
    }
}

/// Samples of one kind in a row, and those dropped at the start of a block.
const BLOCK: usize = 25;
const WARM: usize = 5;

/// Spins for a second before the samples of an order, as `driver-bench` primes a cell.
fn prime() {
    let until = Instant::now() + Duration::from_secs(1);
    let mut x = 0u64;
    while Instant::now() < until {
        for _ in 0..1000 {
            x = black_box(x.wrapping_mul(6364136223846793005).wrapping_add(1));
        }
    }
}

/// The median time per call of a loop, with the settings of `probe_v_time`.
fn time(f: impl FnMut()) -> f64 {
    next_probes::v::time(REPS, TARGET, f)
}

/// The mean without the slowest and fastest 5 % (interrupts).
fn mean(v: &[f64]) -> f64 {
    let mut v = v.to_vec();
    v.sort_by(f64::total_cmp);
    let cut = v.len() / 20;
    let v = &v[cut..v.len() - cut];
    v.iter().sum::<f64>() / v.len() as f64
}

/// `len` doubles at a 128-byte boundary.
struct Aligned(Vec<f64>, usize, usize);
impl Aligned {
    fn new(len: usize) -> Self {
        let v = vec![0.0; len + 16];
        let skip = v.as_ptr().align_offset(128);
        Self(v, skip, len)
    }
    fn slice(&mut self) -> &mut [f64] {
        &mut self.0[self.1..self.1 + self.2]
    }
    fn addr(&mut self) -> usize {
        self.slice().as_mut_ptr() as usize
    }
}

/// The name of a call's primitive, and its shape as `calls.tsv` has it.
fn shape(what: &What) -> Call {
    let (name, s) = match *what {
        What::Gemm(_, d, l, _, _) => (
            "gemm",
            Shape {
                m: d.m,
                n: d.n,
                k: l.n,
                rs: 1,
                cs: d.cs,
                ..Default::default()
            },
        ),
        What::Gemmt(_, d, l, _, _) => (
            "gemmt",
            Shape {
                n: d.n,
                k: l.n,
                rs: 1,
                cs: d.cs,
                ..Default::default()
            },
        ),
        What::Potrf(_, a) => (
            "potrf_leaf",
            Shape {
                n: a.n,
                rs: a.rs,
                cs: a.cs,
                ..Default::default()
            },
        ),
        What::Trsm(_, t, _, x) => (
            "trsm",
            Shape {
                n: t.n,
                k: x.n,
                // LU solves with a unit triangle; LLT, whose panel is a transposed view, not
                flag: x.rs == 1,
                rs: x.rs,
                cs: x.cs,
                ..Default::default()
            },
        ),
        What::Swap(_, a, _, len) => (
            "swap_rows",
            Shape {
                m: a.m,
                n: a.n,
                rs: a.rs,
                cs: a.cs,
                len,
                ..Default::default()
            },
        ),
        What::Leaf(_, a, start, end, _, _) => (
            "lu_leaf",
            Shape {
                m: a.m,
                n: a.n,
                rs: a.rs,
                cs: a.cs,
                start,
                end,
                ..Default::default()
            },
        ),
    };
    Call {
        primitive: name.to_owned(),
        shape: s,
    }
}

/// How `alone` runs a call.
#[derive(Clone, Copy, PartialEq)]
enum How {
    /// Through `exec`, as the replay does.
    Replay,
    /// Through `exec`, with the operands it only reads in copies of their own.
    Apart,
    /// The backend called directly on views built once.
    Direct,
    /// Through `exec`, with nothing put back.
    Kept,
}

/// The recorded call alone, in a loop, on a copy of the matrix it met in the driver. The view it
/// writes is put back before each repetition, and the time of that alone is subtracted.
fn alone(rec: &Rec, base: usize, mem: &mut MemBuffer, how: How) -> f64 {
    let apart = how == How::Apart;
    let mut bufs = [(); 3].map(|()| Aligned::new(rec.before.len()));
    for buf in &mut bufs {
        buf.slice().copy_from_slice(&rec.before);
    }
    let [to, second, third] = bufs.each_mut().map(Aligned::addr);
    let at = |v: V| v.moved(base, to);
    let lhs = |v: V| v.moved(base, if apart { second } else { to });
    let rhs = |v: V| v.moved(base, if apart { third } else { to });
    // the call on the copy, and the view it writes
    let (what, v) = match rec.what {
        What::Gemm(p, d, l, r, al) => (What::Gemm(p, at(d), lhs(l), rhs(r), al), d),
        What::Gemmt(p, d, l, r, al) => (What::Gemmt(p, at(d), lhs(l), rhs(r), al), d),
        What::Trsm(p, t, c, x) => (What::Trsm(p, lhs(t), c, at(x)), x),
        What::Potrf(p, a) => (What::Potrf(p, at(a)), a),
        What::Swap(p, a, t, len) => (What::Swap(p, at(a), t, len), a),
        What::Leaf(p, a, s, e, t, len) => (What::Leaf(p, at(a), s, e, t, len), a),
    };
    // its contiguous runs in memory: first element, length, distance and number
    let first = (v.ptr - base) / 8;
    let (len, step, count) = if v.rs == 1 {
        (v.m, v.cs as usize, v.n)
    } else {
        assert_eq!(v.cs, 1, "a view of the driver's matrix or of its transpose");
        (v.n, v.rs as usize, v.m)
    };
    let mut trans = rec.trans.clone();
    let count = if how == How::Kept { 0 } else { count };
    let restore = || {
        for i in 0..count {
            let at = first + i * step;
            // SAFETY: a run of the recorded view, inside both buffers, which do not overlap
            unsafe {
                std::ptr::copy_nonoverlapping(
                    rec.before.as_ptr().add(at),
                    (to as *mut f64).add(at),
                    len,
                );
            }
        }
        black_box(to);
    };
    let both = if how == How::Direct {
        // SAFETY: as below
        unsafe { direct(&what, &mut trans, mem, &restore) }
    } else {
        time(|| {
            restore();
            // SAFETY: the views are of `bufs`, alive here and not borrowed
            unsafe { exec(&what, &mut trans, MemStack::new(mem)) };
        })
    };
    both - time(restore)
}

/// The time of `restore` and the call, as `exec` makes it but with nothing around it in the loop.
///
/// # Safety
/// As `exec`; `restore` writes only elements of the view the call writes.
unsafe fn direct(
    what: &What,
    trans: &mut [usize],
    mem: &mut MemBuffer,
    restore: &impl Fn(),
) -> f64 {
    // SAFETY: the caller's
    unsafe {
        match *what {
            What::Gemm(p, d, l, r, alpha) => {
                let (l, r) = (l.get(), r.get());
                time(|| {
                    restore();
                    let (d, stack) = (d.get_mut(), MemStack::new(mem));
                    NATIVE.gemm_run_prechecked(
                        &p,
                        d,
                        Accum::Add,
                        l,
                        Conj::No,
                        r,
                        Conj::No,
                        &alpha,
                        Par::Seq,
                        stack,
                    )
                })
            }
            What::Gemmt(p, d, l, r, alpha) => {
                let (l, r) = (l.get(), r.get());
                time(|| {
                    restore();
                    let (d, stack) = (d.get_mut(), MemStack::new(mem));
                    NATIVE.gemmt_run_prechecked(
                        &p,
                        d,
                        Accum::Add,
                        l,
                        Conj::No,
                        r,
                        Conj::Yes,
                        &alpha,
                        Par::Seq,
                        stack,
                    )
                })
            }
            What::Trsm(p, t, conj, x) => {
                let t = t.get();
                time(|| {
                    restore();
                    let (x, stack) = (x.get_mut(), MemStack::new(mem));
                    NATIVE.trsm_run_prechecked(&p, t, conj, x, Par::Seq, stack)
                })
            }
            What::Potrf(p, a) => time(|| {
                restore();
                let (a, stack) = (a.get_mut(), MemStack::new(mem));
                let run = NATIVE.potrf_leaf_run(&p, a, Default::default(), Par::Seq, stack);
                black_box(run.expect("positive definite"));
            }),
            What::Swap(p, a, _, _) => time(|| {
                restore();
                let (a, stack) = (a.get_mut(), MemStack::new(mem));
                <N as Backend<f64>>::swap_rows_run(&NATIVE, &p, a, trans, Par::Seq, stack)
            }),
            What::Leaf(p, a, s, e, _, _) => time(|| {
                restore();
                let (a, stack) = (a.get_mut(), MemStack::new(mem));
                black_box(<N as Backend<f64>>::lu_leaf_run(
                    &NATIVE,
                    &p,
                    a,
                    s,
                    e,
                    trans,
                    Par::Seq,
                    stack,
                ));
            }),
        }
    }
}

/// `rec` on the operands of `next_probes::v::Op`: hashed values at the same place and strides.
fn hashed(rec: &Rec, base: usize) -> Rec {
    let mut out = Rec {
        what: rec.what,
        before: rec.before.clone(),
        trans: rec.trans.clone(),
    };
    let mut fill = |v: V, f: &dyn Fn(usize, usize) -> f64| {
        let first = (v.ptr - base) / 8;
        for j in 0..v.n {
            for i in 0..v.m {
                out.before[first + i * v.rs as usize + j * v.cs as usize] = f(i, j);
            }
        }
    };
    match rec.what {
        What::Gemm(_, d, l, r, _) => {
            fill(l, &|i, j| h(i, j, 11));
            fill(r, &|i, j| h(i, j, 12));
            fill(d, &|i, j| h(i, j, 13));
        }
        What::Gemmt(_, d, l, r, _) => {
            // the driver's two operands are one block and its transpose: one content here
            assert_eq!(l.ptr, r.ptr);
            fill(l, &|i, j| h(i, j, 11));
            fill(d, &|i, j| h(i, j, 13));
        }
        What::Potrf(_, a) => {
            let n = a.n as f64;
            fill(a, &|i, j| {
                if i == j {
                    n + 1.0
                } else {
                    h(i.max(j), i.min(j), 3)
                }
            });
        }
        What::Trsm(_, t, _, x) => {
            let n = t.n as f64;
            fill(t, &|i, j| if i == j { 2.0 } else { h(i, j, 31) / n });
            fill(x, &|i, j| h(i, j, 32));
        }
        What::Swap(_, a, _, _) => {
            fill(a, &|i, j| h(i, j, 5));
            for (j, t) in out.trans.iter_mut().enumerate() {
                *t = ((h(j, 0, 7) + 1.0) * 0.5 * (a.m - j - 1) as f64) as usize;
            }
        }
        What::Leaf(_, a, _, _, _, _) => fill(a, &|i, j| h(i, j, 1)),
    }
    out
}

fn split(driver: &str, n: usize, pad: usize, samples: usize) {
    let llt = driver == "llt";
    let src_mat: Mat<f64> = driver_input(driver, n);
    let cs = src_mat.col_stride() + pad as isize;
    let len = cs as usize * n;
    let mut src = vec![0.0; len];
    for j in 0..n {
        for i in 0..n {
            src[i + j * cs as usize] = src_mat[(i, j)];
        }
    }
    let mut a = Aligned::new(len);
    let base = a.addr();
    let whole = V {
        ptr: base,
        m: n,
        n,
        rs: 1,
        cs,
    };
    let (mut perm, mut perm_inv) = (vec![0usize; n], vec![0usize; n]);
    let req = if llt {
        llt_in_place_scratch::<f64, _>(&NATIVE, n, cs, ParShape::Seq)
    } else {
        lu_in_place_scratch::<f64, _>(&NATIVE, n, n, cs, ParShape::Seq)
    };
    let mut mem = MemBuffer::new(req.caller_backed(1));
    let fwd = Forward {
        on: AtomicBool::new(true),
        base,
        len,
        log: Mutex::new(Vec::new()),
    };
    macro_rules! factor {
        ($b:expr) => {
            // SAFETY: the matrix is alive and not otherwise borrowed
            let a = unsafe { whole.get_mut() };
            let stack = MemStack::new(&mut mem);
            if llt {
                let info = llt_in_place($b, a, Default::default(), Par::Seq, stack);
                black_box(info.expect("positive definite"));
            } else {
                black_box(lu_in_place(
                    $b,
                    a,
                    &mut perm,
                    &mut perm_inv,
                    Par::Seq,
                    stack,
                ));
            }
        };
    }

    a.slice().copy_from_slice(&src);
    factor!(&fwd);
    fwd.on.store(false, Ordering::Relaxed);
    let log = std::mem::take(&mut *fwd.log.lock().unwrap());
    let factored = a.slice().to_vec();

    // the replay: the calls on the driver's matrix, their transpositions in a buffer of its own
    let t0 = log
        .iter()
        .filter_map(|r| match r.what {
            What::Swap(_, _, t, _) | What::Leaf(_, _, _, _, t, _) => Some(t),
            _ => None,
        })
        .min()
        .unwrap_or(0);
    let calls: Vec<(What, usize, usize)> = log
        .iter()
        .map(|r| match r.what {
            What::Swap(_, _, t, l) | What::Leaf(_, _, _, _, t, l) => (r.what, (t - t0) / 8, l),
            _ => (r.what, 0, 0),
        })
        .collect();
    let mut trans = vec![0usize; n];
    let mut replay = |mem: &mut MemBuffer| {
        for (what, at, l) in &calls {
            // SAFETY: the views are of `a`, alive and not otherwise borrowed
            unsafe { exec(what, &mut trans[*at..*at + *l], MemStack::new(mem)) };
        }
    };
    a.slice().copy_from_slice(&src);
    replay(&mut mem);
    assert!(
        a.slice()
            .iter()
            .zip(&factored)
            .all(|(x, y)| x.to_bits() == y.to_bits()),
        "the replay gives the driver's bits"
    );
    if samples == 0 {
        // the recorded shapes, to set against `calls.tsv`
        for rec in &log {
            println!("{driver}\t{n}\ttop\t{}", shape(&rec.what).columns());
        }
        return;
    }

    // one call per sample, in blocks of one kind as `driver-bench` runs them, the kinds rotating;
    // the first samples of a block, which follow another kind, are dropped
    prime();
    let mut t: [Vec<f64>; 4] = Default::default();
    let blocks = samples.div_ceil(BLOCK);
    for block in 0..blocks {
        for k in 0..3 {
            let which = (block + k) % 3;
            let mut sum = 0.0;
            deeper(depth(block), &mut || {
                for s in 0..BLOCK + WARM {
                    a.slice().copy_from_slice(&src);
                    let start = Instant::now();
                    match which {
                        0 => {
                            factor!(&NATIVE);
                        }
                        1 => {
                            factor!(&fwd);
                        }
                        _ => replay(&mut mem),
                    }
                    let d = start.elapsed().as_nanos() as f64;
                    if s >= WARM {
                        sum += d;
                    }
                }
            });
            t[which].push(sum / BLOCK as f64);
        }
        for _ in 0..BLOCK {
            let start = Instant::now();
            t[3].push(black_box(start).elapsed().as_nanos() as f64);
        }
    }
    let plan = if llt {
        time(|| {
            let n = black_box(n);
            black_box(LltPlan::new::<f64, _>(&NATIVE, n, cs, ParShape::Seq));
        })
    } else {
        time(|| {
            let m = black_box(n);
            black_box(LuPlan::new::<f64, _>(&NATIVE, m, n, cs, ParShape::Seq));
        })
    };

    let mut probe: HashMap<Call, f64> = HashMap::new();
    let primitives: &[&str] = if llt {
        &["potrf_leaf", "trsm", "gemmt"]
    } else {
        &["lu_leaf", "swap_rows", "trsm", "gemm"]
    };
    let mut by: Vec<(&str, usize, [f64; 6])> =
        primitives.iter().map(|&p| (p, 0, [0.0; 6])).collect();
    let mut over = Vec::new();
    let cell = format!("\"driver\":\"{driver}\",\"n\":{n},\"cs\":{cs}");
    for rec in &log {
        let call = shape(&rec.what);
        let real = alone(rec, base, &mut mem, How::Replay);
        let direct = alone(rec, base, &mut mem, How::Direct);
        over.push(real - direct);
        // the others cannot run on their own result
        let kept = match rec.what {
            What::Gemm(..) | What::Gemmt(..) | What::Swap(..) => {
                alone(rec, base, &mut mem, How::Kept)
            }
            _ => real,
        };
        // not shared between calls of one shape: they are at other places of the matrix
        let on_hash = hashed(rec, base);
        let hash = alone(&on_hash, base, &mut mem, How::Replay);
        let apart = alone(&on_hash, base, &mut mem, How::Apart);
        let o = *probe.entry(call.clone()).or_insert_with(|| {
            let mut op = Op::new(&call).unwrap();
            let both = time(|| {
                op.restore();
                op.run();
                black_box(&mut op);
            });
            both - time(|| {
                op.restore();
                black_box(&mut op);
            })
        });
        println!(
            "{{{cell},\"call\":\"{}\",\"real\":{real:.1},\"kept\":{kept:.1},\"direct\":{direct:.1},\"hashed\":{hash:.1},\"apart\":{apart:.1},\"probe\":{o:.1}}}",
            call.columns().replace('\t', " ")
        );
        let row = by.iter_mut().find(|r| r.0 == call.primitive).unwrap();
        row.1 += 1;
        for (sum, ns) in row.2.iter_mut().zip([real, kept, direct, hash, apart, o]) {
            *sum += ns;
        }
    }
    let [real, kept, direct, hash, apart, probe] =
        [0, 1, 2, 3, 4, 5].map(|i| by.iter().map(|r| r.2[i]).sum::<f64>());
    let clock = mean(&t[3]);
    let at = |v: &[f64], q: f64| {
        let mut v = v.to_vec();
        v.sort_by(f64::total_cmp);
        v[((v.len() - 1) as f64 * q).round() as usize]
    };
    let overhead = at(&over, 0.5) * over.len() as f64;
    print!("{{{cell},\"blocks\":{blocks}");
    for (name, v) in [("whole", &t[0]), ("forwarded", &t[1]), ("replay", &t[2])] {
        print!(
            ",\"{name}\":{:.1},\"{name}_lo\":{:.1},\"{name}_hi\":{:.1}",
            at(v, 0.5),
            at(v, 0.1),
            at(v, 0.9)
        );
    }
    println!(
        ",\"clock\":{clock:.1},\"plan\":{plan:.1},\"overhead\":{overhead:.1},\"real\":{real:.1},\"kept\":{kept:.1},\"direct\":{direct:.1},\"hashed\":{hash:.1},\"apart\":{apart:.1},\"probe\":{probe:.1}}}"
    );
    for (p, c, [r, k, d, h, a, o]) in by {
        println!(
            "{{{cell},\"primitive\":\"{p}\",\"calls\":{c},\"real\":{r:.1},\"kept\":{k:.1},\"direct\":{d:.1},\"hashed\":{h:.1},\"apart\":{a:.1},\"probe\":{o:.1}}}"
        );
    }
}

fn main() -> ExitCode {
    let mut drivers = vec!["llt", "lu"];
    let mut orders = vec![16, 24, 32, 48, 64, 96, 128, 192, 256];
    let mut pads = vec![0];
    let mut check = false;
    let list = |v: Option<String>| -> Option<Vec<usize>> {
        v?.split(',').map(|x| x.trim().parse().ok()).collect()
    };
    let mut args = std::env::args().skip(1);
    while let Some(arg) = args.next() {
        let ok = match arg.as_str() {
            "--driver" => match args.next().as_deref() {
                Some("llt") => {
                    drivers = vec!["llt"];
                    true
                }
                Some("lu") => {
                    drivers = vec!["lu"];
                    true
                }
                Some("both") => true,
                _ => false,
            },
            "--orders" => list(args.next()).map(|v| orders = v).is_some() && !orders.contains(&0),
            "--pad" => list(args.next()).map(|v| pads = v).is_some(),
            "--check" => {
                check = true;
                true
            }
            _ => false,
        };
        if !ok {
            eprintln!(
                "usage: probe_v_split [--driver llt|lu|both] [--orders 16,32] [--pad 0,8] [--check]"
            );
            return ExitCode::from(2);
        }
    }
    for driver in drivers {
        for &n in &orders {
            for &pad in &pads {
                // 40 to 120 blocks, each at its own stack depth
                let samples = (24_000_000 / (n * n * n + 1)).clamp(1000, 3000);
                split(driver, n, pad, if check { 0 } else { samples });
            }
        }
    }
    ExitCode::SUCCESS
}
