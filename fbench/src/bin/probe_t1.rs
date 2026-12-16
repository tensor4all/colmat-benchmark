//! Probe class T1: team sync overhead (`T1-team-sync`, #269/#281).
//!
//! Measures `threadteam` synchronization costs across widths:
//! - `create`: dedicated `Pool::build` + `into_team` creation cost;
//! - `empty_dispatch`: empty section dispatch + wakeup on a held `Team`;
//! - `barrier`: barrier synchronization across all participants inside a held `TeamExec`.
//!
//! Correctness gate verifies `member_participation_count == width_effective`.

#[path = "../probe_common.rs"]
mod probe_common;

use probe_common::{detect_isa, js, measure_samples, prime, write_affinity_file};
use std::fs::OpenOptions;
use std::io::{self, Write};
use std::path::PathBuf;
use std::process::ExitCode;
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::time::{Duration, Instant};

#[derive(Clone, Debug)]
struct CandSpec {
    name: String,
    sync_op: String,
}

fn parse_candidates(spec: &str) -> Result<Vec<CandSpec>, String> {
    let mut out = Vec::new();
    for part in spec.split(',').filter(|p| !p.trim().is_empty()) {
        let items: Vec<&str> = part.split(':').collect();
        if items.len() != 2 {
            return Err(format!("invalid candidate {part:?}; expected name:sync_op"));
        }
        out.push(CandSpec {
            name: items[0].trim().to_owned(),
            sync_op: items[1].trim().to_owned(),
        });
    }
    if out.is_empty() {
        return Err("candidates list cannot be empty".to_owned());
    }
    Ok(out)
}

#[cfg(feature = "fork-team")]
fn measure_create(
    width: usize,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
) -> Result<(bool, Vec<u64>), String> {
    let all_ok = AtomicBool::new(true);
    let samples = measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
        let t0 = Instant::now();
        let pool = threadteam::Pool::builder()
            .threads(width)
            .thread_name(|i| format!("probe-t1-{i}"))
            .acquire_timeout(Duration::from_secs(30))
            .build()
            .expect("pool build");
        let team = pool.into_team(width).expect("into_team");
        let d = t0.elapsed();
        let hits = AtomicUsize::new(0);
        let mut exec = team.exec(width);
        exec.team(|t| {
            t.run(|_, _| {
                hits.fetch_add(1, Ordering::Relaxed);
            });
        })
        .expect("exec.team");
        if hits.load(Ordering::Relaxed) != width {
            all_ok.store(false, Ordering::Relaxed);
        }
        drop(exec);
        drop(team);
        d
    });
    Ok((all_ok.load(Ordering::Relaxed), samples))
}

#[cfg(feature = "fork-team")]
fn measure_empty_dispatch(
    width: usize,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
) -> Result<(bool, Vec<u64>), String> {
    let pool = threadteam::Pool::builder()
        .threads(width)
        .acquire_timeout(Duration::from_secs(30))
        .build()
        .map_err(|e| format!("pool build failed: {e}"))?;
    let team = pool
        .into_team(width)
        .map_err(|_| "into_team failed".to_owned())?;
    let mut exec = team.exec(width);
    let res = exec
        .team(|mut t| {
            let all_ok = AtomicBool::new(true);
            let samples =
                measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
                    let hits = AtomicUsize::new(0);
                    let t0 = Instant::now();
                    t.reborrow().run(|_, _| {
                        hits.fetch_add(1, Ordering::Relaxed);
                    });
                    let d = t0.elapsed();
                    if hits.load(Ordering::Relaxed) != width {
                        all_ok.store(false, Ordering::Relaxed);
                    }
                    d
                });
            (all_ok.load(Ordering::Relaxed), samples)
        })
        .map_err(|_| "exec.team failed".to_owned())?;
    Ok(res)
}

#[cfg(feature = "fork-team")]
fn measure_barrier(
    width: usize,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
) -> Result<(bool, Vec<u64>), String> {
    let pool = threadteam::Pool::builder()
        .threads(width)
        .acquire_timeout(Duration::from_secs(30))
        .build()
        .map_err(|e| format!("pool build failed: {e}"))?;
    let team = pool
        .into_team(width)
        .map_err(|_| "into_team failed".to_owned())?;
    let mut exec = team.exec(width);
    let res = exec
        .team(|t| {
            let min_n = min_samples.max(1);
            let max_n = max_samples.max(min_n);
            let budget = Duration::from_millis(min_sample_ms);
            let stop = AtomicBool::new(false);
            let participants = AtomicUsize::new(0);
            let failed = AtomicBool::new(false);
            let samples_lock = std::sync::Mutex::new(Vec::with_capacity(min_n));

            t.run_with(|p| {
                participants.fetch_add(1, Ordering::Relaxed);
                if p.index() == 0 {
                    prime(prime_ms);
                }
                if p.barrier().is_err() {
                    failed.store(true, Ordering::Relaxed);
                    return;
                }
                let mut local_samples = Vec::new();
                let mut elapsed = Duration::ZERO;
                loop {
                    if p.barrier().is_err() {
                        failed.store(true, Ordering::Relaxed);
                        break;
                    }
                    let t0 = if p.index() == 0 {
                        Some(Instant::now())
                    } else {
                        None
                    };
                    if p.barrier().is_err() {
                        failed.store(true, Ordering::Relaxed);
                        break;
                    }
                    if let Some(t0) = t0 {
                        let d = t0.elapsed();
                        elapsed += d;
                        local_samples.push((d.as_nanos() as u64).max(1));
                        if (local_samples.len() >= min_n && elapsed >= budget)
                            || local_samples.len() >= max_n
                        {
                            stop.store(true, Ordering::Release);
                        }
                    }
                    if p.barrier().is_err() {
                        failed.store(true, Ordering::Relaxed);
                        break;
                    }
                    if stop.load(Ordering::Acquire) {
                        break;
                    }
                }
                if p.index() == 0 {
                    *samples_lock.lock().unwrap() = local_samples;
                }
            });

            let ok = !failed.load(Ordering::Relaxed) && participants.load(Ordering::Relaxed) == width;
            let samples = samples_lock.into_inner().unwrap();
            (ok, samples)
        })
        .map_err(|_| "exec.team failed".to_owned())?;
    Ok(res)
}

#[cfg(not(feature = "fork-team"))]
fn measure_create(
    _width: usize,
    _prime_ms: u64,
    _min_samples: usize,
    _min_sample_ms: u64,
    _max_samples: usize,
) -> Result<(bool, Vec<u64>), String> {
    Err("probe_t1 requires feature 'fork-team'".to_owned())
}

#[cfg(not(feature = "fork-team"))]
fn measure_empty_dispatch(
    _width: usize,
    _prime_ms: u64,
    _min_samples: usize,
    _min_sample_ms: u64,
    _max_samples: usize,
) -> Result<(bool, Vec<u64>), String> {
    Err("probe_t1 requires feature 'fork-team'".to_owned())
}

#[cfg(not(feature = "fork-team"))]
fn measure_barrier(
    _width: usize,
    _prime_ms: u64,
    _min_samples: usize,
    _min_sample_ms: u64,
    _max_samples: usize,
) -> Result<(bool, Vec<u64>), String> {
    Err("probe_t1 requires feature 'fork-team'".to_owned())
}

fn main() -> ExitCode {
    let mut args = std::env::args().skip(1);
    let mut width: usize = 1;
    let mut candidates_arg: Option<String> = None;
    let mut rep: usize = 0;
    let mut prime_ms: u64 = 250;
    let mut min_samples: usize = 21;
    let mut min_sample_ms: u64 = 50;
    let mut max_samples: usize = 501;
    let mut out_path: Option<PathBuf> = None;
    let mut affinity_out: Option<PathBuf> = None;

    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--width-requested" => width = args.next().and_then(|s| s.parse().ok()).unwrap_or(1),
            "--candidates" => candidates_arg = args.next(),
            "--rep" => rep = args.next().and_then(|s| s.parse().ok()).unwrap_or(0),
            "--prime-ms" => prime_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(250),
            "--samples" => min_samples = args.next().and_then(|s| s.parse().ok()).unwrap_or(21),
            "--min-sample-ms" => {
                min_sample_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(50)
            }
            "--max-samples" => {
                max_samples = args.next().and_then(|s| s.parse().ok()).unwrap_or(501)
            }
            "--out" => out_path = args.next().map(PathBuf::from),
            "--affinity-out" => affinity_out = args.next().map(PathBuf::from),
            "--help" | "-h" => {
                eprintln!(
                    "usage: probe_t1 --width-requested W --candidates <name:sync_op,...> [--rep R] [--prime-ms MS] [--samples N] [--min-sample-ms MS] [--max-samples N] [--out JSONL] [--affinity-out FILE]"
                );
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("probe_t1: unknown option {other}");
                return ExitCode::from(2);
            }
        }
    }

    if let Some(ref aff) = affinity_out {
        if let Err(e) = write_affinity_file(aff) {
            eprintln!("probe_t1: {e}");
            return ExitCode::from(1);
        }
    }

    let cands = match candidates_arg
        .as_deref()
        .ok_or_else(|| "missing --candidates".to_owned())
        .and_then(parse_candidates)
    {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_t1: {e}");
            return ExitCode::from(2);
        }
    };

    let isa = detect_isa();
    let mut writer: Box<dyn Write> = match out_path {
        Some(p) => match OpenOptions::new().create(true).write(true).truncate(true).open(&p) {
            Ok(f) => Box::new(io::BufWriter::new(f)),
            Err(e) => {
                eprintln!("probe_t1: cannot open {}: {e}", p.display());
                return ExitCode::from(1);
            }
        },
        None => Box::new(io::BufWriter::new(io::stdout().lock())),
    };

    for cand in &cands {
        let res = match cand.sync_op.as_str() {
            "create" => measure_create(width, prime_ms, min_samples, min_sample_ms, max_samples),
            "empty_dispatch" => {
                measure_empty_dispatch(width, prime_ms, min_samples, min_sample_ms, max_samples)
            }
            "barrier" => measure_barrier(width, prime_ms, min_samples, min_sample_ms, max_samples),
            other => Err(format!("unsupported sync_op {other:?}")),
        };
        let (ok, samples) = match res {
            Ok(r) => r,
            Err(e) => {
                eprintln!("probe_t1: {e}");
                return ExitCode::from(1);
            }
        };
        if !ok {
            eprintln!(
                "probe_t1: member_participation_count failed for width={width} op={}",
                cand.sync_op
            );
            return ExitCode::from(1);
        }
        let samples_json: Vec<String> = samples.iter().map(|v| v.to_string()).collect();
        let line = format!(
            concat!(
                "{{\"primitive\":\"team_sync\",\"candidate\":{},\"knob_value\":{},",
                "\"width_requested\":{},\"width_effective\":{},\"isa\":{},\"rep\":{},",
                "\"passed\":true,\"samples_ns\":[{}]}}"
            ),
            js(&cand.name),
            js(&cand.sync_op),
            width,
            width,
            js(&isa),
            rep,
            samples_json.join(","),
        );
        if let Err(e) = writeln!(writer, "{line}") {
            eprintln!("probe_t1: write failed: {e}");
            return ExitCode::from(1);
        }
    }
    let _ = writer.flush();
    ExitCode::SUCCESS
}

#[cfg(all(test, feature = "fork-team"))]
mod tests {
    use super::*;

    #[test]
    fn t1_create_dispatch_barrier_verify_participation() {
        for width in [1usize, 2] {
            let (ok_c, sc) = measure_create(width, 0, 2, 0, 3).expect("create");
            assert!(ok_c);
            assert_eq!(sc.len(), 2);

            let (ok_d, sd) = measure_empty_dispatch(width, 0, 3, 0, 5).expect("dispatch");
            assert!(ok_d);
            assert_eq!(sd.len(), 3);

            let (ok_b, sb) = measure_barrier(width, 0, 3, 0, 5).expect("barrier");
            assert!(ok_b);
            assert_eq!(sb.len(), 3);
        }
    }
}
