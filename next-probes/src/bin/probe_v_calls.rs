//! Class V (#272): the primitive calls one `llt_in_place` / `lu_in_place` makes, with their
//! shapes, from `trace-plans`. Writes `calls.tsv` to stdout: `driver order role` then the call.
//!
//! A `trsm` or `gemmt` runs products of its own, which the trace records after it. Each is traced
//! alone on the same shape; the records that follow it in the driver must equal that trace and are
//! marked `nested`, so that the parent's measured time is the only one counted. A mismatch is an
//! error.

use colmat_core::{Backend, NativeBackend, Par};
use colmat_lapack::cholesky::{llt_in_place, llt_in_place_scratch};
use colmat_lapack::lu::{lu_in_place, lu_in_place_scratch};
use colmat_primitives::trace::{Primitive, TracedPlan, record};
use dyn_stack::{MemBuffer, MemStack};
use next_probes::v::{Call, Op, Shape, driver_input};
use std::process::ExitCode;

type B = NativeBackend;

/// The call a traced plan was made for; `cs0` is the driver matrix's column stride.
fn call(t: &TracedPlan, cs0: isize) -> Result<Call, String> {
    let name;
    let mut s = Shape {
        rs: 1,
        cs: cs0,
        ..Shape::default()
    };
    macro_rules! get {
        ($ty:ident) => {
            t.plan::<<B as Backend<f64>>::$ty>()
                .ok_or_else(|| format!("unexpected plan type: {t:?}"))?
                .call()
        };
    }
    match t.primitive() {
        Primitive::Gemm => {
            name = "gemm";
            let c = get!(GemmPlan);
            (s.m, s.n, s.k) = (c.m, c.n, c.k);
        }
        Primitive::Gemmt => {
            name = "gemmt";
            let c = get!(GemmtPlan);
            (s.n, s.k, s.flag) = (c.n, c.k, c.strict);
        }
        Primitive::Trsm => {
            name = "trsm";
            let c = get!(TrsmPlan);
            (s.n, s.k, s.flag, s.rs, s.cs) = (c.n, c.k, c.unit, c.rhs_row_stride, c.rhs_col_stride);
        }
        Primitive::PotrfLeaf => {
            name = "potrf_leaf";
            let c = get!(PotrfLeafPlan);
            (s.n, s.rs, s.cs) = (c.n, c.row_stride, c.col_stride);
        }
        Primitive::SwapRows => {
            name = "swap_rows";
            let c = get!(SwapRowsPlan);
            (s.m, s.n, s.len, s.rs, s.cs) = (c.m, c.n, c.len, c.row_stride, c.col_stride);
        }
        Primitive::LuLeaf => {
            name = "lu_leaf";
            let c = get!(LuLeafPlan);
            (s.m, s.n, s.start, s.end, s.rs, s.cs) =
                (c.m, c.n, c.start, c.end, c.row_stride, c.col_stride);
        }
        other => return Err(format!("unexpected primitive {other:?}")),
    }
    Ok(Call {
        primitive: name.to_owned(),
        shape: s,
    })
}

fn driver(name: &str, n: usize) -> Result<(), String> {
    let mut a = driver_input(name, n);
    let cs0 = a.col_stride();
    let b = NativeBackend;
    let traced = if name == "llt" {
        let req = llt_in_place_scratch::<f64, B>(&b, n, cs0, Par::Seq.shape());
        let mut mem = MemBuffer::new(req.caller_backed(1));
        let (res, traced) = record(|| {
            llt_in_place(
                &b,
                a.as_mut(),
                Default::default(),
                Par::Seq,
                MemStack::new(&mut mem),
            )
        });
        res.map_err(|e| format!("llt {n}: {e:?}"))?;
        traced
    } else {
        let req = lu_in_place_scratch::<f64, B>(&b, n, n, cs0, Par::Seq.shape());
        let mut mem = MemBuffer::new(req.caller_backed(1));
        let mut perm = vec![0usize; n];
        let mut inv = vec![0usize; n];
        let ((), traced) = record(|| {
            let _ = lu_in_place(
                &b,
                a.as_mut(),
                &mut perm,
                &mut inv,
                Par::Seq,
                MemStack::new(&mut mem),
            );
        });
        traced
    };
    let calls = traced
        .iter()
        .filter(|t| !matches!(t.primitive(), Primitive::Llt | Primitive::Lu))
        .map(|t| call(t, cs0))
        .collect::<Result<Vec<_>, _>>()?;
    println!("{name}\t{n}\tdriver_plan\tdriver_plan\t{n}\t{n}\t0\t0\t1\t{cs0}\t0\t0\t0");
    let mut i = 0;
    while i < calls.len() {
        let top = &calls[i];
        println!("{name}\t{n}\ttop\t{}", top.columns());
        i += 1;
        if top.primitive != "trsm" && top.primitive != "gemmt" {
            continue;
        }
        let mut op = Op::new(top)?;
        let ((), alone) = record(|| op.run());
        let alone = alone
            .iter()
            .map(|t| call(t, cs0))
            .collect::<Result<Vec<_>, _>>()?;
        if alone.first().map(|c| (&c.primitive, c.shape.n, c.shape.k))
            != Some((&top.primitive, top.shape.n, top.shape.k))
        {
            return Err(format!(
                "{name} {n}: {top:?} traced alone does not start with itself: {alone:?}"
            ));
        }
        for want in &alone[1..] {
            let got = calls.get(i);
            // products carry no strides of their own: compare the primitive and its orders
            let key = |c: &Call| (c.primitive.clone(), c.shape.m, c.shape.n, c.shape.k);
            if got.map(key) != Some(key(want)) {
                return Err(format!(
                    "{name} {n}: nested call of {top:?}: want {want:?}, got {got:?}"
                ));
            }
            println!("{name}\t{n}\tnested\t{}", calls[i].columns());
            i += 1;
        }
    }
    Ok(())
}

fn main() -> ExitCode {
    let sizes = std::env::args()
        .nth(1)
        .unwrap_or_else(|| "16,24,32,48,64,96,128,192,256".into());
    for n in sizes.split(',') {
        let Ok(n) = n.trim().parse() else {
            eprintln!("probe_v_calls: bad order {n:?}");
            return ExitCode::from(2);
        };
        for d in ["llt", "lu"] {
            if let Err(e) = driver(d, n) {
                eprintln!("probe_v_calls: {e}");
                return ExitCode::from(1);
            }
        }
    }
    ExitCode::SUCCESS
}
