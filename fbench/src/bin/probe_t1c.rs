//! Probe class T1c: team sync under synthetic contention (`T1c-team-contention`, #269/#281).
//!
//! Spawns synthetic busy-spinner threads sharing the process's CPU affinity mask (`shared_1x`:
//! `width` spinners; `oversub_2x`: `2 * width` spinners) and times empty fork/dispatch on a held
//! `threadteam::Team` of width `width`. Verifies `member_participation_count == width_effective`.

#[path = "../probe_common.rs"]
mod probe_common;

use probe_common::{detect_isa, js, measure_samples, write_affinity_file};
use std::fs::OpenOptions;
use std::hint::{black_box, spin_loop};
use std::io::{self, Write};
use std::path::PathBuf;
use std::process::ExitCode;
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::sync::Arc;
use std::time::{Duration, Instant};

#[derive(Clone, Debug)]
struct CandSpec {
    name: String,
    mode: String, // "shared_1x" or "oversub_2x"
}

fn parse_candidates(spec: &str) -> Result<Vec<CandSpec>, String> {
    let mut out = Vec::new();
    for part in spec.split(',').filter(|p| !p.trim().is_empty()) {
        let items: Vec<&str> = part.split(':').collect();
        if items.len() != 2 {
            return Err(format!("invalid candidate {part:?}; expected name:mode"));
        }
        out.push(CandSpec {
            name: items[0].trim().to_owned(),
            mode: items[1].trim().to_owned(),
        });
    }
    if out.is_empty() {
        return Err("candidates list cannot be empty".to_owned());
    }
    Ok(out)
}

#[cfg(feature = "fork-team")]
fn measure_under_contention(
    width: usize,
    mode: &str,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
) -> Result<(bool, usize, Vec<u64>), String> {
    let n_spinners = match mode {
        "shared_1x" => width,
        "oversub_2x" => width.saturating_mul(2),
        other => return Err(format!("unsupported contention_mode {other:?}")),
    };

    let stop = Arc::new(AtomicBool::new(false));
    let ready = Arc::new(AtomicUsize::new(0));
    let mut handles = Vec::with_capacity(n_spinners);

    for idx in 0..n_spinners {
        let stop_c = Arc::clone(&stop);
        let ready_c = Arc::clone(&ready);
        let handle = std::thread::Builder::new()
            .name(format!("probe-t1c-spin-{idx}"))
            .spawn(move || {
                ready_c.fetch_add(1, Ordering::Release);
                let mut acc = idx as u64 | 1;
                while !stop_c.load(Ordering::Acquire) {
                    for _ in 0..256 {
                        acc = black_box(acc.wrapping_mul(6364136223846793005).wrapping_add(1));
                        spin_loop();
                    }
                }
                black_box(acc);
            })
            .map_err(|e| format!("failed to spawn spinner thread: {e}"))?;
        handles.push(handle);
    }

    while ready.load(Ordering::Acquire) < n_spinners {
        std::thread::yield_now();
    }

    let measure_res = (|| -> Result<(bool, Vec<u64>), String> {
        let pool = threadteam::Pool::builder()
            .threads(width)
            .acquire_timeout(Duration::from_secs(30))
            .build()
            .map_err(|e| format!("pool build failed: {e}"))?;
        let team = pool
            .into_team(width)
            .map_err(|_| "into_team failed".to_owned())?;
        let mut exec = team.exec(width);
        exec.team(|mut t| {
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
        .map_err(|_| "exec.team failed".to_owned())
    })();

    stop.store(true, Ordering::Release);
    for h in handles {
        let _ = h.join();
    }

    let (ok, samples) = measure_res?;
    Ok((ok, n_spinners, samples))
}

#[cfg(not(feature = "fork-team"))]
fn measure_under_contention(
    _width: usize,
    _mode: &str,
    _prime_ms: u64,
    _min_samples: usize,
    _min_sample_ms: u64,
    _max_samples: usize,
) -> Result<(bool, usize, Vec<u64>), String> {
    Err("probe_t1c requires feature 'fork-team'".to_owned())
}

fn main() -> ExitCode {
    let mut args = std::env::args().skip(1);
    let mut width: usize = 2;
    let mut candidates_arg: Option<String> = None;
    let mut rep: usize = 0;
    let mut prime_ms: u64 = 100;
    let mut min_samples: usize = 11;
    let mut min_sample_ms: u64 = 50;
    let mut max_samples: usize = 201;
    let mut out_path: Option<PathBuf> = None;
    let mut affinity_out: Option<PathBuf> = None;

    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--width-requested" => width = args.next().and_then(|s| s.parse().ok()).unwrap_or(2),
            "--candidates" => candidates_arg = args.next(),
            "--rep" => rep = args.next().and_then(|s| s.parse().ok()).unwrap_or(0),
            "--prime-ms" => prime_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(100),
            "--samples" => min_samples = args.next().and_then(|s| s.parse().ok()).unwrap_or(11),
            "--min-sample-ms" => {
                min_sample_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(50)
            }
            "--max-samples" => {
                max_samples = args.next().and_then(|s| s.parse().ok()).unwrap_or(201)
            }
            "--out" => out_path = args.next().map(PathBuf::from),
            "--affinity-out" => affinity_out = args.next().map(PathBuf::from),
            "--help" | "-h" => {
                eprintln!(
                    "usage: probe_t1c --width-requested W --candidates <name:mode,...> [--rep R] [--prime-ms MS] [--samples N] [--min-sample-ms MS] [--max-samples N] [--out JSONL] [--affinity-out FILE]"
                );
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("probe_t1c: unknown option {other}");
                return ExitCode::from(2);
            }
        }
    }

    if let Some(ref aff) = affinity_out {
        if let Err(e) = write_affinity_file(aff) {
            eprintln!("probe_t1c: {e}");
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
            eprintln!("probe_t1c: {e}");
            return ExitCode::from(2);
        }
    };

    let isa = detect_isa();
    let mut writer: Box<dyn Write> = match out_path {
        Some(p) => match OpenOptions::new().create(true).write(true).truncate(true).open(&p) {
            Ok(f) => Box::new(io::BufWriter::new(f)),
            Err(e) => {
                eprintln!("probe_t1c: cannot open {}: {e}", p.display());
                return ExitCode::from(1);
            }
        },
        None => Box::new(io::BufWriter::new(io::stdout().lock())),
    };

    for cand in &cands {
        let (ok, spinners, samples) = match measure_under_contention(
            width,
            &cand.mode,
            prime_ms,
            min_samples,
            min_sample_ms,
            max_samples,
        ) {
            Ok(r) => r,
            Err(e) => {
                eprintln!("probe_t1c: {e}");
                return ExitCode::from(1);
            }
        };
        if !ok {
            eprintln!(
                "probe_t1c: member_participation_count failed for width={width} mode={}",
                cand.mode
            );
            return ExitCode::from(1);
        }
        let samples_json: Vec<String> = samples.iter().map(|v| v.to_string()).collect();
        let line = format!(
            concat!(
                "{{\"primitive\":\"team_sync\",\"candidate\":{},\"knob_value\":{},",
                "\"width_requested\":{},\"width_effective\":{},\"spinners\":{},",
                "\"isa\":{},\"rep\":{},\"passed\":true,\"samples_ns\":[{}]}}"
            ),
            js(&cand.name),
            js(&cand.mode),
            width,
            width,
            spinners,
            js(&isa),
            rep,
            samples_json.join(","),
        );
        if let Err(e) = writeln!(writer, "{line}") {
            eprintln!("probe_t1c: write failed: {e}");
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
    fn t1c_shared_and_oversub_verify_participation_and_join_spinners() {
        for mode in ["shared_1x", "oversub_2x"] {
            let (ok, spinners, samples) =
                measure_under_contention(2, mode, 0, 3, 0, 5).expect("contention");
            assert!(ok, "mode {mode} failed");
            assert_eq!(spinners, if mode == "shared_1x" { 2 } else { 4 });
            assert_eq!(samples.len(), 3);
        }
    }
}
