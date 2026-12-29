//! Shared helpers for the colmat-next-rs probe binaries (F1, F2, S2).

mod frequency_scope;
pub mod record;
pub mod v;

use dyn_stack::{MemBuffer, MemStack, StackReq};
use std::fs::File;
use std::hint::black_box;
use std::io::Write;
use std::path::Path;
use std::time::{Duration, Instant};

/// Time-based priming spin, identical to `fbench`'s `probe_common::prime`.
pub fn prime(prime_ms: u64) {
    if prime_ms == 0 {
        return;
    }
    let until = Instant::now() + Duration::from_millis(prime_ms);
    let mut x = 0x1234_5678_9abc_def0_u64;
    while Instant::now() < until {
        for _ in 0..1024 {
            x = black_box(x.wrapping_mul(6364136223846793005).wrapping_add(1));
        }
    }
}

/// Prime for `prime_ms`, then collect sample durations in nanoseconds until both
/// `min_samples` and `min_sample_ms` of clocked time have elapsed (capped at `max_samples`).
pub fn measure_samples(
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
    mut f: impl FnMut() -> Duration,
) -> Vec<u64> {
    prime(prime_ms);
    let budget = Duration::from_millis(min_sample_ms);
    let min_n = min_samples.max(1);
    let max_n = max_samples.max(min_n);
    let mut samples = Vec::with_capacity(min_n);
    let mut elapsed = Duration::ZERO;
    frequency_scope::boundary("start");
    while (samples.len() < min_n || elapsed < budget) && samples.len() < max_n {
        let d = f();
        elapsed += d;
        let ns = (d.as_nanos() as u64).max(1);
        samples.push(ns);
    }
    frequency_scope::boundary("stop");
    samples
}

/// `Cpus_allowed_list` from `/proc/self/status` (Linux), else `unknown`.
pub fn cpus_allowed_list() -> String {
    if let Ok(status) = std::fs::read_to_string("/proc/self/status") {
        for line in status.lines() {
            if let Some(rest) = line.strip_prefix("Cpus_allowed_list:") {
                return rest.trim().to_owned();
            }
        }
    }
    "unknown".to_owned()
}

/// Write the affinity/placement file the probe runner reads back.
pub fn write_affinity_file(path: &Path) -> Result<(), String> {
    let placement = std::env::var("FBENCH_PLACEMENT")
        .or_else(|_| std::env::var("PINNED_PLACEMENT"))
        .unwrap_or_else(|_| "unknown".to_owned());
    let cpus = cpus_allowed_list();
    let mut fh = File::create(path)
        .map_err(|e| format!("failed to create affinity file {}: {e}", path.display()))?;
    writeln!(fh, "placement: {placement}")
        .and_then(|_| writeln!(fh, "Cpus_allowed_list: {cpus}"))
        .map_err(|e| format!("failed to write affinity file {}: {e}", path.display()))
}

/// Measure `(scratch_bytes, scratch_high_water_bytes)` for a `MemStack`-consuming call using
/// complementary sentinel fills (`0xA5` and `0x5A`) so even zero-written bytes are detected
/// (the same method as `fbench`'s `probe_common::measure_scratch_high_water`).
pub fn measure_scratch_high_water(
    req: StackReq,
    mut run: impl FnMut(&mut MemStack),
) -> (usize, usize) {
    let size = req.size_bytes();
    if size == 0 {
        let mut empty: [core::mem::MaybeUninit<u8>; 0] = [];
        let stack = MemStack::new(&mut empty);
        run(stack);
        return (0, 0);
    }
    let mut buf = MemBuffer::new(req);
    let mut high_water = 0usize;
    for sentinel in [0xA5u8, 0x5Au8] {
        for b in buf.iter_mut() {
            b.write(sentinel);
        }
        run(MemStack::new(&mut buf));
        // SAFETY: every byte in `buf` was initialized to `sentinel` immediately before `run`.
        for idx in (0..buf.len()).rev() {
            let val = unsafe { buf[idx].assume_init() };
            if val != sentinel {
                high_water = high_water.max(idx + 1);
                break;
            }
        }
    }
    (size, high_water.min(size))
}

/// The instruction sets this host offers, as the record's `isa`.
pub fn detect_isa() -> String {
    #[allow(unused_mut)]
    let mut v: Vec<&str> = vec![std::env::consts::ARCH];
    #[cfg(target_arch = "x86_64")]
    {
        if std::arch::is_x86_feature_detected!("avx512f") {
            v.push("avx512f");
        }
        if std::arch::is_x86_feature_detected!("avx2") {
            v.push("avx2");
        }
        if std::arch::is_x86_feature_detected!("fma") {
            v.push("fma");
        }
    }
    #[cfg(target_arch = "aarch64")]
    {
        v.push("neon");
    }
    v.join("+")
}

/// Split a `name:knob_value` candidate entry at the first colon (knob values may contain colons).
pub fn parse_candidates(spec: &str) -> Result<Vec<(String, String)>, String> {
    let mut out = Vec::new();
    for part in spec.split(',').filter(|p| !p.trim().is_empty()) {
        let Some((name, value)) = part.split_once(':') else {
            return Err(format!("invalid candidate {part:?}; expected name:knob_value"));
        };
        if name.trim().is_empty() || value.trim().is_empty() {
            return Err(format!("invalid candidate {part:?}; empty name or knob_value"));
        }
        out.push((name.trim().to_owned(), value.trim().to_owned()));
    }
    if out.is_empty() {
        return Err("candidates list cannot be empty".to_owned());
    }
    Ok(out)
}

/// Absolute difference that propagates a non-finite operand as `+inf`.
///
/// A `d > worst` residual reduction is false for NaN, so an all-NaN result would otherwise
/// pass with zero residual. Use this difference before reducing so non-finite output fails.
pub fn finite_abs_diff(got: f64, want: f64) -> f64 {
    let d = (got - want).abs();
    if d.is_finite() { d } else { f64::INFINITY }
}

/// Escape a string for a JSON string literal.
pub fn json_str(s: &str) -> String {
    let mut out = String::with_capacity(s.len() + 2);
    out.push('"');
    for ch in s.chars() {
        match ch {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
            c => out.push(c),
        }
    }
    out.push('"');
    out
}

/// A cell line: target, dtype, m, n, k (or `null`), order, group.
#[derive(Clone, Debug)]
pub struct Cell {
    pub target: String,
    pub dtype: String,
    pub m: usize,
    pub n: usize,
    pub k: Option<usize>,
    pub order: String,
    pub group: String,
}

pub fn parse_cells_file(path: &Path, with_dtype: bool) -> Result<Vec<Cell>, String> {
    let text = std::fs::read_to_string(path)
        .map_err(|e| format!("open {}: {e}", path.display()))?;
    let mut out = Vec::new();
    for (lineno, line) in text.lines().enumerate() {
        let t = line.trim();
        if t.is_empty() || t.starts_with('#') {
            continue;
        }
        let cols: Vec<&str> = t.split('\t').collect();
        let (target, dtype, m, n, k, order, group) = if with_dtype {
            if cols.len() != 7 {
                return Err(format!(
                    "{}:{}: expected 7 columns (target, dtype, m, n, k, order, group)",
                    path.display(),
                    lineno + 1
                ));
            }
            (
                cols[0],
                cols[1],
                cols[2],
                cols[3],
                cols[4],
                cols[5],
                cols[6],
            )
        } else {
            if cols.len() != 6 {
                return Err(format!(
                    "{}:{}: expected 6 columns (target, m, n, k, order, group)",
                    path.display(),
                    lineno + 1
                ));
            }
            (cols[0], "f64", cols[1], cols[2], cols[3], cols[4], cols[5])
        };
        let m: usize = m.parse().map_err(|e| format!("bad m: {e}"))?;
        let n: usize = n.parse().map_err(|e| format!("bad n: {e}"))?;
        let k = if k == "null" {
            None
        } else {
            Some(k.parse().map_err(|e| format!("bad k: {e}"))?)
        };
        out.push(Cell {
            target: target.to_owned(),
            dtype: dtype.to_owned(),
            m,
            n,
            k,
            order: order.to_owned(),
            group: group.to_owned(),
        });
    }
    Ok(out)
}

/// Parse the common timing flags of the new probe binaries.
#[derive(Clone, Debug)]
pub struct TimingArgs {
    pub cells_file: String,
    pub candidates: String,
    pub width_requested: usize,
    pub rep: usize,
    pub prime_ms: u64,
    pub samples: usize,
    pub min_sample_ms: u64,
    pub max_samples: usize,
    pub tol: f64,
    pub out: Option<String>,
    pub affinity_out: Option<String>,
}

pub fn parse_timing_args() -> Result<TimingArgs, String> {
    let mut args = std::env::args().skip(1);
    let mut cells_file = None;
    let mut candidates = None;
    let mut width_requested = 1usize;
    let mut rep = 0usize;
    let mut prime_ms = 250u64;
    let mut samples = 11usize;
    let mut min_sample_ms = 50u64;
    let mut max_samples = 201usize;
    let mut tol = 1.0e-10f64;
    let mut out = None;
    let mut affinity_out = None;
    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--cells-file" => cells_file = args.next(),
            "--candidates" => candidates = args.next(),
            "--width-requested" => {
                width_requested = args
                    .next()
                    .and_then(|s| s.parse().ok())
                    .ok_or("bad --width-requested")?
            }
            "--rep" => rep = args.next().and_then(|s| s.parse().ok()).ok_or("bad --rep")?,
            "--prime-ms" => prime_ms = args.next().and_then(|s| s.parse().ok()).ok_or("bad --prime-ms")?,
            "--samples" => samples = args.next().and_then(|s| s.parse().ok()).ok_or("bad --samples")?,
            "--min-sample-ms" => {
                min_sample_ms = args.next().and_then(|s| s.parse().ok()).ok_or("bad --min-sample-ms")?
            }
            "--max-samples" => {
                max_samples = args.next().and_then(|s| s.parse().ok()).ok_or("bad --max-samples")?
            }
            "--tol" => tol = args.next().and_then(|s| s.parse().ok()).ok_or("bad --tol")?,
            "--out" => out = args.next(),
            "--affinity-out" => affinity_out = args.next(),
            "--help" | "-h" => {
                return Err("usage: --cells-file FILE --candidates name:value,... [--rep R] [--prime-ms MS] [--samples N] [--min-sample-ms MS] [--max-samples N] [--tol TOL] [--out JSONL] [--affinity-out FILE]".to_owned());
            }
            other => return Err(format!("unknown option {other}")),
        }
    }
    Ok(TimingArgs {
        cells_file: cells_file.ok_or("--cells-file is required")?,
        candidates: candidates.ok_or("--candidates is required")?,
        width_requested,
        rep,
        prime_ms,
        samples,
        min_sample_ms,
        max_samples,
        tol,
        out,
        affinity_out,
    })
}

/// Truncate the output file on process start (the runner expects each execution to start fresh).
pub fn truncate_out(path: Option<&str>) -> Result<(), String> {
    if let Some(p) = path {
        File::create(p).map_err(|e| format!("create {p}: {e}"))?;
    }
    Ok(())
}

/// Append one raw JSON row to the output path.
pub fn write_row(path: Option<&str>, line: &str) -> Result<(), String> {
    match path {
        Some(p) => {
            let mut fh = std::fs::OpenOptions::new()
                .create(true)
                .append(true)
                .open(p)
                .map_err(|e| format!("open {p}: {e}"))?;
            writeln!(fh, "{line}").map_err(|e| format!("write {p}: {e}"))
        }
        None => {
            println!("{line}");
            Ok(())
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn high_water_scan_detects_written_bytes() {
        let req = StackReq::new::<u8>(64);
        let (size, high_water) = measure_scratch_high_water(req, |stack| {
            let (buf, _) = stack.make_uninit::<u8>(10);
            for b in buf.iter_mut() {
                b.write(1);
            }
        });
        assert_eq!(high_water, 10);
        assert_eq!(size, req.size_bytes());
    }

    #[test]
    fn non_finite_difference_is_not_a_zero_residual() {
        let mut worst = 0.0f64;
        for (got, want) in [(f64::NAN, 1.0), (f64::INFINITY, 1.0), (1.0, 1.0)] {
            let d = finite_abs_diff(got, want);
            if d > worst {
                worst = d;
            }
        }
        assert!(!worst.is_finite());
        assert!(!(worst <= 1.0e-10));
        assert_eq!(finite_abs_diff(1.0, f64::NAN), f64::INFINITY);
    }
}
