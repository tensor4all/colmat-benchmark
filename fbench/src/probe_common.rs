//! Shared utilities for `colmat-probe/1` measurement and counting binaries in `fbench`.
//!
//! Included via `#[path = "../probe_common.rs"] mod probe_common;` by the `probe_*` binaries
//! so `fbench/src/main.rs` and `fbench/src/bin/tune_gemm.rs` stay completely untouched.

#![allow(dead_code)]

use colmat::dyn_stack::{MemBuffer, MemStack, StackReq};
use num_complex::Complex64;
use std::fs::File;
use std::hint::black_box;
use std::io::Write;
use std::mem::MaybeUninit;
use std::path::Path;
use std::time::{Duration, Instant};

/// Escape a string as a JSON string literal.
pub fn js(s: &str) -> String {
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

/// Detect the runtime ISA string for `colmat-probe/1` `isa` field.
pub fn detect_isa() -> String {
    #[allow(unused_mut)]
    let mut parts: Vec<&str> = vec![std::env::consts::ARCH];
    #[cfg(target_arch = "x86_64")]
    {
        if std::arch::is_x86_feature_detected!("avx512f") {
            parts.push("avx512f");
        }
        if std::arch::is_x86_feature_detected!("avx2") {
            parts.push("avx2");
        }
        if std::arch::is_x86_feature_detected!("fma") {
            parts.push("fma");
        }
    }
    #[cfg(target_arch = "aarch64")]
    {
        parts.push("neon");
    }
    parts.join("+")
}

/// Read x86_64 `XINUSE` via `XGETBV(ECX=1)` if supported by the CPU and OS, else `None`.
///
/// Checks CPUID leaf `0x1` ECX bit 27 (`OSXSAVE`) and leaf `0xD` subleaf `1` EAX bit 2
/// (`XGETBV with ECX=1`) before executing `xgetbv(1)` so this never faults on CPUs without it.
/// Bit 2 of `XINUSE` is YMM upper-128 state; bits 5..=7 are opmask/ZMM_Hi256/Hi16_ZMM state.
#[inline(never)]
pub fn read_xinuse() -> Option<u64> {
    #[cfg(target_arch = "x86_64")]
    {
        use core::arch::x86_64::{__cpuid, __cpuid_count, _xgetbv};
        let leaf1 = __cpuid(1);
        let osxsave = (leaf1.ecx & (1 << 27)) != 0;
        if !osxsave {
            return None;
        }
        let max_leaf = __cpuid(0).eax;
        if max_leaf < 0xD {
            return None;
        }
        let xsave_ext = __cpuid_count(0xD, 1);
        let has_xgetbv1 = (xsave_ext.eax & (1 << 2)) != 0;
        if !has_xgetbv1 {
            return None;
        }
        // SAFETY: OSXSAVE and CPUID.0Dh:1.EAX[2] (XGETBV with ECX=1) are verified above.
        Some(unsafe { _xgetbv(1) })
    }
    #[cfg(not(target_arch = "x86_64"))]
    {
        None
    }
}

/// True when `XINUSE` indicates dirty AVX/AVX-512 upper vector state (YMM/ZMM/opmask bits set).
/// Bits: 2 = YMM_Hi128, 5 = opmask (k0-k7), 6 = ZMM_Hi256, 7 = Hi16_ZMM.
pub fn xinuse_upper_dirty(xinuse: u64) -> bool {
    const UPPER_MASK: u64 = (1 << 2) | (1 << 5) | (1 << 6) | (1 << 7);
    (xinuse & UPPER_MASK) != 0
}

/// Read `Cpus_allowed_list` from `/proc/self/status` on Linux.
pub fn read_cpus_allowed_list() -> String {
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

/// Write an affinity sidecar file matching `fbench` / `tune_gemm` conventions.
pub fn write_affinity_file(path: &Path) -> Result<(), String> {
    let placement = std::env::var("FBENCH_PLACEMENT")
        .or_else(|_| std::env::var("PINNED_PLACEMENT"))
        .unwrap_or_else(|_| "unknown".to_owned());
    let cpus = read_cpus_allowed_list();
    let mut fh = File::create(path)
        .map_err(|e| format!("failed to create affinity file {}: {e}", path.display()))?;
    writeln!(fh, "placement: {placement}")
        .and_then(|_| writeln!(fh, "Cpus_allowed_list: {cpus}"))
        .map_err(|e| format!("failed to write affinity file {}: {e}", path.display()))
}

/// Time-based priming spin, identical across every candidate and arm.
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
    while (samples.len() < min_n || elapsed < budget) && samples.len() < max_n {
        let d = f();
        elapsed += d;
        // Clamp 0ns timer ticks to 1ns only if clock granularity returned 0,
        // keeping strictly positive durations for timing schema invariants.
        let ns = (d.as_nanos() as u64).max(1);
        samples.push(ns);
    }
    samples
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Order {
    F,
    C,
}

impl Order {
    pub fn parse(text: &str) -> Result<Self, String> {
        match text.trim().to_ascii_lowercase().as_str() {
            "f" | "col" | "col-major" => Ok(Order::F),
            "c" | "row" | "row-major" => Ok(Order::C),
            other => Err(format!("invalid order {other:?}; expected 'f' or 'c'")),
        }
    }

    pub fn label(self) -> &'static str {
        match self {
            Order::F => "f",
            Order::C => "c",
        }
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct MatrixLayout {
    pub rows: usize,
    pub cols: usize,
    pub row_stride: isize,
    pub col_stride: isize,
    pub len: usize,
}

impl MatrixLayout {
    pub fn new(rows: usize, cols: usize, order: Order, ld_pad: usize) -> Self {
        match order {
            Order::F => {
                let ld = rows + ld_pad;
                Self {
                    rows,
                    cols,
                    row_stride: 1,
                    col_stride: ld as isize,
                    len: ld * cols,
                }
            }
            Order::C => {
                let ld = cols + ld_pad;
                Self {
                    rows,
                    cols,
                    row_stride: ld as isize,
                    col_stride: 1,
                    len: rows * ld,
                }
            }
        }
    }

    #[inline]
    pub fn offset(self, i: usize, j: usize) -> usize {
        (i as isize * self.row_stride + j as isize * self.col_stride) as usize
    }
}

/// Deterministic hash in `[-1, 1]` matching `driver-bench/common.rs`.
pub fn hash_entry(i: usize, j: usize, salt: u64) -> f64 {
    let mut x = (i as u64).wrapping_mul(0x9e37_79b9_7f4a_7c15)
        ^ (j as u64).wrapping_mul(0xc2b2_ae3d_27d4_eb4f)
        ^ salt.wrapping_mul(0x1656_67b1_9e37_79f9);
    x ^= x >> 29;
    x = x.wrapping_mul(0xbf58_476d_1ce4_e5b9);
    x ^= x >> 32;
    ((x % 2001) as f64 - 1000.0) / 1000.0
}

pub fn fill_f64(layout: MatrixLayout, salt: u64) -> Vec<f64> {
    let mut buf = vec![0.0_f64; layout.len];
    for j in 0..layout.cols {
        for i in 0..layout.rows {
            buf[layout.offset(i, j)] = hash_entry(i, j, salt);
        }
    }
    buf
}

pub fn fill_c64(layout: MatrixLayout, salt: u64) -> Vec<Complex64> {
    let mut buf = vec![Complex64::new(0.0, 0.0); layout.len];
    for j in 0..layout.cols {
        for i in 0..layout.rows {
            buf[layout.offset(i, j)] = Complex64::new(
                hash_entry(i, j, salt),
                hash_entry(i, j, salt.wrapping_add(1)),
            );
        }
    }
    buf
}

/// Build a diagonally dominant symmetric positive-definite `f64` matrix (`diag = n + 1`).
pub fn build_spd_f64(layout: MatrixLayout) -> Vec<f64> {
    assert_eq!(layout.rows, layout.cols);
    let n = layout.rows;
    let mut buf = vec![0.0_f64; layout.len];
    for j in 0..n {
        for i in 0..n {
            let val = if i == j {
                n as f64 + 1.0
            } else if i > j {
                hash_entry(i, j, 3)
            } else {
                hash_entry(j, i, 3)
            };
            buf[layout.offset(i, j)] = val;
        }
    }
    buf
}

/// Build a diagonally dominant Hermitian positive-definite `c64` matrix (`diag = n + 1`).
pub fn build_spd_c64(layout: MatrixLayout) -> Vec<Complex64> {
    assert_eq!(layout.rows, layout.cols);
    let n = layout.rows;
    let mut buf = vec![Complex64::new(0.0, 0.0); layout.len];
    for j in 0..n {
        for i in 0..n {
            let val = if i == j {
                Complex64::new(n as f64 + 1.0, 0.0)
            } else if i > j {
                Complex64::new(hash_entry(i, j, 3), hash_entry(i, j, 4))
            } else {
                Complex64::new(hash_entry(j, i, 3), -hash_entry(j, i, 4))
            };
            buf[layout.offset(i, j)] = val;
        }
    }
    buf
}

/// Build a well-conditioned lower-triangular `f64` matrix (`diag = n + 1`, upper = 0).
pub fn build_lower_tri_f64(layout: MatrixLayout) -> Vec<f64> {
    assert_eq!(layout.rows, layout.cols);
    let n = layout.rows;
    let mut buf = vec![0.0_f64; layout.len];
    for j in 0..n {
        for i in j..n {
            let val = if i == j {
                n as f64 + 1.0
            } else {
                hash_entry(i, j, 7)
            };
            buf[layout.offset(i, j)] = val;
        }
    }
    buf
}

/// Build a well-conditioned lower-triangular `c64` matrix (`diag = n + 1`, upper = 0).
pub fn build_lower_tri_c64(layout: MatrixLayout) -> Vec<Complex64> {
    assert_eq!(layout.rows, layout.cols);
    let n = layout.rows;
    let mut buf = vec![Complex64::new(0.0, 0.0); layout.len];
    for j in 0..n {
        for i in j..n {
            let val = if i == j {
                Complex64::new(n as f64 + 1.0, 0.0)
            } else {
                Complex64::new(hash_entry(i, j, 7), hash_entry(i, j, 8))
            };
            buf[layout.offset(i, j)] = val;
        }
    }
    buf
}

/// Reference `f64` GEMM (`C = A * B`).
pub fn reference_gemm_f64(
    m: usize,
    n: usize,
    k: usize,
    a: &[f64],
    la: MatrixLayout,
    b: &[f64],
    lb: MatrixLayout,
    lc: MatrixLayout,
) -> Vec<f64> {
    let mut c = vec![0.0_f64; lc.len];
    for j in 0..n {
        for p in 0..k {
            let b_pj = b[lb.offset(p, j)];
            for i in 0..m {
                c[lc.offset(i, j)] += a[la.offset(i, p)] * b_pj;
            }
        }
    }
    c
}

/// Compare `c` against `c_ref`: returns `(passed, residual)` where
/// `residual = max|c - c_ref| / max(frob(c_ref), 1.0)` and `passed = residual <= tol * max(m, n, k)`.
pub fn check_gemm_f64(
    m: usize,
    n: usize,
    k: usize,
    c: &[f64],
    c_ref: &[f64],
    lc: MatrixLayout,
    tol: f64,
) -> (bool, f64) {
    let mut norm_sq = 0.0_f64;
    let mut max_diff = 0.0_f64;
    for j in 0..n {
        for i in 0..m {
            let idx = lc.offset(i, j);
            let got = c[idx];
            let want = c_ref[idx];
            if !got.is_finite() || !want.is_finite() {
                return (false, f64::INFINITY);
            }
            max_diff = max_diff.max((got - want).abs());
            norm_sq += want * want;
        }
    }
    let scale = norm_sq.sqrt().max(1.0);
    let residual = max_diff / scale;
    let limit = tol * m.max(n).max(k).max(1) as f64;
    (residual.is_finite() && residual <= limit, residual)
}

/// Reference `c64` GEMM (`C = A * B`).
pub fn reference_gemm_c64(
    m: usize,
    n: usize,
    k: usize,
    a: &[Complex64],
    la: MatrixLayout,
    b: &[Complex64],
    lb: MatrixLayout,
    lc: MatrixLayout,
) -> Vec<Complex64> {
    let mut c = vec![Complex64::new(0.0, 0.0); lc.len];
    for j in 0..n {
        for p in 0..k {
            let b_pj = b[lb.offset(p, j)];
            for i in 0..m {
                c[lc.offset(i, j)] += a[la.offset(i, p)] * b_pj;
            }
        }
    }
    c
}

pub fn check_gemm_c64(
    m: usize,
    n: usize,
    k: usize,
    c: &[Complex64],
    c_ref: &[Complex64],
    lc: MatrixLayout,
    tol: f64,
) -> (bool, f64) {
    let mut norm_sq = 0.0_f64;
    let mut max_diff = 0.0_f64;
    for j in 0..n {
        for i in 0..m {
            let idx = lc.offset(i, j);
            let got = c[idx];
            let want = c_ref[idx];
            if !got.re.is_finite()
                || !got.im.is_finite()
                || !want.re.is_finite()
                || !want.im.is_finite()
            {
                return (false, f64::INFINITY);
            }
            max_diff = max_diff.max((got - want).norm());
            norm_sq += want.norm_sqr();
        }
    }
    let scale = norm_sq.sqrt().max(1.0);
    let residual = max_diff / scale;
    let limit = tol * m.max(n).max(k).max(1) as f64;
    (residual.is_finite() && residual <= limit, residual)
}

/// Check `L * X = B` for lower-triangular `L` (`m x m`) and `X, B` (`m x n`).
/// Returns `(passed, residual)` where `residual = max|L*X - B| / max(frob(B), 1.0)`.
pub fn check_trsm_f64(
    m: usize,
    n: usize,
    l: &[f64],
    ll: MatrixLayout,
    x: &[f64],
    b_orig: &[f64],
    lx: MatrixLayout,
    tol: f64,
) -> (bool, f64) {
    let mut norm_sq = 0.0_f64;
    let mut max_diff = 0.0_f64;
    for j in 0..n {
        for i in 0..m {
            let mut sum = 0.0_f64;
            for p in 0..=i {
                sum += l[ll.offset(i, p)] * x[lx.offset(p, j)];
            }
            let want = b_orig[lx.offset(i, j)];
            if !sum.is_finite() || !want.is_finite() {
                return (false, f64::INFINITY);
            }
            max_diff = max_diff.max((sum - want).abs());
            norm_sq += want * want;
        }
    }
    let scale = norm_sq.sqrt().max(1.0);
    let residual = max_diff / scale;
    let limit = tol * m.max(n).max(1) as f64;
    (residual.is_finite() && residual <= limit, residual)
}

pub fn check_trsm_c64(
    m: usize,
    n: usize,
    l: &[Complex64],
    ll: MatrixLayout,
    x: &[Complex64],
    b_orig: &[Complex64],
    lx: MatrixLayout,
    tol: f64,
) -> (bool, f64) {
    let mut norm_sq = 0.0_f64;
    let mut max_diff = 0.0_f64;
    for j in 0..n {
        for i in 0..m {
            let mut sum = Complex64::new(0.0, 0.0);
            for p in 0..=i {
                sum += l[ll.offset(i, p)] * x[lx.offset(p, j)];
            }
            let want = b_orig[lx.offset(i, j)];
            if !sum.re.is_finite()
                || !sum.im.is_finite()
                || !want.re.is_finite()
                || !want.im.is_finite()
            {
                return (false, f64::INFINITY);
            }
            max_diff = max_diff.max((sum - want).norm());
            norm_sq += want.norm_sqr();
        }
    }
    let scale = norm_sq.sqrt().max(1.0);
    let residual = max_diff / scale;
    let limit = tol * m.max(n).max(1) as f64;
    (residual.is_finite() && residual <= limit, residual)
}

type C = (f64, f64);

fn cadd(a: C, b: C) -> C {
    (a.0 + b.0, a.1 + b.1)
}
fn cmul(a: C, b: C) -> C {
    (a.0 * b.0 - a.1 * b.1, a.0 * b.1 + a.1 * b.0)
}
fn cconj(a: C) -> C {
    (a.0, -a.1)
}
fn cabs(a: C) -> f64 {
    a.0.hypot(a.1)
}

fn check_vec(n: usize, complex: bool) -> Vec<C> {
    (0..n)
        .map(|i| (hash_entry(i, 0, 5), if complex { hash_entry(i, 0, 6) } else { 0.0 }))
        .collect()
}

fn scaled_driver_residual(
    v: &[C],
    n: usize,
    a: &dyn Fn(usize, usize) -> C,
    x: &[C],
    eps: f64,
) -> f64 {
    let norm_a = (0..n)
        .map(|i| (0..n).map(|j| cabs(a(i, j))).sum::<f64>())
        .fold(0.0_f64, f64::max);
    let norm_x = x.iter().map(|&val| cabs(val)).fold(0.0_f64, f64::max);
    let norm_v = v.iter().map(|&val| cabs(val)).fold(0.0_f64, f64::max);
    let denom = n.max(1) as f64 * norm_a * norm_x * eps;
    if denom == 0.0 || !norm_v.is_finite() {
        f64::INFINITY
    } else {
        norm_v / denom
    }
}

/// Driver residual for `A = L * L^H` matching `driver-bench/common.rs`.
pub fn llt_residual(
    n: usize,
    a: &dyn Fn(usize, usize) -> C,
    f: &dyn Fn(usize, usize) -> C,
    complex: bool,
) -> f64 {
    let x = check_vec(n, complex);
    let y: Vec<C> = (0..n)
        .map(|i| {
            (i..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(cconj(f(j, i)), x[j])))
        })
        .collect();
    let v: Vec<C> = (0..n)
        .map(|i| {
            let ly = (0..=i).fold((0.0, 0.0), |s, j| cadd(s, cmul(f(i, j), y[j])));
            let ax = (0..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(a(i, j), x[j])));
            (ax.0 - ly.0, ax.1 - ly.1)
        })
        .collect();
    scaled_driver_residual(&v, n, a, &x, f64::EPSILON)
}

/// Driver residual for `P * A = L * U` matching `driver-bench/common.rs`.
pub fn lu_residual(
    n: usize,
    a: &dyn Fn(usize, usize) -> C,
    f: &dyn Fn(usize, usize) -> C,
    perm: &[usize],
    complex: bool,
) -> f64 {
    let x = check_vec(n, complex);
    let y: Vec<C> = (0..n)
        .map(|i| (i..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(f(i, j), x[j]))))
        .collect();
    let v: Vec<C> = (0..n)
        .map(|i| {
            let ly = (0..i).fold(y[i], |s, j| cadd(s, cmul(f(i, j), y[j])));
            let pa = (0..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(a(perm[i], j), x[j])));
            (pa.0 - ly.0, pa.1 - ly.1)
        })
        .collect();
    scaled_driver_residual(&v, n, a, &x, f64::EPSILON)
}

/// Measure `(scratch_bytes, scratch_high_water_bytes)` for a `MemStack`-consuming call using
/// complementary sentinel fills (`0xA5` and `0x5A`) so even zero-written bytes are detected.
pub fn measure_scratch_high_water(
    req: StackReq,
    mut run: impl FnMut(&mut MemStack),
) -> (usize, usize) {
    let size = req.size_bytes();
    if size == 0 {
        let mut empty: [MaybeUninit<u8>; 0] = [];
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
