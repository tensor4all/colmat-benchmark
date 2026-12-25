//! Probe class B1: cache blocking and packing rule (pack_rhs = auto/always/never).
//!
//! Uses the run-time packing override of `t4a-private-gemm-x86#41` on one thread around the
//! power-of-two cliff neighborhood (`colmat-rs#253` E1), verifies the product against a naive
//! reference outside the timed region, and emits raw timing rows.

use private_gemm_x86::{
    Accum, DType, DstKind, GemmOverrides, IType, InstrSet, PackPolicy, gemm_stack_bytes,
    gemm_with_stack, set_overrides,
};
use std::fs::File;
use std::hint::black_box;
use std::io::Write;
use std::path::Path;
use std::process::ExitCode;
use std::time::{Duration, Instant};

fn h(i: usize, j: usize, salt: u64) -> f64 {
    let mut x = (i as u64)
        .wrapping_mul(0x9e37_79b9_7f4a_7c15)
        .wrapping_add((j as u64).wrapping_mul(0xbf58_476d_1ce4_e5b9))
        .wrapping_add(salt.wrapping_mul(0x94d0_49bb_1331_11eb));
    x ^= x >> 31;
    x = x.wrapping_mul(0xbf58_476d_1ce4_e5b9);
    x ^= x >> 29;
    let unit = ((x >> 11) as f64) / ((1u64 << 53) as f64);
    2.0 * unit - 1.0
}

fn prime(prime_ms: u64) {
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

#[path = "../../../next-probes/src/frequency_scope.rs"]
mod frequency_scope;

fn measure_samples(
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
        samples.push((d.as_nanos() as u64).max(1));
    }
    frequency_scope::boundary("stop");
    samples
}

fn detect_isa() -> (String, InstrSet) {
    #[cfg(target_arch = "x86_64")]
    {
        let mut parts = vec!["x86_64"];
        if std::arch::is_x86_feature_detected!("avx512f") {
            parts.push("avx512f");
        }
        if std::arch::is_x86_feature_detected!("avx2") {
            parts.push("avx2");
        }
        if std::arch::is_x86_feature_detected!("fma") {
            parts.push("fma");
        }
        let instr = if std::arch::is_x86_feature_detected!("avx512f") {
            InstrSet::Avx512
        } else {
            InstrSet::Avx256
        };
        (parts.join("+"), instr)
    }
    #[cfg(not(target_arch = "x86_64"))]
    {
        (std::env::consts::ARCH.to_owned(), InstrSet::Avx256)
    }
}

fn cpus_allowed_list() -> String {
    if let Ok(status) = std::fs::read_to_string("/proc/self/status") {
        for line in status.lines() {
            if let Some(rest) = line.strip_prefix("Cpus_allowed_list:") {
                return rest.trim().to_owned();
            }
        }
    }
    "unknown".to_owned()
}

fn write_affinity_file(path: &Path) -> Result<(), String> {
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

fn finite_abs_diff(got: f64, want: f64) -> f64 {
    let d = (got - want).abs();
    if d.is_finite() { d } else { f64::INFINITY }
}

fn json_str(s: &str) -> String {
    let mut out = String::with_capacity(s.len() + 2);
    out.push('"');
    for ch in s.chars() {
        match ch {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            c => out.push(c),
        }
    }
    out.push('"');
    out
}

fn parse_policy(s: &str) -> Result<PackPolicy, String> {
    match s {
        "auto" => Ok(PackPolicy::Auto),
        "always" => Ok(PackPolicy::Always),
        "never" => Ok(PackPolicy::Never),
        other => Err(format!("unknown pack policy {other:?}")),
    }
}

fn main() -> ExitCode {
    let mut args = std::env::args().skip(1);
    let mut cells_file: Option<String> = None;
    let mut candidates_arg: Option<String> = None;
    let mut rep = 0usize;
    let mut prime_ms = 250u64;
    let mut samples_n = 11usize;
    let mut min_sample_ms = 50u64;
    let mut max_samples = 201usize;
    let mut tol = 1.0e-10f64;
    let mut out: Option<String> = None;
    let mut affinity_out: Option<String> = None;
    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--cells-file" => cells_file = args.next(),
            "--candidates" => candidates_arg = args.next(),
            "--width-requested" => {
                let _ = args.next();
            }
            "--rep" => rep = args.next().and_then(|s| s.parse().ok()).unwrap_or(0),
            "--prime-ms" => prime_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(250),
            "--samples" => samples_n = args.next().and_then(|s| s.parse().ok()).unwrap_or(11),
            "--min-sample-ms" => {
                min_sample_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(50)
            }
            "--max-samples" => {
                max_samples = args.next().and_then(|s| s.parse().ok()).unwrap_or(201)
            }
            "--tol" => tol = args.next().and_then(|s| s.parse().ok()).unwrap_or(1.0e-10),
            "--out" => out = args.next(),
            "--affinity-out" => affinity_out = args.next(),
            "--help" | "-h" => {
                eprintln!("usage: probe_b1 --cells-file FILE --candidates name:policy,... [--rep R] [--prime-ms MS] [--samples N] [--min-sample-ms MS] [--max-samples N] [--tol TOL] [--out JSONL] [--affinity-out FILE]");
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("probe_b1: unknown option {other}");
                return ExitCode::from(2);
            }
        }
    }
    let Some(cells_file) = cells_file else {
        eprintln!("probe_b1: --cells-file is required");
        return ExitCode::from(2);
    };
    let Some(candidates_arg) = candidates_arg else {
        eprintln!("probe_b1: --candidates is required");
        return ExitCode::from(2);
    };
    if let Some(p) = out.as_deref() {
        if let Err(e) = File::create(p) {
            eprintln!("probe_b1: create {p}: {e}");
            return ExitCode::from(2);
        }
    }
    if let Some(p) = affinity_out.as_deref() {
        if let Err(e) = write_affinity_file(Path::new(p)) {
            eprintln!("probe_b1: {e}");
            return ExitCode::from(2);
        }
    }
    let mut cands = Vec::new();
    for part in candidates_arg.split(',').filter(|p| !p.trim().is_empty()) {
        let Some((name, value)) = part.split_once(':') else {
            eprintln!("probe_b1: invalid candidate {part:?}");
            return ExitCode::from(2);
        };
        match parse_policy(value.trim()) {
            Ok(p) => cands.push((name.trim().to_owned(), value.trim().to_owned(), p)),
            Err(e) => {
                eprintln!("probe_b1: {e}");
                return ExitCode::from(2);
            }
        }
    }
    if cands.is_empty() {
        eprintln!("probe_b1: candidates list cannot be empty");
        return ExitCode::from(2);
    }
    let text = match std::fs::read_to_string(&cells_file) {
        Ok(t) => t,
        Err(e) => {
            eprintln!("probe_b1: open {cells_file}: {e}");
            return ExitCode::from(2);
        }
    };
    let (isa, instr) = detect_isa();
    let kernel = match instr {
        InstrSet::Avx512 => "x86_avx512",
        InstrSet::Avx256 => "x86_avx2",
    };
    let emit = |line: &str| -> Result<(), String> {
        match out.as_deref() {
            Some(p) => {
                let mut fh = std::fs::OpenOptions::new()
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
    };
    for (lineno, line) in text.lines().enumerate() {
        let t = line.trim();
        if t.is_empty() || t.starts_with('#') {
            continue;
        }
        let cols: Vec<&str> = t.split('\t').collect();
        if cols.len() != 6 {
            eprintln!("{}:{}: expected 6 columns (primitive, m, n, k, order, group)", cells_file, lineno + 1);
            return ExitCode::from(2);
        }
        let primitive = cols[0];
        let m: usize = cols[1].parse().unwrap_or_else(|_| std::process::exit(2));
        let n: usize = cols[2].parse().unwrap_or_else(|_| std::process::exit(2));
        let k: usize = cols[3].parse().unwrap_or_else(|_| std::process::exit(2));
        let order = cols[4];
        let group = cols[5];
        if primitive != "gemm" || order != "f" {
            eprintln!("probe_b1: only gemm in f order is declared; got {primitive}/{order}");
            return ExitCode::from(2);
        }
        let mut a = vec![0.0f64; m * k];
        let mut b = vec![0.0f64; k * n];
        for j in 0..k {
            for i in 0..m {
                a[i + j * m] = h(i, j, 11);
            }
        }
        for j in 0..n {
            for i in 0..k {
                b[i + j * k] = h(i, j, 23);
            }
        }
        let mut c_ref = vec![0.0f64; m * n];
        for j in 0..n {
            for i in 0..m {
                let mut acc = 0.0f64;
                for p in 0..k {
                    acc += a[i + p * m] * b[p + j * k];
                }
                c_ref[i + j * m] = acc;
            }
        }
        let frob_ref = c_ref.iter().map(|v| v * v).sum::<f64>().sqrt();
        let scale = (m.max(n).max(k) as f64) * frob_ref.max(1.0);
        for (cand_name, knob_value, policy) in &cands {
            set_overrides(GemmOverrides {
                pack_b: *policy,
                ..GemmOverrides::default()
            });
            let stack_bytes = gemm_stack_bytes(DType::F64, instr, m, n, k);
            let mut stack = vec![std::mem::MaybeUninit::<u8>::uninit(); stack_bytes];
            let mut c = vec![0.0f64; m * n];
            let alpha = 1.0f64;
            let samples = measure_samples(
                prime_ms,
                samples_n,
                min_sample_ms,
                max_samples,
                || {
                    let c_ptr = c.as_mut_ptr().cast();
                    let a_ptr = a.as_ptr().cast();
                    let b_ptr = b.as_ptr().cast();
                    let alpha_ptr = (&alpha as *const f64).cast();
                    let t0 = Instant::now();
                    // SAFETY: the buffers hold the declared m x k, k x n and m x n column-major
                    // matrices, the stack is sized by gemm_stack_bytes for this shape, and the
                    // strides are the tight column-major ones.
                    unsafe {
                        gemm_with_stack(
                            DType::F64,
                            IType::U64,
                            instr,
                            m,
                            n,
                            k,
                            c_ptr,
                            1,
                            m as isize,
                            std::ptr::null(),
                            std::ptr::null(),
                            DstKind::Full,
                            Accum::Replace,
                            a_ptr,
                            1,
                            m as isize,
                            false,
                            std::ptr::null(),
                            0,
                            b_ptr,
                            1,
                            k as isize,
                            false,
                            alpha_ptr,
                            &mut stack,
                        );
                    }
                    let d = t0.elapsed();
                    black_box(c[0]);
                    d
                },
            );
            let mut worst = 0.0f64;
            for (got, want) in c.iter().zip(c_ref.iter()) {
                let d = finite_abs_diff(*got, *want);
                if d > worst {
                    worst = d;
                }
            }
            let residual = worst / scale;
            let passed = residual.is_finite() && residual <= tol;
            let samples_json = samples
                .iter()
                .map(|v| v.to_string())
                .collect::<Vec<_>>()
                .join(",");
            let residual_json = if residual.is_finite() {
                format!("{residual:.6e}")
            } else {
                "null".to_owned()
            };
            let row = format!(
                "{{\"primitive\":\"gemm\",\"dtype\":\"f64\",\"m\":{m},\"n\":{n},\"k\":{k},\"order\":\"f\",\"group\":{},\"candidate\":{},\"knob_value\":{},\"kernel\":{},\"width_requested\":1,\"width_effective\":1,\"layout_class\":\"col-major\",\"strides\":{{\"a\":[1,{m}],\"b\":[1,{k}],\"c\":[1,{m}]}},\"row_stride\":1,\"col_stride\":{m},\"isa\":{},\"rep\":{rep},\"residual\":{residual_json},\"passed\":{passed},\"samples_ns\":[{samples_json}]}}",
                json_str(group),
                json_str(cand_name),
                json_str(knob_value),
                json_str(kernel),
                json_str(&isa),
            );
            if let Err(e) = emit(&row) {
                eprintln!("probe_b1: {e}");
                return ExitCode::from(1);
            }
        }
    }
    ExitCode::SUCCESS
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn non_finite_difference_is_not_a_zero_residual() {
        let mut worst = 0.0f64;
        for (got, want) in [(f64::NAN, 1.0), (1.0, 1.0)] {
            let d = finite_abs_diff(got, want);
            if d > worst {
                worst = d;
            }
        }
        assert!(!worst.is_finite());
        assert!(!(worst <= 1.0e-10));
    }
}
