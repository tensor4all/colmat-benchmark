// p376.2 colmat-rs#519 stage/digest probe.
//
// Measures one thin SVD (f64, F order, U and V) per sample with the same
// allocation pattern as fbench's explicit colmat `svd_thin` adapter, and reads
// the three merge-loop stage timers that `instrument.py` adds to the
// instrumented colmat checkout.  It also hashes the input and the SVD outputs
// (U, S, V) so the before and after binaries can be compared.

use std::env;
use std::time::Instant;

use colmat::diag::Diag;
use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::svd::{svd, svd_scratch, ComputeSvdVectors};
use colmat::{Mat, MatRef, Par};

fn seed(m: usize, n: usize, salt: usize) -> u64 {
    (m as u64)
        .wrapping_mul(0x9E37_79B9)
        .wrapping_add((n as u64).wrapping_mul(0x85EB_CA6B))
        .wrapping_add((salt as u64).wrapping_mul(0xC2B2_AE35))
        .wrapping_add(0x5EED)
}

fn fill_seeded(len: usize, seed: u64) -> Vec<f64> {
    let mut state = seed.wrapping_mul(0x9E37_79B9_7F4A_7C15) | 1;
    let mut next = move || {
        state ^= state << 13;
        state ^= state >> 7;
        state ^= state << 17;
        state
    };
    let mut unit = || (next() >> 11) as f64 / ((1u64 << 53) as f64);
    (0..len).map(|_| 2.0 * unit() - 1.0).collect()
}

fn hash_bytes(h: &mut u64, bytes: &[u8]) {
    for &b in bytes {
        *h ^= b as u64;
        *h = h.wrapping_mul(1099511628211);
    }
}

fn hash_u64(h: &mut u64, x: u64) {
    hash_bytes(h, &x.to_le_bytes());
}

fn hash_f64(h: &mut u64, x: f64) {
    hash_bytes(h, &x.to_le_bytes());
}

fn digest_slice(v: &[f64]) -> u64 {
    let mut h = 0xcbf29ce484222325u64;
    hash_bytes(&mut h, b"p376-svd-input");
    hash_u64(&mut h, v.len() as u64);
    for &x in v {
        hash_f64(&mut h, x);
    }
    h
}

fn digest_outputs(outputs: &[(Diag<f64>, Mat<f64>, Mat<f64>)], n: usize) -> u64 {
    let mut h = 0xcbf29ce484222325u64;
    hash_bytes(&mut h, b"p376-svd-output");
    hash_u64(&mut h, n as u64);
    for (sv, u, v) in outputs {
        let s = sv.as_ref();
        let r = s.dim();
        hash_u64(&mut h, r as u64);
        for i in 0..r {
            hash_f64(&mut h, *s[i]);
        }
        for j in 0..r {
            for i in 0..n {
                hash_f64(&mut h, *u[(i, j)]);
            }
        }
        for j in 0..r {
            for i in 0..n {
                hash_f64(&mut h, *v[(i, j)]);
            }
        }
    }
    h
}

struct State {
    n: usize,
    a0: Vec<f64>,
    outputs: Vec<(Diag<f64>, Mat<f64>, Mat<f64>)>,
    stash: Vec<(Diag<f64>, Mat<f64>, Mat<f64>)>,
}

fn one_call(st: &mut State, par: &mut Par<'_>) -> Result<(), String> {
    let n = st.n;
    let ptr = st.a0.as_ptr();
    let a = unsafe { MatRef::<f64>::from_raw_parts(ptr, n, n, 1, n as isize) };
    // Same lifetime shape as fbench's explicit svd_thin op: the previous
    // call's outputs are dropped inside the clocked region.
    st.stash.append(&mut st.outputs);
    st.stash.clear();
    let r = n;
    let mut sv = Diag::<f64>::zeros(r);
    let mut u = Mat::<f64>::zeros(n, r);
    let mut v = Mat::<f64>::zeros(n, r);
    let req = svd_scratch::<f64>(
        n,
        n,
        ComputeSvdVectors::Thin,
        ComputeSvdVectors::Thin,
        par.shape(),
        Default::default(),
    );
    svd(
        a,
        sv.as_mut(),
        Some(u.as_mut()),
        Some(v.as_mut()),
        par.reborrow(),
        MemStack::new(&mut MemBuffer::new(req)),
        Default::default(),
    )
    .map_err(|e| format!("thin_svd failed: {e:?}"))?;
    st.outputs.push((sv, u, v));
    Ok(())
}

fn run_loop(
    st: &mut State,
    mut par: Par<'_>,
    n: usize,
    threads: usize,
    reps: usize,
    warmup: usize,
) -> Result<(), String> {
    for _ in 0..warmup {
        one_call(st, &mut par)?;
    }
    for idx in 0..reps {
        colmat::linalg::svd::__stage_timing::reset();
        let t0 = Instant::now();
        one_call(st, &mut par)?;
        let dt = t0.elapsed();
        let (roots_ns, weights_ns, vectors_ns) =
            colmat::linalg::svd::__stage_timing::read();
        println!(
            "SAMPLE\t{}\t{}\t{}\t{:.6}\t{:.6}\t{:.6}\t{:.6}",
            n,
            threads,
            idx,
            dt.as_secs_f64() * 1e3,
            roots_ns as f64 / 1e6,
            weights_ns as f64 / 1e6,
            vectors_ns as f64 / 1e6
        );
    }
    Ok(())
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() != 5 {
        eprintln!("usage: svd-stage-probe <n> <threads> <reps> <warmup>");
        std::process::exit(2);
    }
    let n: usize = args[1].parse().expect("n");
    let threads: usize = args[2].parse().expect("threads");
    let reps: usize = args[3].parse().expect("reps");
    let warmup: usize = args[4].parse().expect("warmup");
    let a0 = fill_seeded(n * n, seed(n, n, 31));
    let input_digest = digest_slice(&a0);
    let mut st = State {
        n,
        a0,
        outputs: Vec::new(),
        stash: Vec::new(),
    };
    let res = if threads > 1 {
        colmat::team::with_team(threads, |par| {
            run_loop(&mut st, par, n, threads, reps, warmup)
        })
    } else {
        run_loop(&mut st, Par::Seq, n, threads, reps, warmup)
    };
    if let Err(e) = res {
        eprintln!("ERROR: {e}");
        std::process::exit(1);
    }
    let output_digest = digest_outputs(&st.outputs, n);
    println!(
        "DIGEST\t{}\t{}\t{:016x}\t{:016x}",
        n, threads, input_digest, output_digest
    );
}
