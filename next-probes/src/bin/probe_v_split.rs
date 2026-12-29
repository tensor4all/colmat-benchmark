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
//! - `probe`: the same sum as `probe_v_time` times it for the first rule (`next_probes::v::Op`).
//!
//! The replay costs something of its own per call (it finds the call's kind and rebuilds its
//! views). That is `overhead`: the median of `real - direct` over the calls, times their number;
//! a sum of the differences would add up the noise of the large calls. The terms are then
//!
//! - own time of the driver (plans, pivots, recursion): `whole - replay + overhead`;
//! - sequence, what the calls cost more in the driver's order than alone: `replay - clock - real`;
//! - operands, the error of hashed values and pivots: `real - hashed`;
//! - place, that of operands in separate buffers: `apart - hashed`.
//!
//! Their sum without the last is `whole - clock - hashed + overhead`. `whole` and `replay` both contain
//! one reading of the clock (`clock`). `probe - apart` is the error of the probe's own copy of the
//! code and of its smaller buffers. `forwarded` is a control: the driver on the forwarding backend
//! with recording off.
//!
//! Every operand a call writes is put back before each repetition, and the time of that is
//! subtracted (`next_probes::v::restore_time`). The copy also passes through the caches, which the subtraction does not see:
//! `real - kept` shows how much a call's time depends on this. `probe` is the exception: it is the
//! timing of the first rule, which leaves the destinations of `gemm`, `gemmt` and `swap_rows` as
//! the last repetition left them.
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
//! Usage: `probe_v_split [--driver llt|lu|both] [--orders 16,32] [--pad 0,8] [--check|--own]`.
//! `--pad` adds that many elements to the column stride, to tell a cost of the calls from one of
//! a stride that is a power of two. With `--check` nothing is timed: the replay is compared with
//! the driver bit by bit and the recorded calls are printed as in `calls.tsv`. With `--own` only
//! `whole`, `replay` and `overhead` are timed, one line per cell: the input of the prediction's term
//! for the driver's own time (`driver-bench/predict.py`).

use colmat_core::ParShape;
use colmat_lapack::cholesky::LltPlan;
use colmat_lapack::lu::LuPlan;
use next_probes::record::{Driver, How, NATIVE, Rec};
use next_probes::v::{Call, Op, REPS, TARGET, deeper, depth, prime};
use std::collections::HashMap;
use std::hint::black_box;
use std::process::ExitCode;
use std::time::Instant;

/// Samples of one kind in a row, and those dropped at the start of a block.
const BLOCK: usize = 25;
const WARM: usize = 5;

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

/// The driver, the driver on the forwarding backend, the replay (the mean of each block), and the
/// clock (each sample). One call per sample, in blocks of one kind as `driver-bench` runs them, the
/// kinds rotating; the first samples of a block, which follow another kind, are dropped.
fn sample(d: &mut Driver, samples: usize) -> [Vec<f64>; 4] {
    prime();
    let fwd = d.forward();
    let mut t: [Vec<f64>; 4] = Default::default();
    let blocks = samples.div_ceil(BLOCK);
    for block in 0..blocks {
        for k in 0..3 {
            let which = (block + k) % 3;
            let mut sum = 0.0;
            deeper(depth(block), &mut || {
                for s in 0..BLOCK + WARM {
                    d.reset();
                    let start = Instant::now();
                    match which {
                        0 => {
                            d.factor(&NATIVE);
                        }
                        1 => {
                            d.factor(&fwd);
                        }
                        _ => d.replay(),
                    }
                    let ns = start.elapsed().as_nanos() as f64;
                    if s >= WARM {
                        sum += ns;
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
    t
}

fn quantile(v: &[f64], q: f64) -> f64 {
    let mut v = v.to_vec();
    v.sort_by(f64::total_cmp);
    v[((v.len() - 1) as f64 * q).round() as usize]
}

/// What the replay costs by itself: the median of `real - direct` over the calls, times their
/// number.
fn overhead(d: &mut Driver, log: &[Rec]) -> f64 {
    let over: Vec<f64> = log
        .iter()
        .map(|rec| d.alone(rec, How::Replay) - d.alone(rec, How::Direct))
        .collect();
    quantile(&over, 0.5) * over.len() as f64
}

fn split(driver: &str, n: usize, pad: usize, samples: usize, own: bool) {
    let (mut d, log) = Driver::record(driver, n, pad);
    let cs = d.cs;
    if samples == 0 {
        // the recorded shapes, to set against `calls.tsv`
        for rec in &log {
            println!("{driver}\t{n}\ttop\t{}", rec.call().columns());
        }
        return;
    }

    let t = sample(&mut d, samples);
    let blocks = t[0].len();
    let median = |v: &[f64]| quantile(v, 0.5);
    if own {
        println!(
            "{{\"driver\":\"{driver}\",\"n\":{n},\"cs\":{cs},\"calls\":{},\"blocks\":{blocks},\"whole\":{:.1},\"replay\":{:.1},\"overhead\":{:.1}}}",
            log.len(),
            median(&t[0]),
            median(&t[2]),
            overhead(&mut d, &log)
        );
        return;
    }
    let plan = if driver == "llt" {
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
    let primitives: &[&str] = if driver == "llt" {
        &["potrf_leaf", "trsm", "gemmt"]
    } else {
        &["lu_leaf", "swap_rows", "trsm", "gemm"]
    };
    let mut by: Vec<(&str, usize, [f64; 6])> =
        primitives.iter().map(|&p| (p, 0, [0.0; 6])).collect();
    let mut over = Vec::new();
    let cell = format!("\"driver\":\"{driver}\",\"n\":{n},\"cs\":{cs}");
    for rec in &log {
        let call = rec.call();
        let real = d.alone(rec, How::Replay);
        let direct = d.alone(rec, How::Direct);
        over.push(real - direct);
        // the others cannot run on their own result
        let kept = match call.primitive.as_str() {
            "gemm" | "gemmt" | "swap_rows" => d.alone(rec, How::Kept),
            _ => real,
        };
        // not shared between calls of one shape: they are at other places of the matrix
        let on_hash = d.hashed(rec, false);
        let hash = d.alone(&on_hash, How::Replay);
        let apart = d.alone(&on_hash, How::Apart);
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
    let overhead = quantile(&over, 0.5) * over.len() as f64;
    print!("{{{cell},\"blocks\":{blocks}");
    for (name, v) in [("whole", &t[0]), ("forwarded", &t[1]), ("replay", &t[2])] {
        print!(
            ",\"{name}\":{:.1},\"{name}_lo\":{:.1},\"{name}_hi\":{:.1}",
            quantile(v, 0.5),
            quantile(v, 0.1),
            quantile(v, 0.9)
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
    let (mut check, mut own) = (false, false);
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
            "--own" => {
                own = true;
                true
            }
            _ => false,
        };
        if !ok {
            eprintln!(
                "usage: probe_v_split [--driver llt|lu|both] [--orders 16,32] [--pad 0,8] [--check|--own]"
            );
            return ExitCode::from(2);
        }
    }
    orders.sort_unstable();
    orders.dedup();
    for driver in drivers {
        for &n in &orders {
            for &pad in &pads {
                // 40 to 120 blocks, each at its own stack depth
                let samples = (24_000_000 / (n * n * n + 1)).clamp(1000, 3000);
                split(driver, n, pad, if check { 0 } else { samples }, own);
            }
        }
    }
    ExitCode::SUCCESS
}
