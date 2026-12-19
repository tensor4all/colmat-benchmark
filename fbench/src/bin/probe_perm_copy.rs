//! Standalone copy-pattern probe for strided-perm copy-cost constants (strided-rs#599).
//!
//! Measures three copy shapes, each on one thread, with a payload below and above 1 MiB:
//!   - `contiguous`: unit-stride copy of `n` 8-byte elements;
//!   - `one-element-run`: strided copy whose source stride makes every contiguous run exactly
//!     one element (`run_len_elements = 1`, source stride 2 elements by default);
//!   - `transpose`: 2-D transpose copy, source row-major row direction -> destination column
//!     stride, on a non-square matrix so it cannot collapse to a memcpy.
//!
//! Builds with plain `rustc` (no fbench/colmat dependencies). `scripts/probe_perm_copy.py`
//! compiles it, enforces the quiet-host guard, samples `scaling_cur_freq` per cell, and writes
//! the one-JSON-object-per-cell records. This binary writes one raw timing row and an affinity
//! sidecar per invocation.
//!
//! Usage:
//!   probe_perm_copy --pattern contiguous|one-element-run|transpose \
//!       --payload-bytes N --reps R [--prime-ms M] --out raw.jsonl --affinity-out affinity.txt
//!   probe_perm_copy --self-test

use std::env;
use std::fs::File;
use std::hint::black_box;
use std::io::{BufWriter, Write};
use std::path::{Path, PathBuf};
use std::time::{Duration, Instant};

const ELEMENT_BYTES: usize = std::mem::size_of::<u64>();

/// Unit-stride copy of `n` 8-byte elements.
#[no_mangle]
#[inline(never)]
pub unsafe extern "C" fn perm_copy_contiguous(dst: *mut u64, src: *const u64, n: usize) {
    std::ptr::copy_nonoverlapping(src, dst, n);
}

/// One-element-run copy: read `src[i * stride]` and write contiguous `dst[i]`.
/// `run_len_elements` is exactly 1 because `stride >= 2`.
#[no_mangle]
#[inline(never)]
pub unsafe extern "C" fn perm_copy_one_element_run(
    dst: *mut u64,
    src: *const u64,
    n: usize,
    stride: usize,
) {
    let mut i = 0usize;
    while i < n {
        *dst.add(i) = *src.add(i * stride);
        i += 1;
    }
}

/// 2-D transpose copy: source is row-major `rows x cols`; destination is row-major
/// `cols x rows` (the transposed matrix). The inner loop scans a source row contiguously
/// (`src[i * cols + j]`) and writes a destination column with stride `rows`
/// (`dst[j * rows + i]`); for a non-square matrix this cannot become memcpy.
#[no_mangle]
#[inline(never)]
pub unsafe extern "C" fn perm_copy_transpose(
    dst: *mut u64,
    src: *const u64,
    rows: usize,
    cols: usize,
) {
    let mut i = 0usize;
    while i < rows {
        let mut j = 0usize;
        while j < cols {
            *dst.add(j * rows + i) = *src.add(i * cols + j);
            j += 1;
        }
        i += 1;
    }
}

fn isa_string() -> String {
    let mut parts: Vec<&str> = vec![env::consts::ARCH];
    #[cfg(target_arch = "x86_64")]
    {
        if std::is_x86_feature_detected!("avx512f") {
            parts.push("avx512f");
        }
        if std::is_x86_feature_detected!("avx512bw") {
            parts.push("avx512bw");
        }
        if std::is_x86_feature_detected!("avx512vl") {
            parts.push("avx512vl");
        }
        if std::is_x86_feature_detected!("avx2") {
            parts.push("avx2");
        }
        if std::is_x86_feature_detected!("fma") {
            parts.push("fma");
        }
    }
    parts.join("+")
}

fn fill_pattern(v: &mut [u64], salt: u64) {
    for (i, x) in v.iter_mut().enumerate() {
        *x = salt
            .wrapping_mul(0x9e37_79b9_7f4a_7c15)
            .wrapping_add((i as u64).wrapping_mul(0xbf58_476d_1ce4_e5b9))
            .wrapping_add(1);
    }
}

fn checksum(v: &[u64]) -> u64 {
    use std::hash::{Hash, Hasher};
    let mut h = std::collections::hash_map::DefaultHasher::new();
    v.hash(&mut h);
    h.finish()
}

fn prime(prime_ms: u64) {
    if prime_ms == 0 {
        return;
    }
    let until = Instant::now() + Duration::from_millis(prime_ms);
    let mut x = 0x1234_5678_9abc_def0u64;
    while Instant::now() < until {
        for _ in 0..1024 {
            x = black_box(x.wrapping_mul(6364136223846793005).wrapping_add(1));
        }
    }
}

/// Choose a factorisation `rows * cols = n` with both >= 2, preferring non-square.
fn transpose_shape(n: usize) -> Result<(usize, usize), String> {
    if n < 4 {
        return Err(format!("transpose needs at least 4 elements, got {n}"));
    }
    let mut rows = (n as f64).sqrt() as usize;
    while rows > 1 && n % rows != 0 {
        rows -= 1;
    }
    if rows < 2 {
        return Ok((n, 1));
    }
    let mut cols = n / rows;
    if rows == cols && rows > 1 {
        let mut r = rows - 1;
        while r > 1 && n % r != 0 {
            r -= 1;
        }
        if r > 1 {
            rows = r;
            cols = n / r;
        }
    }
    Ok((rows, cols))
}

fn read_cpus_allowed_list() -> String {
    #[cfg(target_os = "linux")]
    {
        if let Ok(text) = std::fs::read_to_string("/proc/self/status") {
            for line in text.lines() {
                if let Some(rest) = line.strip_prefix("Cpus_allowed_list:") {
                    return rest.trim().to_owned();
                }
            }
        }
    }
    "unknown".to_owned()
}

fn write_affinity_file(path: &Path) -> Result<(), String> {
    let cpus = read_cpus_allowed_list();
    let mut fh = File::create(path)
        .map_err(|e| format!("cannot create affinity file {}: {e}", path.display()))?;
    writeln!(fh, "Cpus_allowed_list: {cpus}")
        .map_err(|e| format!("cannot write affinity file {}: {e}", path.display()))
}

fn js(s: &str) -> String {
    let mut out = String::with_capacity(s.len() + 2);
    out.push('"');
    for c in s.chars() {
        match c {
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

struct Args {
    pattern: String,
    payload_bytes: usize,
    reps: usize,
    prime_ms: u64,
    stride_elements: usize,
    out: Option<PathBuf>,
    affinity_out: Option<PathBuf>,
    self_test: bool,
}

fn parse_args() -> Result<Args, String> {
    let mut a = Args {
        pattern: String::new(),
        payload_bytes: 0,
        reps: 0,
        prime_ms: 0,
        stride_elements: 2,
        out: None,
        affinity_out: None,
        self_test: false,
    };
    let mut it = env::args().skip(1);
    while let Some(arg) = it.next() {
        let mut value = || {
            it.next()
                .ok_or_else(|| format!("missing value after {arg}"))
        };
        match arg.as_str() {
            "--pattern" => a.pattern = value()?,
            "--payload-bytes" => {
                a.payload_bytes = value()?
                    .parse()
                    .map_err(|_| "--payload-bytes must be an integer".to_owned())?
            }
            "--reps" => {
                a.reps = value()?
                    .parse()
                    .map_err(|_| "--reps must be an integer".to_owned())?
            }
            "--prime-ms" => {
                a.prime_ms = value()?
                    .parse()
                    .map_err(|_| "--prime-ms must be an integer".to_owned())?
            }
            "--one-element-stride-elements" => {
                a.stride_elements = value()?
                    .parse()
                    .map_err(|_| "--one-element-stride-elements must be an integer".to_owned())?
            }
            "--out" => a.out = Some(PathBuf::from(value()?)),
            "--affinity-out" => a.affinity_out = Some(PathBuf::from(value()?)),
            "--self-test" => a.self_test = true,
            other => return Err(format!("unknown argument {other:?}")),
        }
    }
    Ok(a)
}

fn self_test() -> Result<(), String> {
    // 1. contiguous
    let n = 37usize;
    let mut src = vec![0u64; n];
    fill_pattern(&mut src, 11);
    let mut dst = vec![0u64; n];
    unsafe { perm_copy_contiguous(dst.as_mut_ptr(), src.as_ptr(), n) };
    if dst != src {
        return Err("contiguous copy mismatch".to_owned());
    }

    // 2. one-element-run (stride 2, explicit run length 1)
    let n1 = 23usize;
    let stride = 2usize;
    let mut src1 = vec![0u64; n1 * stride];
    fill_pattern(&mut src1, 23);
    let mut dst1 = vec![0u64; n1];
    unsafe {
        perm_copy_one_element_run(dst1.as_mut_ptr(), src1.as_ptr(), n1, stride);
    }
    for i in 0..n1 {
        if dst1[i] != src1[i * stride] {
            return Err(format!("one-element-run mismatch at {i}"));
        }
    }
    if dst1 == src1[..n1] {
        // With stride 2 and this filler the first contiguous block differs from the strided one.
        return Err("one-element-run copied a contiguous block instead of stride 2".to_owned());
    }

    // 3. transpose on a non-square matrix: must be the transpose, not memcpy of the source.
    let (rows, cols) = (5usize, 7usize);
    let n2 = rows * cols;
    let mut src2 = vec![0u64; n2];
    fill_pattern(&mut src2, 31);
    let mut dst2 = vec![0u64; n2];
    unsafe { perm_copy_transpose(dst2.as_mut_ptr(), src2.as_ptr(), rows, cols) };
    for i in 0..rows {
        for j in 0..cols {
            if dst2[j * rows + i] != src2[i * cols + j] {
                return Err(format!("transpose mismatch at src[{i}][{j}]"));
            }
        }
    }
    if dst2 == src2 {
        return Err("transpose result equals source (would be a memcpy)".to_owned());
    }

    println!(
        "{{\"self_test\":true,\"ok\":true,\"contiguous\":{},\"one_element_run\":{},\"transpose\":{},\"run_len_elements\":1,\"transpose_dimensions\":[{},{}],\"transpose_memcpy_equivalent\":false}}",
        js("ok"),
        js("ok"),
        js("ok"),
        rows,
        cols
    );
    Ok(())
}

fn main() {
    let args = match parse_args() {
        Ok(a) => a,
        Err(e) => {
            eprintln!("probe_perm_copy: {e}");
            std::process::exit(2);
        }
    };
    if args.self_test {
        match self_test() {
            Ok(()) => return,
            Err(e) => {
                eprintln!("probe_perm_copy self-test failed: {e}");
                std::process::exit(1);
            }
        }
    }
    if args.pattern.is_empty()
        || args.payload_bytes == 0
        || args.reps == 0
        || args.out.is_none()
        || args.affinity_out.is_none()
    {
        eprintln!("probe_perm_copy: --pattern, --payload-bytes, --reps, --out and --affinity-out are required");
        std::process::exit(2);
    }
    if args.payload_bytes % ELEMENT_BYTES != 0 {
        eprintln!("probe_perm_copy: --payload-bytes must be a multiple of {ELEMENT_BYTES}");
        std::process::exit(2);
    }
    if let Err(e) = write_affinity_file(args.affinity_out.as_ref().unwrap()) {
        eprintln!("probe_perm_copy: {e}");
        std::process::exit(1);
    }

    let n = args.payload_bytes / ELEMENT_BYTES;
    let mut samples_ns: Vec<u64> = Vec::with_capacity(args.reps);
    let mut rows = 0usize;
    let mut cols = 0usize;
    let mut buffer_bytes = 0usize;
    let mut src_stride_elements = 1usize;
    let mut run_len_elements = 0usize;
    let mut checksum_value = 0u64;
    let mut correctness = false;

    match args.pattern.as_str() {
        "contiguous" => {
            buffer_bytes = 2 * args.payload_bytes;
            src_stride_elements = 1;
            run_len_elements = n;
            let mut src = vec![0u64; n];
            fill_pattern(&mut src, 101);
            let mut dst = vec![0u64; n];
            unsafe { perm_copy_contiguous(dst.as_mut_ptr(), src.as_ptr(), n) };
            correctness = dst == src;
            if !correctness {
                eprintln!("probe_perm_copy: contiguous correctness check failed");
                std::process::exit(1);
            }
            checksum_value = checksum(&dst);
            prime(args.prime_ms);
            for _ in 0..args.reps {
                let t0 = Instant::now();
                unsafe {
                    perm_copy_contiguous(
                        black_box(dst.as_mut_ptr()),
                        black_box(src.as_ptr()),
                        n,
                    );
                }
                let d = t0.elapsed();
                black_box(dst.as_ptr());
                samples_ns.push((d.as_nanos() as u64).max(1));
            }
        }
        "one-element-run" => {
            let stride = args.stride_elements;
            if stride < 2 {
                eprintln!("probe_perm_copy: one-element-run stride must be >= 2");
                std::process::exit(2);
            }
            src_stride_elements = stride;
            run_len_elements = 1;
            let mut src = vec![0u64; n * stride];
            fill_pattern(&mut src, 202);
            let mut dst = vec![0u64; n];
            unsafe {
                perm_copy_one_element_run(dst.as_mut_ptr(), src.as_ptr(), n, stride);
            }
            correctness = (0..n).all(|i| dst[i] == src[i * stride]);
            if !correctness {
                eprintln!("probe_perm_copy: one-element-run correctness check failed");
                std::process::exit(1);
            }
            buffer_bytes = (n * stride + n) * ELEMENT_BYTES;
            checksum_value = checksum(&dst);
            prime(args.prime_ms);
            for _ in 0..args.reps {
                let t0 = Instant::now();
                unsafe {
                    perm_copy_one_element_run(
                        black_box(dst.as_mut_ptr()),
                        black_box(src.as_ptr()),
                        n,
                        stride,
                    );
                }
                let d = t0.elapsed();
                black_box(dst.as_ptr());
                samples_ns.push((d.as_nanos() as u64).max(1));
            }
        }
        "transpose" => {
            let (r, c) = match transpose_shape(n) {
                Ok(x) => x,
                Err(e) => {
                    eprintln!("probe_perm_copy: {e}");
                    std::process::exit(2);
                }
            };
            rows = r;
            cols = c;
            buffer_bytes = 2 * args.payload_bytes;
            src_stride_elements = 1;
            run_len_elements = cols;
            let mut src = vec![0u64; n];
            fill_pattern(&mut src, 303);
            let mut dst = vec![0u64; n];
            unsafe { perm_copy_transpose(dst.as_mut_ptr(), src.as_ptr(), rows, cols) };
            correctness = (0..rows).all(|i| {
                (0..cols).all(|j| dst[j * rows + i] == src[i * cols + j])
            });
            if !correctness {
                eprintln!("probe_perm_copy: transpose correctness check failed");
                std::process::exit(1);
            }
            if rows != cols && dst == src {
                eprintln!("probe_perm_copy: transpose result equals source (memcpy)");
                std::process::exit(1);
            }
            checksum_value = checksum(&dst);
            prime(args.prime_ms);
            for _ in 0..args.reps {
                let t0 = Instant::now();
                unsafe {
                    perm_copy_transpose(
                        black_box(dst.as_mut_ptr()),
                        black_box(src.as_ptr()),
                        rows,
                        cols,
                    );
                }
                let d = t0.elapsed();
                black_box(dst.as_ptr());
                samples_ns.push((d.as_nanos() as u64).max(1));
            }
        }
        other => {
            eprintln!("probe_perm_copy: unknown pattern {other:?}");
            std::process::exit(2);
        }
    }

    let line = format!(
        "{{\"pattern\":{},\"payload_bytes\":{},\"element_bytes\":{},\"elements\":{},\"buffer_bytes\":{},\"reps\":{},\"run_len_elements\":{},\"src_stride_elements\":{},\"rows\":{},\"cols\":{},\"samples_ns\":[{}],\"correctness\":{},\"checksum\":\"{:016x}\",\"isa\":{}}}\n",
        js(&args.pattern),
        args.payload_bytes,
        ELEMENT_BYTES,
        n,
        buffer_bytes,
        args.reps,
        run_len_elements,
        src_stride_elements,
        rows,
        cols,
        samples_ns
            .iter()
            .map(|v| v.to_string())
            .collect::<Vec<_>>()
            .join(","),
        correctness,
        checksum_value,
        js(&isa_string()),
    );
    let out_path = args.out.as_ref().unwrap();
    let f = match File::create(out_path) {
        Ok(f) => f,
        Err(e) => {
            eprintln!("probe_perm_copy: cannot create {}: {e}", out_path.display());
            std::process::exit(1);
        }
    };
    let mut w = BufWriter::new(f);
    if let Err(e) = w.write_all(line.as_bytes()).and_then(|_| w.flush()) {
        eprintln!("probe_perm_copy: write failed: {e}");
        std::process::exit(1);
    }
}
