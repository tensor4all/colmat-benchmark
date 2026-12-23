//! Class V (#272): the kernel time of each distinct top-level call of `calls.tsv` (the run of a
//! built plan at the driver's shape and strides), and the time of the driver's own plan
//! (`LltPlan::new` / `LuPlan::new`). One JSON line per distinct call on stdout.
//!
//! A call that overwrites its operand is timed as `restore + run` less `restore` alone.

use colmat_core::{NativeBackend, Par};
use colmat_lapack::cholesky::LltPlan;
use colmat_lapack::lu::LuPlan;
use next_probes::v::{Call, Op};
use std::collections::BTreeSet;
use std::hint::black_box;
use std::process::ExitCode;
use std::time::{Duration, Instant};

const REPS: usize = 11;
const TARGET: Duration = Duration::from_millis(2);

/// The median time per call, in nanoseconds.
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
    let mut per: Vec<f64> = (0..REPS)
        .map(|_| {
            let start = Instant::now();
            for _ in 0..iters {
                f();
            }
            start.elapsed().as_nanos() as f64 / iters as f64
        })
        .collect();
    per.sort_by(f64::total_cmp);
    per[REPS / 2]
}

fn main() -> ExitCode {
    let Some(path) = std::env::args().nth(1) else {
        eprintln!("usage: probe_v_time <calls.tsv>");
        return ExitCode::from(2);
    };
    let text = match std::fs::read_to_string(&path) {
        Ok(t) => t,
        Err(e) => {
            eprintln!("probe_v_time: {path}: {e}");
            return ExitCode::from(2);
        }
    };
    // `driver order role call...`; the key is the driver (it fixes the layouts) and the call
    let mut keys = BTreeSet::new();
    for line in text.lines() {
        let cols: Vec<&str> = line.split('\t').collect();
        if cols.len() == 13 && cols[2] != "nested" {
            keys.insert((cols[0].to_owned(), cols[3..].join("\t")));
        }
    }
    for (driver, columns) in &keys {
        let call = match Call::parse(&columns.split('\t').collect::<Vec<_>>()) {
            Ok(c) => c,
            Err(e) => {
                eprintln!("probe_v_time: {e}");
                return ExitCode::from(1);
            }
        };
        let ns = if call.primitive == "driver_plan" {
            let (n, cs) = (call.shape.n, call.shape.cs);
            let b = NativeBackend;
            if driver == "llt" {
                time(|| {
                    black_box(LltPlan::new::<f64, _>(
                        &b,
                        black_box(n),
                        cs,
                        Par::Seq.shape(),
                    ));
                })
            } else {
                time(|| {
                    black_box(LuPlan::new::<f64, _>(
                        &b,
                        black_box(n),
                        n,
                        cs,
                        Par::Seq.shape(),
                    ));
                })
            }
        } else {
            let mut op = match Op::new(&call) {
                Ok(op) => op,
                Err(e) => {
                    eprintln!("probe_v_time: {e}");
                    return ExitCode::from(1);
                }
            };
            let both = time(|| {
                op.restore();
                op.run();
                black_box(&mut op);
            });
            let restore = time(|| {
                op.restore();
                black_box(&mut op);
            });
            both - restore
        };
        println!(
            "{{\"driver\":\"{driver}\",\"call\":\"{}\",\"ns\":{ns:.2}}}",
            columns.replace('\t', " ")
        );
    }
    ExitCode::SUCCESS
}
