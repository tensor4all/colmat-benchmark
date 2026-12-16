//! Probe class M: machine and process state probe (`M-machine-state`, #271/#281).
//!
//! Measures:
//! - `clean`: scalar/SSE `sqrt` loop before any SIMD GEMM call (or steady-state GEMM baseline for `first_call_gemm`);
//! - `after_leader_gemm`: scalar/SSE `sqrt` loop on the leader right after a `colmat` GEMM call;
//! - `after_member_gemm`: scalar/SSE `sqrt` loop on team members right after a `colmat` GEMM call
//!   on a held team (catches dirty upper vector state / missing `vzeroupper`, colmat-rs#238/#242);
//! - `first_call`: first `colmat` GEMM call in a fresh child process (`--first-call-once`).
//!
//! Reads `XINUSE` via `xgetbv(1)` (when CPUID advertises support) after each measurement.

#![allow(clippy::needless_range_loop)]

#[path = "../probe_common.rs"]
mod probe_common;

use colmat::linalg::matmul::matmul;
use colmat::{Accum, MatMut, MatRef, Par};
use probe_common::{
    detect_isa, fill_f64, js, measure_samples, read_xinuse, write_affinity_file, xinuse_upper_dirty,
    MatrixLayout, Order,
};
use std::fs::{File, OpenOptions};
use std::hint::black_box;
use std::io::{self, BufRead, BufReader, Write};
use std::path::PathBuf;
use std::process::{Command, ExitCode};
use std::sync::atomic::{AtomicBool, AtomicU64, Ordering};
use std::time::{Duration, Instant};

const SCALAR_ITERS: usize = 4096;
const GEMM_DIM: usize = 128;

/// Scalar/SSE `sqrt` chain sensitive to dirty upper AVX/AVX-512 register state (colmat-rs#238).
#[inline(never)]
fn scalar_sse_kernel(seed: f64, iters: usize) -> f64 {
    let mut x = black_box(seed);
    for _ in 0..iters {
        x = black_box((x + 1.0001_f64).sqrt() * 0.9999_f64 + 0.5_f64);
    }
    x
}

fn expected_scalar_checksum() -> f64 {
    let mut x = 1.25_f64;
    for _ in 0..SCALAR_ITERS {
        x = (x + 1.0001_f64).sqrt() * 0.9999_f64 + 0.5_f64;
    }
    x
}

fn run_gemm_once(
    dim: usize,
    a: &[f64],
    b: &[f64],
    c: &mut [f64],
    layout: MatrixLayout,
    par: Par<'_>,
) -> f64 {
    let a_ref =
        unsafe { MatRef::from_raw_parts(a.as_ptr(), dim, dim, layout.row_stride, layout.col_stride) };
    let b_ref =
        unsafe { MatRef::from_raw_parts(b.as_ptr(), dim, dim, layout.row_stride, layout.col_stride) };
    let c_mut = unsafe {
        MatMut::from_raw_parts_mut(
            c.as_mut_ptr(),
            dim,
            dim,
            layout.row_stride,
            layout.col_stride,
        )
    };
    matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, par);
    let mut sum = 0.0_f64;
    for i in 0..dim {
        sum += c[layout.offset(i, i)];
    }
    sum
}

fn run_first_call_child_once(width: usize) -> Result<(u64, f64, Option<u64>), String> {
    let layout = MatrixLayout::new(GEMM_DIM, GEMM_DIM, Order::F, 0);
    let a = fill_f64(layout, 41);
    let b = fill_f64(layout, 43);
    let mut c = vec![0.0_f64; layout.len];

    let (dur, checksum, xin) = if width <= 1 {
        let t0 = Instant::now();
        let cs = run_gemm_once(GEMM_DIM, &a, &b, &mut c, layout, Par::Seq);
        let d = t0.elapsed();
        (d, cs, read_xinuse())
    } else {
        #[cfg(feature = "fork-team")]
        {
            colmat::team::with_team(width, |par| {
                let t0 = Instant::now();
                let cs = run_gemm_once(GEMM_DIM, &a, &b, &mut c, layout, par);
                let d = t0.elapsed();
                (d, cs, read_xinuse())
            })
        }
        #[cfg(not(feature = "fork-team"))]
        {
            return Err(format!(
                "width={width} requires feature 'fork-team'"
            ));
        }
    };
    if !checksum.is_finite() {
        return Err("non-finite GEMM checksum".to_owned());
    }
    Ok(((dur.as_nanos() as u64).max(1), checksum, xin))
}

fn measure_first_call_via_children(
    width: usize,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
) -> Result<(bool, f64, Vec<u64>, Option<u64>), String> {
    let exe = std::env::current_exe().map_err(|e| format!("current_exe: {e}"))?;
    let budget = Duration::from_millis(min_sample_ms);
    let min_n = min_samples.max(1);
    let max_n = max_samples.max(min_n);
    let mut samples = Vec::with_capacity(min_n);
    let mut elapsed = Duration::ZERO;
    let mut first_checksum: Option<f64> = None;
    let mut max_diff = 0.0_f64;
    let mut last_xin: Option<u64> = None;

    while (samples.len() < min_n || elapsed < budget) && samples.len() < max_n {
        let out = Command::new(&exe)
            .args(["--first-call-once", "--width-requested", &width.to_string()])
            .output()
            .map_err(|e| format!("spawn child: {e}"))?;
        if !out.status.success() {
            let err = String::from_utf8_lossy(&out.stderr);
            return Err(format!("child failed ({}): {}", out.status, err.trim()));
        }
        let text = String::from_utf8_lossy(&out.stdout);
        let parts: Vec<&str> = text.trim().split('\t').collect();
        if parts.len() != 3 {
            return Err(format!("malformed child output: {text:?}"));
        }
        let ns: u64 = parts[0].parse().map_err(|e| format!("bad ns: {e}"))?;
        let cs: f64 = parts[1].parse().map_err(|e| format!("bad checksum: {e}"))?;
        let xin: Option<u64> = if parts[2] == "none" {
            None
        } else {
            Some(parts[2].parse().map_err(|e| format!("bad xinuse: {e}"))?)
        };
        if let Some(ref_cs) = first_checksum {
            max_diff = max_diff.max((cs - ref_cs).abs() / ref_cs.abs().max(1.0));
        } else {
            first_checksum = Some(cs);
        }
        last_xin = xin;
        samples.push(ns.max(1));
        elapsed += Duration::from_nanos(ns);
    }
    let passed = max_diff.is_finite() && max_diff <= 1.0e-10;
    Ok((passed, max_diff, samples, last_xin))
}

fn measure_clean_scalar(
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
) -> (bool, f64, Vec<u64>, Option<u64>) {
    let want = expected_scalar_checksum();
    let mut max_err = 0.0_f64;
    let samples = measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
        let t0 = Instant::now();
        let got = scalar_sse_kernel(1.25_f64, SCALAR_ITERS);
        let d = t0.elapsed();
        max_err = max_err.max((got - want).abs());
        d
    });
    let xin = read_xinuse();
    let passed = max_err.is_finite() && max_err <= 1.0e-12;
    (passed, max_err, samples, xin)
}

fn measure_steady_gemm(
    width: usize,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
) -> Result<(bool, f64, Vec<u64>, Option<u64>), String> {
    let layout = MatrixLayout::new(GEMM_DIM, GEMM_DIM, Order::F, 0);
    let a = fill_f64(layout, 41);
    let b = fill_f64(layout, 43);
    let mut c = vec![0.0_f64; layout.len];

    let mut run_loop = |mut par: Par<'_>| -> (bool, f64, Vec<u64>, Option<u64>) {
        // Warm-up so first-call cost is excluded from steady-state baseline.
        let ref_cs = run_gemm_once(GEMM_DIM, &a, &b, &mut c, layout, par.reborrow());
        let _ = run_gemm_once(GEMM_DIM, &a, &b, &mut c, layout, par.reborrow());
        let mut max_diff = 0.0_f64;
        let samples = measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
            c.fill(0.0);
            let t0 = Instant::now();
            let cs = run_gemm_once(GEMM_DIM, &a, &b, &mut c, layout, par.reborrow());
            let d = t0.elapsed();
            max_diff = max_diff.max((cs - ref_cs).abs() / ref_cs.abs().max(1.0));
            d
        });
        let xin = read_xinuse();
        (max_diff.is_finite() && max_diff <= 1.0e-10, max_diff, samples, xin)
    };

    if width <= 1 {
        Ok(run_loop(Par::Seq))
    } else {
        #[cfg(feature = "fork-team")]
        {
            Ok(colmat::team::with_team(width, run_loop))
        }
        #[cfg(not(feature = "fork-team"))]
        {
            Err(format!("width={width} requires feature 'fork-team'"))
        }
    }
}

fn measure_after_leader_gemm(
    width: usize,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
) -> Result<(bool, f64, Vec<u64>, Option<u64>), String> {
    let layout = MatrixLayout::new(GEMM_DIM, GEMM_DIM, Order::F, 0);
    let a = fill_f64(layout, 51);
    let b = fill_f64(layout, 53);
    let mut c = vec![0.0_f64; layout.len];
    let want = expected_scalar_checksum();

    let mut run_loop = |mut par: Par<'_>| -> (bool, f64, Vec<u64>, Option<u64>) {
        let mut max_err = 0.0_f64;
        let mut last_xin = None;
        let samples = measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
            let _ = run_gemm_once(GEMM_DIM, &a, &b, &mut c, layout, par.reborrow());
            last_xin = read_xinuse();
            let t0 = Instant::now();
            let got = scalar_sse_kernel(1.25_f64, SCALAR_ITERS);
            let d = t0.elapsed();
            max_err = max_err.max((got - want).abs());
            d
        });
        (max_err.is_finite() && max_err <= 1.0e-12, max_err, samples, last_xin)
    };

    if width <= 1 {
        Ok(run_loop(Par::Seq))
    } else {
        #[cfg(feature = "fork-team")]
        {
            Ok(colmat::team::with_team(width, run_loop))
        }
        #[cfg(not(feature = "fork-team"))]
        {
            Err(format!("width={width} requires feature 'fork-team'"))
        }
    }
}

fn measure_after_member_gemm(
    width: usize,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
) -> Result<(bool, f64, Vec<u64>, Option<u64>), String> {
    if width <= 1 {
        // A 1T team has no member: measuring the leader here would label a leader measurement
        // `after_member_gemm` (#284). The grid declares `min_width: 2` for this candidate.
        return Err("after_member_gemm needs a team of width >= 2 (no member at width 1)".to_owned());
    }
    #[cfg(feature = "fork-team")]
    {
        let layout = MatrixLayout::new(GEMM_DIM, GEMM_DIM, Order::F, 0);
        let a = fill_f64(layout, 61);
        let b = fill_f64(layout, 63);
        let mut c = vec![0.0_f64; layout.len];
        let want = expected_scalar_checksum();

        let pool = threadteam::Pool::builder()
            .threads(width)
            .acquire_timeout(Duration::from_secs(30))
            .build()
            .map_err(|e| format!("threadteam build failed: {e}"))?;
        let team = pool
            .into_team(width)
            .map_err(|_| "threadteam into_team failed".to_owned())?;
        let mut exec = team.exec(width);
        let res = exec
            .team(|mut t| {
                let any_bad = AtomicBool::new(false);
                let any_xin_seen = AtomicBool::new(false);
                let combined_xin = AtomicU64::new(0);
                let samples =
                    measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
                        let _ = run_gemm_once(
                            GEMM_DIM,
                            &a,
                            &b,
                            &mut c,
                            layout,
                            Par::Team(t.reborrow()),
                        );
                        let max_member_ns = AtomicU64::new(0);
                        t.reborrow().run(|idx, size| {
                            // Measure members (idx > 0) when width > 1; leader skips to stay off critical path.
                            if size > 1 && idx == 0 {
                                return;
                            }
                            if let Some(x) = read_xinuse() {
                                any_xin_seen.store(true, Ordering::Relaxed);
                                combined_xin.fetch_or(x, Ordering::Relaxed);
                            }
                            let t0 = Instant::now();
                            let got = scalar_sse_kernel(1.25_f64, SCALAR_ITERS);
                            let ns = (t0.elapsed().as_nanos() as u64).max(1);
                            if !got.is_finite() || (got - want).abs() > 1.0e-12 {
                                any_bad.store(true, Ordering::Relaxed);
                            }
                            max_member_ns.fetch_max(ns, Ordering::Relaxed);
                        });
                        Duration::from_nanos(max_member_ns.load(Ordering::Relaxed).max(1))
                    });
                let xin = if any_xin_seen.load(Ordering::Relaxed) {
                    Some(combined_xin.load(Ordering::Relaxed))
                } else {
                    None
                };
                let ok = !any_bad.load(Ordering::Relaxed);
                (ok, if ok { 0.0_f64 } else { 1.0_f64 }, samples, xin)
            })
            .map_err(|_| "threadteam exec.team failed".to_owned())?;
        Ok(res)
    }
    #[cfg(not(feature = "fork-team"))]
    {
        Err(format!("width={width} requires feature 'fork-team'"))
    }
}

#[derive(Clone, Debug)]
struct CellSpec {
    primitive: String, // "scalar_after_gemm" or "first_call_gemm"
    width: usize,
}

#[derive(Clone, Debug)]
struct CandSpec {
    name: String,
    knob_value: String,
}

fn parse_cells_file(path: &PathBuf) -> Result<Vec<CellSpec>, String> {
    let fh = File::open(path).map_err(|e| format!("open {}: {e}", path.display()))?;
    let mut out = Vec::new();
    for (lineno, line) in BufReader::new(fh).lines().enumerate() {
        let line = line.map_err(|e| format!("read {}: {e}", path.display()))?;
        let trimmed = line.trim();
        if trimmed.is_empty() || trimmed.starts_with('#') {
            continue;
        }
        let cols: Vec<&str> = trimmed.split('\t').collect();
        if cols.len() != 2 {
            return Err(format!(
                "{}:{}: expected 2 columns (primitive, width)",
                path.display(),
                lineno + 1
            ));
        }
        out.push(CellSpec {
            primitive: cols[0].to_owned(),
            width: cols[1].parse().map_err(|e| format!("bad width: {e}"))?,
        });
    }
    Ok(out)
}

fn parse_candidates(spec: &str) -> Result<Vec<CandSpec>, String> {
    let mut out = Vec::new();
    for part in spec.split(',').filter(|p| !p.trim().is_empty()) {
        let items: Vec<&str> = part.split(':').collect();
        if items.len() != 2 {
            return Err(format!("invalid candidate {part:?}; expected name:knob_value"));
        }
        out.push(CandSpec {
            name: items[0].trim().to_owned(),
            knob_value: items[1].trim().to_owned(),
        });
    }
    if out.is_empty() {
        return Err("candidates list cannot be empty".to_owned());
    }
    Ok(out)
}

fn main() -> ExitCode {
    let mut args = std::env::args().skip(1);
    let mut first_call_once = false;
    let mut width_requested: usize = 1;
    let mut cells_file: Option<PathBuf> = None;
    let mut candidates_arg: Option<String> = None;
    let mut rep: usize = 0;
    let mut prime_ms: u64 = 0;
    let mut min_samples: usize = 11;
    let mut min_sample_ms: u64 = 20;
    let mut max_samples: usize = 201;
    let mut out_path: Option<PathBuf> = None;
    let mut affinity_out: Option<PathBuf> = None;

    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--first-call-once" => first_call_once = true,
            "--width-requested" => {
                width_requested = args.next().and_then(|s| s.parse().ok()).unwrap_or(1)
            }
            "--cells-file" => cells_file = args.next().map(PathBuf::from),
            "--candidates" => candidates_arg = args.next(),
            "--rep" => rep = args.next().and_then(|s| s.parse().ok()).unwrap_or(0),
            "--prime-ms" => prime_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(0),
            "--samples" => min_samples = args.next().and_then(|s| s.parse().ok()).unwrap_or(11),
            "--min-sample-ms" => {
                min_sample_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(20)
            }
            "--max-samples" => {
                max_samples = args.next().and_then(|s| s.parse().ok()).unwrap_or(201)
            }
            "--out" => out_path = args.next().map(PathBuf::from),
            "--affinity-out" => affinity_out = args.next().map(PathBuf::from),
            "--help" | "-h" => {
                eprintln!(
                    "usage: probe_m --cells-file <tsv> --candidates <name:knob_value,...> [--rep R] [--prime-ms MS] [--samples N] [--min-sample-ms MS] [--max-samples N] [--out JSONL] [--affinity-out FILE]"
                );
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("probe_m: unknown option {other}");
                return ExitCode::from(2);
            }
        }
    }

    if first_call_once {
        match run_first_call_child_once(width_requested) {
            Ok((ns, cs, xin)) => {
                let xin_s = xin.map(|v| v.to_string()).unwrap_or_else(|| "none".to_owned());
                println!("{ns}\t{cs:.17e}\t{xin_s}");
                return ExitCode::SUCCESS;
            }
            Err(e) => {
                eprintln!("probe_m --first-call-once: {e}");
                return ExitCode::from(1);
            }
        }
    }

    if let Some(ref aff) = affinity_out {
        if let Err(e) = write_affinity_file(aff) {
            eprintln!("probe_m: {e}");
            return ExitCode::from(1);
        }
    }

    let cells = match cells_file
        .as_ref()
        .ok_or_else(|| "missing --cells-file".to_owned())
        .and_then(parse_cells_file)
    {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_m: {e}");
            return ExitCode::from(2);
        }
    };
    let cands = match candidates_arg
        .as_deref()
        .ok_or_else(|| "missing --candidates".to_owned())
        .and_then(parse_candidates)
    {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_m: {e}");
            return ExitCode::from(2);
        }
    };

    let isa = detect_isa();
    let mut writer: Box<dyn Write> = match out_path {
        Some(p) => match OpenOptions::new().create(true).write(true).truncate(true).open(&p) {
            Ok(f) => Box::new(io::BufWriter::new(f)),
            Err(e) => {
                eprintln!("probe_m: cannot open {}: {e}", p.display());
                return ExitCode::from(1);
            }
        },
        None => Box::new(io::BufWriter::new(io::stdout().lock())),
    };

    for cell in &cells {
        for cand in &cands {
            // Pair each declared primitive with its physically meaningful candidates.
            let applicable = match (cell.primitive.as_str(), cand.knob_value.as_str()) {
                ("scalar_after_gemm", "clean" | "after_leader_gemm") => true,
                ("scalar_after_gemm", "after_member_gemm") => cell.width >= 2,
                ("first_call_gemm", "clean" | "first_call") => true,
                _ => false,
            };
            if !applicable {
                continue;
            }
            let result = match (cell.primitive.as_str(), cand.knob_value.as_str()) {
                ("scalar_after_gemm", "clean") => {
                    Ok(measure_clean_scalar(prime_ms, min_samples, min_sample_ms, max_samples))
                }
                ("scalar_after_gemm", "after_leader_gemm") => measure_after_leader_gemm(
                    cell.width,
                    prime_ms,
                    min_samples,
                    min_sample_ms,
                    max_samples,
                ),
                ("scalar_after_gemm", "after_member_gemm") => measure_after_member_gemm(
                    cell.width,
                    prime_ms,
                    min_samples,
                    min_sample_ms,
                    max_samples,
                ),
                ("first_call_gemm", "clean") => measure_steady_gemm(
                    cell.width,
                    prime_ms,
                    min_samples,
                    min_sample_ms,
                    max_samples,
                ),
                ("first_call_gemm", "first_call") => {
                    measure_first_call_via_children(cell.width, min_samples, min_sample_ms, max_samples)
                }
                (p, kv) => Err(format!("unsupported pair ({p}, {kv})")),
            };
            let (passed, residual, samples, xin) = match result {
                Ok(r) => r,
                Err(e) => {
                    eprintln!("probe_m: {e}");
                    return ExitCode::from(1);
                }
            };
            if !passed {
                eprintln!(
                    "probe_m: correctness check failed for primitive={} candidate={} width={} residual={residual:e}",
                    cell.primitive, cand.name, cell.width
                );
                return ExitCode::from(1);
            }
            let samples_json: Vec<String> = samples.iter().map(|v| v.to_string()).collect();
            let xin_json = xin.map(|v| v.to_string()).unwrap_or_else(|| "null".to_owned());
            let dirty_json = match xin {
                Some(v) => xinuse_upper_dirty(v).to_string(),
                None => "null".to_owned(),
            };
            let line = format!(
                concat!(
                    "{{\"primitive\":{},\"dtype\":\"f64\",\"candidate\":{},\"knob_value\":{},",
                    "\"width_requested\":{},\"width_effective\":{},\"isa\":{},\"rep\":{},",
                    "\"passed\":true,\"residual\":{:e},\"xinuse\":{},\"upper_vector_dirty\":{},",
                    "\"samples_ns\":[{}]}}"
                ),
                js(&cell.primitive),
                js(&cand.name),
                js(&cand.knob_value),
                cell.width,
                cell.width,
                js(&isa),
                rep,
                residual,
                xin_json,
                dirty_json,
                samples_json.join(","),
            );
            if let Err(e) = writeln!(writer, "{line}") {
                eprintln!("probe_m: write failed: {e}");
                return ExitCode::from(1);
            }
        }
    }
    let _ = writer.flush();
    ExitCode::SUCCESS
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn clean_and_after_gemm_scalar_checksum_pass() {
        let (ok0, err0, s0, _) = measure_clean_scalar(0, 3, 0, 5);
        assert!(ok0, "clean scalar failed: {err0}");
        assert_eq!(s0.len(), 3);

        let (ok1, err1, s1, _) = measure_after_leader_gemm(1, 0, 3, 0, 5).expect("leader");
        assert!(ok1, "after_leader_gemm failed: {err1}");
        assert_eq!(s1.len(), 3);

        let (ok2, err2, s2, _) = measure_after_member_gemm(2, 0, 3, 0, 5).expect("member");
        assert!(ok2, "after_member_gemm failed: {err2}");
        assert_eq!(s2.len(), 3);

        let (ok3, err3, s3, _) = measure_steady_gemm(1, 0, 3, 0, 5).expect("steady");
        assert!(ok3, "steady_gemm failed: {err3}");
        assert_eq!(s3.len(), 3);
    }
}
