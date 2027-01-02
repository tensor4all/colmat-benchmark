// p454.6 colmat-rs#530 probe: tridiagonal reduction (tridiag_in_place) and
// self-adjoint eigendecomposition (self_adjoint_evd), f64/c64, 1/4/8/16T,
// with the per-row residual named in the PR:
//   max |A V - V diag(w)| / (eps * n * max |A|)  for evd
//   max |A Q - Q T|      / (eps * n * max |A|)  for tridiag (T the tridiagonal
//                                                factor, Q from the stored
//                                                Householder sequence)
// Records host, host nproc, allowed CPUs, MHz, scratch size, timing samples and
// the residual in one JSONL line per invocation.

use std::env;
use std::hint::black_box;
use std::time::{Duration, Instant};

use colmat::diag::Diag;
use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::evd::{
    self_adjoint_evd, self_adjoint_evd_scratch, tridiag, ComputeEigenvectors, SelfAdjointEvdParams,
};
use colmat::traits::ComplexField;
use colmat::{Accum, Auto, Mat, MatMut, MatRef, Par, ParShape, Spec};
use num_complex::Complex64;

trait PScalar: ComplexField + Copy + Send + Sync + 'static {
    const NAME: &'static str;
    fn s_zero() -> Self;
    fn s_one() -> Self;
    fn s_from_f64(x: f64) -> Self;
    fn s_from_parts(re: f64, im: f64) -> Self;
    fn s_abs(self) -> f64;
    fn s_conj(self) -> Self;
    fn s_add(self, other: Self) -> Self;
    fn s_sub(self, other: Self) -> Self;
    fn s_mul(self, other: Self) -> Self;
}

impl PScalar for f64 {
    const NAME: &'static str = "f64";
    fn s_zero() -> Self {
        0.0
    }
    fn s_one() -> Self {
        1.0
    }
    fn s_from_f64(x: f64) -> Self {
        x
    }
    fn s_from_parts(re: f64, _im: f64) -> Self {
        re
    }
    fn s_abs(self) -> f64 {
        self.abs()
    }
    fn s_conj(self) -> Self {
        self
    }
    fn s_add(self, other: Self) -> Self {
        self + other
    }
    fn s_sub(self, other: Self) -> Self {
        self - other
    }
    fn s_mul(self, other: Self) -> Self {
        self * other
    }
}

impl PScalar for Complex64 {
    const NAME: &'static str = "c64";
    fn s_zero() -> Self {
        Complex64::new(0.0, 0.0)
    }
    fn s_one() -> Self {
        Complex64::new(1.0, 0.0)
    }
    fn s_from_f64(x: f64) -> Self {
        Complex64::new(x, 0.0)
    }
    fn s_from_parts(re: f64, im: f64) -> Self {
        Complex64::new(re, im)
    }
    fn s_abs(self) -> f64 {
        self.norm()
    }
    fn s_conj(self) -> Self {
        self.conj()
    }
    fn s_add(self, other: Self) -> Self {
        self + other
    }
    fn s_sub(self, other: Self) -> Self {
        self - other
    }
    fn s_mul(self, other: Self) -> Self {
        self * other
    }
}

fn unit_hash(seed: u64) -> f64 {
    let mut x = seed.wrapping_mul(0x9E37_79B9_7F4A_7C15) | 1;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    (x >> 11) as f64 / ((1u64 << 53) as f64)
}

fn val_re(i: usize, j: usize, salt: u64) -> f64 {
    2.0 * unit_hash((i as u64) * 0x100000001B3 ^ (j as u64) * 0x9E3779B1 ^ salt) - 1.0
}

fn hermitian<T: PScalar>(n: usize, salt: u64) -> Mat<T> {
    let half = T::s_from_f64(0.5);
    Mat::<T>::from_fn(n, n, |i, j| {
        let a = T::s_from_parts(
            val_re(i, j, salt),
            if T::NAME == "c64" { val_re(i, j, salt ^ 0xA5A5) } else { 0.0 },
        );
        let b = T::s_from_parts(
            val_re(j, i, salt),
            if T::NAME == "c64" { val_re(j, i, salt ^ 0xA5A5) } else { 0.0 },
        );
        T::s_mul(T::s_add(a, b.s_conj()), half)
    })
}

fn max_abs<T: PScalar>(a: &Mat<T>, n: usize) -> f64 {
    let mut m = 0.0f64;
    for j in 0..n {
        for i in 0..n {
            let v = a[(i, j)].s_abs();
            if v.is_nan() || v > m {
                m = v;
            }
        }
    }
    m
}

fn parse_cpu_list(s: &str) -> Vec<usize> {
    let mut out = Vec::new();
    for part in s.trim().split(',') {
        if part.is_empty() {
            continue;
        }
        if let Some((a, b)) = part.split_once('-') {
            if let (Ok(a), Ok(b)) = (a.trim().parse::<usize>(), b.trim().parse::<usize>()) {
                out.extend(a..=b);
            }
        } else if let Ok(v) = part.trim().parse::<usize>() {
            out.push(v);
        }
    }
    out.sort_unstable();
    out.dedup();
    out
}

fn format_cpu_list(cpus: &[usize]) -> String {
    let mut out: Vec<String> = Vec::new();
    let mut i = 0;
    while i < cpus.len() {
        let mut j = i;
        while j + 1 < cpus.len() && cpus[j + 1] == cpus[j] + 1 {
            j += 1;
        }
        out.push(if j > i {
            format!("{}-{}", cpus[i], cpus[j])
        } else {
            cpus[i].to_string()
        });
        i = j + 1;
    }
    out.join(",")
}

fn allowed_cpus() -> Vec<usize> {
    let status = std::fs::read_to_string("/proc/self/status").unwrap_or_default();
    for line in status.lines() {
        if let Some(rest) = line.strip_prefix("Cpus_allowed_list:") {
            return parse_cpu_list(rest);
        }
    }
    Vec::new()
}

fn host_nproc() -> usize {
    let txt = std::fs::read_to_string("/proc/cpuinfo").unwrap_or_default();
    txt.lines().filter(|l| l.starts_with("processor")).count()
}

fn mhz_stats(allowed: &[usize]) -> (f64, f64, f64) {
    let txt = std::fs::read_to_string("/proc/cpuinfo").unwrap_or_default();
    let mut cur: Option<usize> = None;
    let mut vals: Vec<f64> = Vec::new();
    for line in txt.lines() {
        if let Some(rest) = line.strip_prefix("processor") {
            if let Some((_, v)) = rest.split_once(':') {
                cur = v.trim().parse::<usize>().ok();
            }
        } else if let Some(rest) = line.strip_prefix("cpu MHz") {
            if let Some((_, v)) = rest.split_once(':') {
                if let Ok(mhz) = v.trim().parse::<f64>() {
                    if let Some(c) = cur {
                        if allowed.is_empty() || allowed.contains(&c) {
                            vals.push(mhz);
                        }
                    }
                }
            }
        }
    }
    if vals.is_empty() {
        return (0.0, 0.0, 0.0);
    }
    vals.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let min = vals[0];
    let max = vals[vals.len() - 1];
    let med = if vals.len() % 2 == 1 {
        vals[vals.len() / 2]
    } else {
        (vals[vals.len() / 2 - 1] + vals[vals.len() / 2]) / 2.0
    };
    (med, min, max)
}

fn detect_isa() -> String {
    let mut parts = vec![std::env::consts::ARCH];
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
    parts.join("+")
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

#[derive(Clone, Copy)]
struct Stats {
    median_ns: f64,
    min_ns: u64,
    max_ns: u64,
    samples_ns: [u64; 64],
    samples_len: usize,
}

fn run_op<T: PScalar>(
    op: &str,
    n: usize,
    threads: usize,
    reps: usize,
    prime_ms: u64,
) -> (Stats, f64, f64, f64, usize) {
    let a0 = hermitian::<T>(n, 0x530);
    let mut a = a0.clone();
    let max_a = max_abs(&a0, n);
    let eps = f64::EPSILON;
    let par_shape = if threads <= 1 {
        ParShape::Seq
    } else {
        ParShape::team(threads)
    };
    let bs = colmat::linalg::qr::no_pivoting::factor::recommended_block_size::<T>(n, n);

    let mut s = Diag::<T>::zeros(n);
    let mut u = Mat::<T>::zeros(n, n);
    let mut h = Mat::<T>::zeros(bs, n.saturating_sub(1));

    let (req, scratch_bytes) = if op == "tridiag" {
        let r = tridiag::tridiag_in_place_scratch::<T>(n, par_shape, Default::default());
        let b = r.size_bytes();
        (r, b)
    } else {
        let r = self_adjoint_evd_scratch::<T>(
            n,
            ComputeEigenvectors::Yes,
            par_shape,
            Default::default(),
        );
        let b = r.size_bytes();
        (r, b)
    };
    let mut mem = MemBuffer::new(req);
    // Scratch for the tridiagonal residual's Q formation.
    let apply_req = colmat::linalg::householder::apply_block_householder_sequence_on_the_left_in_place_scratch::<T>(
        n.saturating_sub(1),
        bs,
        n,
    );
    let mut apply_mem = MemBuffer::new(apply_req);

    let mut samples: Vec<u64> = Vec::with_capacity(reps);
    let mut residual_abs = 0.0f64;
    let mut residual = 0.0f64;

    colmat::team::with_team(threads, |mut par: Par<'_>| {
        let mut call = |a: &mut Mat<T>, par: Par<'_>| {
            if op == "tridiag" {
                tridiag::tridiag_in_place(
                    a.as_mut(),
                    h.as_mut(),
                    par,
                    MemStack::new(&mut mem),
                    Default::default(),
                );
            } else {
                self_adjoint_evd(
                    a0.as_ref(),
                    s.as_mut(),
                    Some(u.as_mut()),
                    par,
                    MemStack::new(&mut mem),
                    Default::default(),
                )
                .unwrap();
            }
            black_box(if op == "tridiag" { a[(0, 0)].s_abs() } else { s[0].s_abs() });
        };

        // Prime.
        let until = Instant::now() + Duration::from_millis(prime_ms);
        while Instant::now() < until {
            if op == "tridiag" {
                a.copy_from(a0.as_ref());
            }
            call(&mut a, par.reborrow());
        }

        // Timed reps.
        for _ in 0..reps {
            if op == "tridiag" {
                a.copy_from(a0.as_ref());
            }
            let t0 = Instant::now();
            call(&mut a, par.reborrow());
            let d = t0.elapsed();
            samples.push(d.as_nanos() as u64);
        }

        // Residual (outside the clock).
        if op == "tridiag" {
            let diag: Vec<T> = (0..n).map(|i| a[(i, i)]).collect();
            let sub: Vec<T> = (0..n.saturating_sub(1)).map(|i| a[(i + 1, i)]).collect();
            let mut q = Mat::<T>::zeros(n, n);
            for i in 0..n {
                q[(i, i)] = T::s_one();
            }
            if n > 1 {
                colmat::linalg::householder::apply_block_householder_sequence_on_the_left_in_place_with_conj(
                    a.as_ref().submatrix(1, 0, n - 1, n - 1),
                    h.as_ref(),
                    colmat::Conj::No,
                    q.as_mut().subrows_mut(1, n - 1),
                    par.reborrow(),
                    MemStack::new(&mut apply_mem),
                );
            }
            let mut aq = Mat::<T>::zeros(n, n);
            colmat::linalg::matmul::matmul(
                aq.as_mut(),
                Accum::Replace,
                a0.as_ref(),
                q.as_ref(),
                T::s_one(),
                par.reborrow(),
            );
            let mut max_diff = 0.0f64;
            for j in 0..n {
                for i in 0..n {
                    let mut qt = T::s_mul(q[(i, j)], diag[j]);
                    if j > 0 {
                        qt = T::s_add(qt, T::s_mul(q[(i, j - 1)], sub[j - 1].s_conj()));
                    }
                    if j + 1 < n {
                        qt = T::s_add(qt, T::s_mul(q[(i, j + 1)], sub[j]));
                    }
                    let d = aq[(i, j)].s_sub(qt).s_abs();
                    if d.is_nan() || d > max_diff {
                        max_diff = d;
                    }
                }
            }
            residual_abs = max_diff;
            residual = if max_a > 0.0 {
                max_diff / (eps * (n as f64) * max_a)
            } else {
                max_diff
            };
        } else {
            let mut au = Mat::<T>::zeros(n, n);
            colmat::linalg::matmul::matmul(
                au.as_mut(),
                Accum::Replace,
                a0.as_ref(),
                u.as_ref(),
                T::s_one(),
                par.reborrow(),
            );
            let mut max_diff = 0.0f64;
            for j in 0..n {
                let sj = s[j];
                for i in 0..n {
                    let d = au[(i, j)].s_sub(T::s_mul(u[(i, j)], sj)).s_abs();
                    if d.is_nan() || d > max_diff {
                        max_diff = d;
                    }
                }
            }
            residual_abs = max_diff;
            residual = if max_a > 0.0 {
                max_diff / (eps * (n as f64) * max_a)
            } else {
                max_diff
            };
        }
    });

    samples.sort_unstable();
    let median_ns = if samples.len() % 2 == 1 {
        samples[samples.len() / 2] as f64
    } else {
        (samples[samples.len() / 2 - 1] as f64 + samples[samples.len() / 2] as f64) / 2.0
    };
    let mut arr = [0u64; 64];
    let len = samples.len().min(64);
    arr[..len].copy_from_slice(&samples[..len]);
    let stats = Stats {
        median_ns,
        min_ns: *samples.first().unwrap_or(&0),
        max_ns: *samples.last().unwrap_or(&0),
        samples_ns: arr,
        samples_len: len,
    };
    (stats, residual, residual_abs, max_a, scratch_bytes)
}

fn main() {
    let mut args = env::args().skip(1);
    let mut op = String::new();
    let mut dtype = String::new();
    let mut n = 0usize;
    let mut threads = 1usize;
    let mut reps = 5usize;
    let mut prime_ms = 250u64;
    let mut arm = String::new();
    let mut round = 0usize;
    let mut job_id = String::new();
    let mut label = String::new();
    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--op" => op = args.next().unwrap(),
            "--dtype" => dtype = args.next().unwrap(),
            "--n" => n = args.next().unwrap().parse().unwrap(),
            "--threads" => threads = args.next().unwrap().parse().unwrap(),
            "--reps" => reps = args.next().unwrap().parse().unwrap(),
            "--prime-ms" => prime_ms = args.next().unwrap().parse().unwrap(),
            "--arm" => arm = args.next().unwrap(),
            "--round" => round = args.next().unwrap().parse().unwrap(),
            "--job-id" => job_id = args.next().unwrap(),
            "--label" => label = args.next().unwrap(),
            other => {
                eprintln!("probe_evd: unknown option {other}");
                std::process::exit(2);
            }
        }
    }
    if n == 0 || threads == 0 || reps == 0 || reps > 64 {
        eprintln!("probe_evd: --n, --threads and --reps (1..=64) are required");
        std::process::exit(2);
    }
    if op != "tridiag" && op != "evd" {
        eprintln!("probe_evd: --op must be tridiag or evd, got {op:?}");
        std::process::exit(2);
    }
    if dtype != "f64" && dtype != "c64" {
        eprintln!("probe_evd: --dtype must be f64 or c64, got {dtype:?}");
        std::process::exit(2);
    }
    let cpus = allowed_cpus();
    let cpus_str = format_cpu_list(&cpus);
    let host = std::fs::read_to_string("/proc/sys/kernel/hostname")
        .unwrap_or_default()
        .trim()
        .to_owned();
    let nproc = host_nproc();
    let (mhz_before, mhz_min_b, mhz_max_b) = mhz_stats(&cpus);

    let (stats, residual, residual_abs, max_a, scratch_bytes) = if dtype == "f64" {
        run_op::<f64>(&op, n, threads, reps, prime_ms)
    } else {
        run_op::<Complex64>(&op, n, threads, reps, prime_ms)
    };
    let (mhz_after, mhz_min_a, mhz_max_a) = mhz_stats(&cpus);
    let mhz_min = mhz_min_b.min(mhz_min_a);
    let mhz_max = mhz_max_b.max(mhz_max_a);
    let samples_json = (0..stats.samples_len)
        .map(|i| stats.samples_ns[i].to_string())
        .collect::<Vec<_>>()
        .join(",");
    println!(
        concat!(
            "{{\"label\":{},\"arm\":{},\"round\":{},\"job_id\":{},\"op\":{},\"dtype\":{},",
            "\"n\":{},\"threads\":{},\"cpus_allowed\":{},\"host\":{},\"nproc\":{},",
            "\"mhz_before\":{:.1},\"mhz_after\":{:.1},\"mhz_min\":{:.1},\"mhz_max\":{:.1},",
            "\"isa\":{},\"scratch_bytes\":{},\"max_abs_a\":{:e},",
            "\"residual\":{:e},\"residual_abs\":{:e},",
            "\"median_ns\":{:.3},\"min_ns\":{},\"max_ns\":{},\"samples_ns\":[{}]}}"
        ),
        js(&label),
        js(&arm),
        round,
        js(&job_id),
        js(&op),
        js(&dtype),
        n,
        threads,
        js(&cpus_str),
        js(&host),
        nproc,
        mhz_before,
        mhz_after,
        mhz_min,
        mhz_max,
        js(&detect_isa()),
        scratch_bytes,
        max_a,
        residual,
        residual_abs,
        stats.median_ns,
        stats.min_ns,
        stats.max_ns,
        samples_json
    );
}
