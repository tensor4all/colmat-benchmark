//! Prototype (#272): where the LU driver's residual goes (`f64`, one thread, `driver-bench`'s
//! input). The driver runs on a backend that forwards to `NativeBackend` and records its calls;
//! four times are then compared, in ns:
//!
//! - `driver`: `lu_in_place` on the plain `NativeBackend`;
//! - `replay`: the recorded kernel calls alone, in the driver's order, on the driver's matrix,
//!   with built plans and no clock between them;
//! - `real`: the sum of the calls timed one by one in a loop, on the operands and pivots they
//!   have in the driver;
//! - `hashed`: the same sum on hashed operands and pivots, through the same code as `real`;
//! - `probe`: the same sum as `probe_v_time` times it (`next_probes::v::Op`, the prediction).
//!
//! `driver - replay` is the driver's own time (plans, pivots, recursion), `replay - real` what a
//! call costs more inside the sequence than alone, `real - hashed` the error of the operands,
//! `hashed - probe` that of the probe's own copy of the code. `forwarded` is a control: the
//! driver on the forwarding backend with recording off.
//!
//! `driver`, `forwarded` and `replay` are one call per sample, in rotating blocks, with the
//! input copied back outside the timed region, as in `driver-bench`; a block gives its mean,
//! since the clock may tick in 41.7 ns.
//!
//! The time of a call depends on where the stack is: with the same binary, a longer path or
//! environment moved the replay at n = 16 from 890 to 1180 ns. So every block of samples and
//! every repetition of a loop runs at another stack depth, and the medians are over the depths;
//! `*_lo` and `*_hi` are the 10 and 90 % points of the blocks.
//!
//! One JSON line per call, then one per order and one per primitive.
//!
//! Usage: `probe_lu_split [orders [check]]`. With `check`, nothing is timed: the replay is
//! compared with the driver bit by bit and the recorded calls are printed as in `calls.tsv`.

use colmat_base::mat::{MatMut, MatRef};
use colmat_base::workspace::ScratchReq;
use colmat_core::{Accum, Backend, Conj, Mat, NativeBackend, Par, ParShape};
use colmat_lapack::lu::{LuPlan, lu_in_place, lu_in_place_scratch};
use colmat_primitives::backend::{
    Estimate, GemmCall, GemmtCall, LuLeafCall, PotrfLeafCall, SwapRowsCall, TrsmCall,
};
use colmat_primitives::potrf::{LeafInfo, NonPositivePivot, Regularization};
use dyn_stack::{MemBuffer, MemStack};
use next_probes::v::{Call, Op, Shape, driver_input, h};
use std::collections::HashMap;
use std::hint::black_box;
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
    Trsm(TrsmPlan, V, V),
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
        unreachable!("LU has no gemmt");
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
        self.note(What::Trsm(*plan, V::of(tri), V::of(rhs.as_ref())), &[]);
        NATIVE.trsm_run_prechecked(plan, tri, conj, rhs, par, stack)
    }
    fn potrf_leaf_run(
        &self,
        _: &PotrfPlan,
        _: MatMut<'_, f64, usize, usize>,
        _: Regularization<f64>,
        _: Par<'_>,
        _: &mut MemStack,
    ) -> Result<LeafInfo, NonPositivePivot> {
        unreachable!("LU has no Cholesky leaf");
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
            What::Trsm(p, t, x) => {
                NATIVE.trsm_run_prechecked(&p, t.get(), Conj::No, x.get_mut(), Par::Seq, stack)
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

const REPS: usize = 21;
const TARGET: Duration = Duration::from_millis(1);

/// Runs `f` below `k` more stack frames.
#[inline(never)]
fn deeper(k: usize, f: &mut dyn FnMut()) {
    let pad = black_box([0u8; 16]);
    if k == 0 {
        f();
    } else {
        deeper(k - 1, f);
    }
    black_box(&pad);
}

/// The depth of the `i`-th block or repetition: scattered over 0..256 frames.
fn depth(i: usize) -> usize {
    i.wrapping_mul(157) % 256
}

/// The median time per call of a loop: `probe_v_time`'s rule.
fn time(mut f: impl FnMut()) -> f64 {
    let mut iters = 1u64;
    loop {
        let start = Instant::now();
        for _ in 0..iters {
            f();
        }
        let took = start.elapsed();
        if took >= TARGET / 4 || iters >= 1 << 30 {
            iters = ((TARGET.as_secs_f64() / took.as_secs_f64().max(1e-9) * iters as f64) as u64)
                .max(1);
            break;
        }
        iters *= 2;
    }
    median(
        (0..REPS)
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
            .collect(),
    )
}

fn median(mut v: Vec<f64>) -> f64 {
    v.sort_by(f64::total_cmp);
    v[v.len() / 2]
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
        What::Trsm(_, t, x) => (
            "trsm",
            Shape {
                n: t.n,
                k: x.n,
                flag: true,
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

/// The recorded call alone, in a loop, on a copy of the matrix it met in the driver. What it
/// overwrites with something else (the leaf's panel, the solve's right-hand sides) is put back
/// before each repetition, and the time of that alone is subtracted, as in `probe_v_time`.
fn alone(rec: &Rec, base: usize, mem: &mut MemBuffer) -> f64 {
    let mut buf = Aligned::new(rec.before.len());
    buf.slice().copy_from_slice(&rec.before);
    let to = buf.addr();
    let (what, view, cols) = match rec.what {
        What::Gemm(p, d, l, r, al) => (
            What::Gemm(
                p,
                d.moved(base, to),
                l.moved(base, to),
                r.moved(base, to),
                al,
            ),
            d,
            0..0,
        ),
        What::Trsm(p, t, x) => (
            What::Trsm(p, t.moved(base, to), x.moved(base, to)),
            x,
            0..x.n,
        ),
        What::Swap(p, a, t, len) => (What::Swap(p, a.moved(base, to), t, len), a, 0..0),
        What::Leaf(p, a, s, e, t, len) => (What::Leaf(p, a.moved(base, to), s, e, t, len), a, s..e),
    };
    let first = (view.ptr - base) / 8;
    let mut trans = rec.trans.clone();
    let restore = || {
        for j in cols.clone() {
            let at = first + j * view.cs as usize;
            // SAFETY: a column of the recorded view, inside both buffers, which do not overlap
            unsafe {
                std::ptr::copy_nonoverlapping(
                    rec.before.as_ptr().add(at),
                    (to as *mut f64).add(at),
                    view.m,
                );
            }
        }
        black_box(to);
    };
    let both = time(|| {
        restore();
        // SAFETY: the views are of `buf`, alive here and not borrowed
        unsafe { exec(&what, &mut trans, MemStack::new(mem)) };
    });
    if cols.is_empty() {
        both
    } else {
        both - time(restore)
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
        What::Trsm(_, t, x) => {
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

fn split(n: usize, samples: usize) {
    let src_mat: Mat<f64> = driver_input("lu", n);
    let cs = src_mat.col_stride();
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
    let req = lu_in_place_scratch::<f64, _>(&NATIVE, n, n, cs, ParShape::Seq).caller_backed(1);
    let mut mem = MemBuffer::new(req);
    let fwd = Forward {
        on: AtomicBool::new(true),
        base,
        len,
        log: Mutex::new(Vec::new()),
    };
    macro_rules! lu {
        ($b:expr) => {
            // SAFETY: the matrix is alive and not otherwise borrowed
            black_box(lu_in_place(
                $b,
                unsafe { whole.get_mut() },
                &mut perm,
                &mut perm_inv,
                Par::Seq,
                MemStack::new(&mut mem),
            ))
        };
    }

    a.slice().copy_from_slice(&src);
    lu!(&fwd);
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
        .unwrap();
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
    assert_eq!(
        a.slice(),
        &factored[..],
        "the replay gives the driver's bits"
    );
    if samples == 0 {
        // the recorded shapes, to set against `calls.tsv`
        for rec in &log {
            println!("lu\t{n}\ttop\t{}", shape(&rec.what).columns());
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
                            lu!(&NATIVE);
                        }
                        1 => {
                            lu!(&fwd);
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
    let plan = time(|| {
        black_box(LuPlan::new::<f64, _>(
            &NATIVE,
            black_box(n),
            n,
            cs,
            ParShape::Seq,
        ));
    });

    let mut probe: HashMap<Call, f64> = HashMap::new();
    let mut on_hash: HashMap<Call, f64> = HashMap::new();
    let mut by: Vec<(&str, usize, f64, f64, f64)> = ["lu_leaf", "swap_rows", "trsm", "gemm"]
        .map(|p| (p, 0, 0.0, 0.0, 0.0))
        .to_vec();
    for rec in &log {
        let call = shape(&rec.what);
        let real = alone(rec, base, &mut mem);
        let hash = *on_hash
            .entry(call.clone())
            .or_insert_with(|| alone(&hashed(rec, base), base, &mut mem));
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
            "{{\"n\":{n},\"call\":\"{}\",\"real\":{real:.1},\"hashed\":{hash:.1},\"probe\":{o:.1}}}",
            call.columns().replace('\t', " ")
        );
        let row = by.iter_mut().find(|r| r.0 == call.primitive).unwrap();
        row.1 += 1;
        row.2 += real;
        row.3 += hash;
        row.4 += o;
    }
    let real: f64 = by.iter().map(|r| r.2).sum();
    let hash: f64 = by.iter().map(|r| r.3).sum();
    let probe: f64 = by.iter().map(|r| r.4).sum();
    let clock = mean(&t[3]);
    let at = |v: &[f64], q: f64| {
        let mut v = v.to_vec();
        v.sort_by(f64::total_cmp);
        v[((v.len() - 1) as f64 * q).round() as usize]
    };
    print!("{{\"n\":{n},\"blocks\":{blocks}");
    for (name, v) in [("driver", &t[0]), ("forwarded", &t[1]), ("replay", &t[2])] {
        print!(
            ",\"{name}\":{:.1},\"{name}_lo\":{:.1},\"{name}_hi\":{:.1}",
            at(v, 0.5),
            at(v, 0.1),
            at(v, 0.9)
        );
    }
    println!(
        ",\"clock\":{clock:.1},\"plan\":{plan:.1},\"real\":{real:.1},\"hashed\":{hash:.1},\"probe\":{probe:.1}}}"
    );
    for (p, c, r, h, o) in by {
        println!(
            "{{\"n\":{n},\"primitive\":\"{p}\",\"calls\":{c},\"real\":{r:.1},\"hashed\":{h:.1},\"probe\":{o:.1}}}"
        );
    }
}

fn main() {
    let orders = std::env::args()
        .nth(1)
        .unwrap_or_else(|| "16,24,32,48,64,96,128,192,256".to_owned());
    let check = std::env::args().nth(2).is_some_and(|a| a == "check");
    for n in orders.split(',') {
        let n: usize = n.trim().parse().expect("orders: a list like 16,32");
        // 40 to 120 blocks, each at its own stack depth
        let samples = (24_000_000 / (n * n * n + 1)).clamp(1000, 3000);
        split(n, if check { 0 } else { samples });
    }
}
