//! Class V (#272): the kernel time of each distinct top-level call of `calls.tsv` (the run of a
//! built plan at the driver's shape and strides), and the time of the driver's own plan
//! (`LltPlan::new` / `LuPlan::new`). One JSON line per distinct call on stdout.
//!
//! A call that overwrites its operand is timed as `restore + run` less `restore` alone. The loops
//! of one call run at different stack depths and the median is taken over them
//! (`next_probes::v::deeper`).
//!
//! `ns` is the call on operands in buffers of their own and, for `swap_rows`, on hashed pivots: the
//! input of the first rule of `driver-bench/predict.py`. `in_place` is that of the second rule: the
//! call with its operands where the driver has them, in one matrix, every operand it writes put
//! back, and `swap_rows` on the driver's pivots (the mean over the calls of this shape, whose
//! pivots differ; of the others the first call only). All other operands are hashed in both.

use colmat_core::{NativeBackend, Par};
use colmat_lapack::cholesky::LltPlan;
use colmat_lapack::lu::LuPlan;
use next_probes::record::{Driver, How, Rec};
use next_probes::v::{Call, Op, REPS, TARGET, prime};
use std::collections::{BTreeMap, HashMap};
use std::hint::black_box;
use std::process::ExitCode;

/// The median time per call, in nanoseconds, over loops at `REPS` stack depths.
fn time(f: impl FnMut()) -> f64 {
    next_probes::v::time(REPS, TARGET, f)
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
    // and the order, which the column stride of a call gives too
    let mut keys = BTreeMap::new();
    for line in text.lines() {
        let cols: Vec<&str> = line.split('\t').collect();
        if cols.len() == 13 && cols[2] != "nested" {
            let Ok(n) = cols[1].parse::<usize>() else {
                eprintln!("probe_v_time: bad order {:?}", cols[1]);
                return ExitCode::from(1);
            };
            let key = (cols[0].to_owned(), cols[3..].join("\t"));
            if keys.insert(key, n).is_some_and(|other| other != n) {
                eprintln!("probe_v_time: one call at two orders: {line:?}");
                return ExitCode::from(1);
            }
        }
    }
    prime();
    let mut drivers: HashMap<(&str, usize), (Driver, Vec<Rec>)> = HashMap::new();
    for ((driver, columns), &n) in &keys {
        let call = match Call::parse(&columns.split('\t').collect::<Vec<_>>()) {
            Ok(c) => c,
            Err(e) => {
                eprintln!("probe_v_time: {e}");
                return ExitCode::from(1);
            }
        };
        let mut in_place = String::new();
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
            let (d, log) = drivers
                .entry((driver, n))
                .or_insert_with(|| Driver::record(driver, n, 0));
            let mut same: Vec<&Rec> = log.iter().filter(|r| r.call() == call).collect();
            if same.is_empty() {
                eprintln!("probe_v_time: {driver} {n} does not make the call {columns:?}");
                return ExitCode::from(1);
            }
            if call.primitive != "swap_rows" {
                same.truncate(1);
            }
            let mut sum = 0.0;
            for rec in &same {
                let rec = d.hashed(rec, true);
                sum += d.alone(&rec, How::Direct);
            }
            in_place = format!(",\"in_place\":{:.2}", sum / same.len() as f64);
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
            "{{\"driver\":\"{driver}\",\"call\":\"{}\",\"ns\":{ns:.2}{in_place}}}",
            columns.replace('\t', " ")
        );
    }
    ExitCode::SUCCESS
}
