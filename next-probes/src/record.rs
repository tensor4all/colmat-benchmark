//! Class V (#272): the kernel calls of the LLT and LU drivers, recorded in the driver, and each of
//! them timed alone on the matrix it met there. Shared by `probe_v_split` and `probe_v_time`.

use crate::v::{Call, REPS, Shape, TARGET, driver_input, h};
use colmat_base::mat::{MatMut, MatRef};
use colmat_base::workspace::ScratchReq;
use colmat_core::{Accum, Backend, Conj, Mat, NativeBackend, Par, ParShape};
use colmat_lapack::cholesky::{llt_in_place, llt_in_place_scratch};
use colmat_lapack::lu::{lu_in_place, lu_in_place_scratch};
use colmat_primitives::backend::{
    Estimate, GemmCall, GemmtCall, LuLeafCall, PotrfLeafCall, SwapRowsCall, TrsmCall,
};
use colmat_primitives::potrf::{LeafInfo, NonPositivePivot, Regularization};
use dyn_stack::{MemBuffer, MemStack};
use std::hint::black_box;
use std::sync::Mutex;
use std::sync::atomic::{AtomicBool, Ordering};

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
pub struct Rec {
    what: What,
    before: Vec<f64>,
    trans: Vec<usize>,
}

pub struct Forward {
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

pub const NATIVE: N = NativeBackend;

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

/// How [`Driver::alone`] runs a call.
#[derive(Clone, Copy, PartialEq)]
pub enum How {
    /// Through `exec`, as the replay does.
    Replay,
    /// Through `exec`, with the operands it only reads in copies of their own.
    Apart,
    /// The backend called directly on views built once.
    Direct,
    /// Through `exec`, with nothing put back.
    Kept,
}

/// The median time per call of a loop.
fn time(f: impl FnMut()) -> f64 {
    crate::v::time(REPS, TARGET, f)
}

/// The recorded call alone, in a loop, on a copy of the matrix it met in the driver. The view it
/// writes is put back before each repetition, and the time of that is subtracted
/// ([`crate::v::restore_time`]).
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
    // SAFETY: as above
    let once = || unsafe { exec(&what, &mut trans, MemStack::new(mem)) };
    both - crate::v::restore_time(restore, once)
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

/// `rec` on the operands of `v::Op`: hashed values at the same place and strides, and hashed
/// transpositions unless `pivots` keeps the driver's.
fn hashed(rec: &Rec, base: usize, pivots: bool) -> Rec {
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
            let hashed = if pivots { 0 } else { out.trans.len() };
            for (j, t) in out.trans[..hashed].iter_mut().enumerate() {
                *t = ((h(j, 0, 7) + 1.0) * 0.5 * (a.m - j - 1) as f64) as usize;
            }
        }
        What::Leaf(_, a, _, _, _, _) => fill(a, &|i, j| h(i, j, 1)),
    }
    out
}

impl Rec {
    pub fn call(&self) -> Call {
        shape(&self.what)
    }
}

/// One driver on its input of order `n` (`v::driver_input`), at a chosen column stride.
pub struct Driver {
    llt: bool,
    n: usize,
    pub cs: isize,
    src: Vec<f64>,
    a: Aligned,
    base: usize,
    perm: Vec<usize>,
    perm_inv: Vec<usize>,
    mem: MemBuffer,
    /// The replay: the calls, each with the place and length of its transpositions in `trans`.
    calls: Vec<(What, usize, usize)>,
    trans: Vec<usize>,
}

impl Driver {
    /// The `llt` or `lu` driver, and its recorded calls. The column stride is that of
    /// `v::driver_input` plus `pad`.
    ///
    /// # Panics
    /// If the replay of the calls does not give the driver's result bit by bit.
    pub fn record(driver: &str, n: usize, pad: usize) -> (Self, Vec<Rec>) {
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
        let req = if llt {
            llt_in_place_scratch::<f64, _>(&NATIVE, n, cs, ParShape::Seq)
        } else {
            lu_in_place_scratch::<f64, _>(&NATIVE, n, n, cs, ParShape::Seq)
        };
        let mut this = Self {
            llt,
            n,
            cs,
            src,
            a,
            base,
            perm: vec![0; n],
            perm_inv: vec![0; n],
            mem: MemBuffer::new(req.caller_backed(1)),
            calls: Vec::new(),
            trans: vec![0; n],
        };
        let fwd = this.forward();
        fwd.on.store(true, Ordering::Relaxed);
        this.reset();
        this.factor(&fwd);
        let log = fwd.log.into_inner().unwrap();
        let factored = this.a.slice().to_vec();

        // the replay has its transpositions in a buffer of its own
        let t0 = log
            .iter()
            .filter_map(|r| match r.what {
                What::Swap(_, _, t, _) | What::Leaf(_, _, _, _, t, _) => Some(t),
                _ => None,
            })
            .min()
            .unwrap_or(0);
        this.calls = log
            .iter()
            .map(|r| match r.what {
                What::Swap(_, _, t, l) | What::Leaf(_, _, _, _, t, l) => (r.what, (t - t0) / 8, l),
                _ => (r.what, 0, 0),
            })
            .collect();
        this.reset();
        this.replay();
        assert!(
            this.a
                .slice()
                .iter()
                .zip(&factored)
                .all(|(x, y)| x.to_bits() == y.to_bits()),
            "the replay gives the driver's bits"
        );
        (this, log)
    }

    /// The forwarding backend for this matrix, with recording off.
    pub fn forward(&self) -> Forward {
        Forward {
            on: AtomicBool::new(false),
            base: self.base,
            len: self.src.len(),
            log: Mutex::new(Vec::new()),
        }
    }

    /// Puts the input back.
    pub fn reset(&mut self) {
        self.a.slice().copy_from_slice(&self.src);
    }

    /// The factorization, on `b`.
    #[inline]
    pub fn factor<B: Backend<f64>>(&mut self, b: &B) {
        let whole = V {
            ptr: self.base,
            m: self.n,
            n: self.n,
            rs: 1,
            cs: self.cs,
        };
        // SAFETY: the matrix is alive and not otherwise borrowed
        let a = unsafe { whole.get_mut() };
        let stack = MemStack::new(&mut self.mem);
        if self.llt {
            let info = llt_in_place(b, a, Default::default(), Par::Seq, stack);
            black_box(info.expect("positive definite"));
        } else {
            black_box(lu_in_place(
                b,
                a,
                &mut self.perm,
                &mut self.perm_inv,
                Par::Seq,
                stack,
            ));
        }
    }

    /// The recorded calls in the driver's order on its matrix, without the driver.
    #[inline]
    pub fn replay(&mut self) {
        for (what, at, l) in &self.calls {
            let trans = &mut self.trans[*at..*at + *l];
            // SAFETY: the views are of `a`, alive and not otherwise borrowed
            unsafe { exec(what, trans, MemStack::new(&mut self.mem)) };
        }
    }

    /// `rec` with hashed operands in the places the driver has them; `pivots` keeps the driver's
    /// transpositions.
    pub fn hashed(&self, rec: &Rec, pivots: bool) -> Rec {
        hashed(rec, self.base, pivots)
    }

    /// The time of `rec` alone, in ns: the median over the loops of `v::time`.
    pub fn alone(&mut self, rec: &Rec, how: How) -> f64 {
        alone(rec, self.base, &mut self.mem, how)
    }
}
