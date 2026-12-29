//! Before/after GEMM probe for t4a-private-gemm-x86 on evo2.
//!
//! Calls the public `gemm_with` entry with a persistent rayon-backed `Fork` of `threads`
//! participants (width 1 runs inline), AVX-512 kernels, column-major operands, and records
//! median ns/call, GFLOP/s, checksums, host/nproc/CPU set and scaling_cur_freq around every
//! sample. Also has `--check` for a small naive-reference correctness check.

use private_gemm_x86::{Accum, DType, DstKind, Fork, IType, InstrSet, gemm_with};
use rayon::ThreadPoolBuilder;
use std::collections::HashSet;
use std::hint::black_box;
use std::sync::{Barrier, Mutex};
use std::thread::ThreadId;
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};

struct PoolFork {
    pool: Option<rayon::ThreadPool>,
    width: usize,
}

impl PoolFork {
    fn new(n: usize) -> Self {
        let pool = if n > 1 {
            Some(
                ThreadPoolBuilder::new()
                    .num_threads(n - 1)
                    .build()
                    .expect("rayon thread pool"),
            )
        } else {
            None
        };
        Self { pool, width: n }
    }
}

impl Fork for PoolFork {
    fn width(&self) -> usize {
        self.width
    }
    fn run(&self, f: &(dyn Fn(usize) + Sync)) {
        match &self.pool {
            None => f(0),
            Some(pool) => pool.in_place_scope(|s| {
                for j in 1..self.width {
                    s.spawn(move |_| f(j));
                }
                // Participant 0 runs on the calling thread: N total threads (caller + N-1 pool
                // workers). `scope` would run this closure on a pool worker and leave the caller
                // waiting, so only N-1 threads would execute f.
                f(0);
            }),
        }
    }
}

fn read_trim(path: &str) -> String {
    std::fs::read_to_string(path)
        .map(|s| s.trim().to_string())
        .unwrap_or_default()
}

fn parse_cpu_list(s: &str) -> Vec<usize> {
    let mut cpus = Vec::new();
    for part in s.trim().split(',') {
        let part = part.trim();
        if part.is_empty() {
            continue;
        }
        if let Some((a, b)) = part.split_once('-') {
            let a: usize = a.trim().parse().unwrap_or(0);
            let b: usize = b.trim().parse().unwrap_or(a);
            cpus.extend(a..=b);
        } else if let Ok(c) = part.parse::<usize>() {
            cpus.push(c);
        }
    }
    cpus.sort_unstable();
    cpus.dedup();
    cpus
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

fn online_cpus() -> usize {
    let list = read_trim("/sys/devices/system/cpu/online");
    parse_cpu_list(&list).len()
}

fn read_freq_mhz(cpus: &[usize]) -> Vec<f64> {
    let mut out = Vec::with_capacity(cpus.len());
    for &c in cpus {
        let p = format!("/sys/devices/system/cpu/cpu{c}/cpufreq/scaling_cur_freq");
        if let Ok(s) = std::fs::read_to_string(&p) {
            if let Ok(khz) = s.trim().parse::<f64>() {
                out.push(khz / 1000.0);
            }
        }
    }
    out
}

fn median_sorted(v: &[f64]) -> f64 {
    if v.is_empty() {
        f64::NAN
    } else {
        v[v.len() / 2]
    }
}

fn xorshift(seed: &mut u64) -> f64 {
    *seed ^= *seed << 13;
    *seed ^= *seed >> 7;
    *seed ^= *seed << 17;
    (*seed >> 11) as f64 / (1u64 << 53) as f64 - 0.5
}

fn fill_f64(len: usize, seed: u64) -> Vec<f64> {
    let mut x = seed | 1;
    (0..len).map(|_| xorshift(&mut x)).collect()
}

fn fill_c64(len: usize, seed: u64) -> Vec<[f64; 2]> {
    let mut x = seed | 1;
    (0..len)
        .map(|_| [xorshift(&mut x), xorshift(&mut x)])
        .collect()
}

struct Meas {
    median_ns: f64,
    min_ns: f64,
    max_ns: f64,
    iters: usize,
    mhz_min: f64,
    mhz_median: f64,
    mhz_max: f64,
    mhz_samples: usize,
}

fn measure<F: FnMut()>(
    mut f: F,
    reps: usize,
    min_sample_ms: f64,
    cpus: &[usize],
) -> Meas {
    // Warm-up: at least 100 ms, to reach steady frequency and allocate thread-local storage.
    let t0 = Instant::now();
    while t0.elapsed() < Duration::from_millis(100) {
        f();
    }
    let min_sample = Duration::from_micros((min_sample_ms * 1000.0) as u64);
    let mut iters = 1usize;
    loop {
        let t = Instant::now();
        for _ in 0..iters {
            f();
        }
        if t.elapsed() >= min_sample || iters > (1usize << 30) {
            break;
        }
        iters = iters.saturating_mul(2);
    }
    let mut samples = Vec::with_capacity(reps);
    let mut mhz = Vec::new();
    for _ in 0..reps {
        let t = Instant::now();
        for _ in 0..iters {
            f();
        }
        let elapsed = t.elapsed().as_secs_f64();
        // Active-only reading: sample immediately after the timed loop, before the CPU idles.
        mhz.extend(read_freq_mhz(cpus));
        samples.push(elapsed * 1e9 / iters as f64);
    }
    samples.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let mut sorted_mhz = mhz.clone();
    sorted_mhz.sort_by(|a, b| a.partial_cmp(b).unwrap());
    Meas {
        median_ns: samples[samples.len() / 2],
        min_ns: samples[0],
        max_ns: samples[samples.len() - 1],
        iters,
        mhz_min: sorted_mhz.first().copied().unwrap_or(f64::NAN),
        mhz_median: median_sorted(&sorted_mhz),
        mhz_max: sorted_mhz.last().copied().unwrap_or(f64::NAN),
        mhz_samples: sorted_mhz.len(),
    }
}

struct Meta {
    host: String,
    nproc: usize,
    cpus: Vec<usize>,
    cpus_str: String,
    governor: String,
    boost: String,
    job_id: String,
    ts: u64,
}

fn meta() -> Meta {
    let cpus = allowed_cpus();
    let cpus_str = {
        let mut s = String::new();
        let mut i = 0;
        while i < cpus.len() {
            let a = cpus[i];
            let mut b = a;
            while i + 1 < cpus.len() && cpus[i + 1] == b + 1 {
                i += 1;
                b = cpus[i];
            }
            if !s.is_empty() {
                s.push(',');
            }
            if a == b {
                s.push_str(&a.to_string());
            } else {
                s.push_str(&format!("{a}-{b}"));
            }
            i += 1;
        }
        s
    };
    let governor = read_trim("/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor");
    let boost = read_trim("/sys/devices/system/cpu/cpu0/cpufreq/boost");
    let job_id = std::env::var("SLURM_JOB_ID").unwrap_or_else(|_| "none".to_string());
    let ts = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map(|d| d.as_secs())
        .unwrap_or(0);
    Meta {
        host: read_trim("/proc/sys/kernel/hostname"),
        nproc: online_cpus(),
        cpus,
        cpus_str,
        governor,
        boost,
        job_id,
        ts,
    }
}

#[allow(clippy::too_many_arguments)]
fn row(
    m: &Meta,
    revision: &str,
    sha: &str,
    dtype: &str,
    shape: &str,
    dims: (usize, usize, usize),
    threads: usize,
    reps: usize,
    placement: &str,
    median_ns: f64,
    min_ns: f64,
    max_ns: f64,
    gflops: f64,
    checksum_re: f64,
    checksum_im: f64,
    meas: &Meas,
) {
    let (mm, nn, kk) = dims;
    println!(
        "{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{:.3}\t{:.3}\t{:.3}\t{:.3}\t{:.17e}\t{:.17e}\t{}\t{}\t{}\t{}\t{}\t{:.3}\t{:.3}\t{:.3}\t{}\t{}\t{}\t{}\t{}\t{}",
        revision, sha, dtype, mm, nn, kk, shape, threads, reps,
        median_ns, min_ns, max_ns, gflops, checksum_re, checksum_im,
        m.host, m.nproc, m.cpus_str, m.governor, m.boost,
        meas.mhz_min, meas.mhz_median, meas.mhz_max, meas.mhz_samples, meas.iters,
        m.job_id, m.ts, "Avx512", placement
    );
}

fn header() {
    println!(
        "revision\tsha\tdtype\tm\tn\tk\tshape\tthreads\treps\tmedian_ns\tmin_ns\tmax_ns\tgflops\tchecksum_re\tchecksum_im\thost\tnproc\tcpus_allowed_list\tgovernor\tboost\tmhz_min\tmhz_median\tmhz_max\tmhz_samples\titers\tslurm_job_id\ttimestamp_epoch\tinstr\tplacement"
    );
}

const SHAPES: &[(&str, usize, usize, usize)] = &[
    // (label, m = nrows, n = ncols, k = depth). Labels use m x k x n for the PR #65 shapes.
    ("64x64x64", 64, 64, 64),
    ("256x256x256", 256, 256, 256),
    ("1024x1024x1024", 1024, 1024, 1024),
    ("2048x2048x2048", 2048, 2048, 2048),
    ("2676x256x256", 2676, 256, 256),
    ("256x256x32", 256, 32, 256),
];

fn run_f64(m: &Meta, revision: &str, sha: &str, threads: usize, reps: usize, min_ms: f64, placement: &str, shape_filter: Option<&str>) {
    let fork = PoolFork::new(threads);
    for &(label, mm, nn, kk) in SHAPES {
        if let Some(want) = shape_filter {
            if label != want { continue; }
        }
        let a = fill_f64(mm * kk, 11);
        let b = fill_f64(kk * nn, 23);
        let mut c = vec![0.0f64; mm * nn];
        let alpha = 1.0f64;
        let call = || unsafe {
            gemm_with(
                DType::F64,
                IType::U64,
                InstrSet::Avx512,
                mm,
                nn,
                kk,
                c.as_mut_ptr() as *mut (),
                1,
                mm as isize,
                std::ptr::null(),
                std::ptr::null(),
                DstKind::Full,
                Accum::Replace,
                a.as_ptr() as *const (),
                1,
                mm as isize,
                false,
                std::ptr::null(),
                0,
                b.as_ptr() as *const (),
                1,
                kk as isize,
                false,
                &alpha as *const f64 as *const (),
                &fork,
            );
            black_box(&c);
        };
        let meas = measure(call, reps, min_ms, &m.cpus);
        let gflops = 2.0 * (mm as f64) * (nn as f64) * (kk as f64) / meas.median_ns;
        let checksum_re: f64 = c.iter().sum();
        row(
            m, revision, sha, "f64", label, (mm, nn, kk), threads, reps, placement,
            meas.median_ns, meas.min_ns, meas.max_ns, gflops, checksum_re, 0.0, &meas,
        );
    }
}

fn run_c64(m: &Meta, revision: &str, sha: &str, threads: usize, reps: usize, min_ms: f64, placement: &str, shape_filter: Option<&str>) {
    let fork = PoolFork::new(threads);
    for &(label, mm, nn, kk) in SHAPES {
        if let Some(want) = shape_filter {
            if label != want { continue; }
        }
        let a = fill_c64(mm * kk, 11);
        let b = fill_c64(kk * nn, 23);
        let mut c = vec![[0.0f64; 2]; mm * nn];
        let alpha = [1.0f64, 0.0f64];
        let call = || unsafe {
            gemm_with(
                DType::C64,
                IType::U64,
                InstrSet::Avx512,
                mm,
                nn,
                kk,
                c.as_mut_ptr() as *mut (),
                1,
                mm as isize,
                std::ptr::null(),
                std::ptr::null(),
                DstKind::Full,
                Accum::Replace,
                a.as_ptr() as *const (),
                1,
                mm as isize,
                false,
                std::ptr::null(),
                0,
                b.as_ptr() as *const (),
                1,
                kk as isize,
                false,
                &alpha as *const [f64; 2] as *const (),
                &fork,
            );
            black_box(&c);
        };
        let meas = measure(call, reps, min_ms, &m.cpus);
        let gflops = 8.0 * (mm as f64) * (nn as f64) * (kk as f64) / meas.median_ns;
        let mut checksum_re = 0.0f64;
        let mut checksum_im = 0.0f64;
        for v in &c {
            checksum_re += v[0];
            checksum_im += v[1];
        }
        row(
            m, revision, sha, "c64", label, (mm, nn, kk), threads, reps, placement,
            meas.median_ns, meas.min_ns, meas.max_ns, gflops, checksum_re, checksum_im, &meas,
        );
    }
}

fn self_check_fork_threads() {
    for &threads in &[1usize, 4usize, 8usize, 16usize] {
        let fork = PoolFork::new(threads);
        let seen: Mutex<Vec<(usize, ThreadId)>> = Mutex::new(Vec::new());
        // A barrier forces all N participants to be resident on N distinct threads at once;
        // without it the pool could run several tiny f(j) calls back-to-back on one worker.
        let barrier = Barrier::new(threads);
        fork.run(&|j| {
            seen.lock().unwrap().push((j, std::thread::current().id()));
            barrier.wait();
        });
        let seen = seen.into_inner().unwrap();
        let participants: HashSet<usize> = seen.iter().map(|&(j, _)| j).collect();
        let thread_ids: HashSet<ThreadId> = seen.iter().map(|&(_, id)| id).collect();
        assert_eq!(seen.len(), threads, "fork threads={threads}: expected {threads} participant calls");
        assert_eq!(participants.len(), threads, "fork threads={threads}: participants={participants:?}");
        assert_eq!(
            thread_ids.len(),
            threads,
            "fork threads={threads}: expected {threads} distinct threads, got {}",
            thread_ids.len()
        );
        println!(
            "SELF_CHECK fork_threads ok threads={threads} participants={} distinct_threads={}",
            participants.len(),
            thread_ids.len()
        );
    }
}

fn self_check_f64() {
    let (mm, nn, kk) = (13usize, 17usize, 19usize);
    let a = fill_f64(mm * kk, 101);
    let b = fill_f64(kk * nn, 202);
    let alpha = 1.0f64;
    let mut reference = vec![0.0f64; mm * nn];
    for j in 0..nn {
        for i in 0..mm {
            let mut s = 0.0;
            for p in 0..kk {
                s += a[p * mm + i] * b[j * kk + p];
            }
            reference[j * mm + i] = s;
        }
    }
    for &threads in &[1usize, 4usize] {
        let fork = PoolFork::new(threads);
        let mut c = vec![0.0f64; mm * nn];
        unsafe {
            gemm_with(
                DType::F64, IType::U64, InstrSet::Avx512, mm, nn, kk,
                c.as_mut_ptr() as *mut (), 1, mm as isize,
                std::ptr::null(), std::ptr::null(), DstKind::Full, Accum::Replace,
                a.as_ptr() as *const (), 1, mm as isize, false,
                std::ptr::null(), 0,
                b.as_ptr() as *const (), 1, kk as isize, false,
                &alpha as *const f64 as *const (), &fork,
            );
        }
        let maxdiff = reference
            .iter()
            .zip(c.iter())
            .map(|(x, y)| (x - y).abs())
            .fold(0.0f64, f64::max);
        assert!(maxdiff < 1e-10, "f64 self-check failed at {threads}T: maxdiff={maxdiff}");
    }
    println!("SELF_CHECK ok dtype=f64");
}

fn self_check_c64() {
    let (mm, nn, kk) = (13usize, 17usize, 19usize);
    let a = fill_c64(mm * kk, 101);
    let b = fill_c64(kk * nn, 202);
    let alpha = [1.0f64, 0.0f64];
    let mut reference = vec![[0.0f64; 2]; mm * nn];
    for j in 0..nn {
        for i in 0..mm {
            let mut sr = 0.0;
            let mut si = 0.0;
            for p in 0..kk {
                let x = a[p * mm + i];
                let y = b[j * kk + p];
                sr += x[0] * y[0] - x[1] * y[1];
                si += x[0] * y[1] + x[1] * y[0];
            }
            reference[j * mm + i] = [sr, si];
        }
    }
    for &threads in &[1usize, 4usize] {
        let fork = PoolFork::new(threads);
        let mut c = vec![[0.0f64; 2]; mm * nn];
        unsafe {
            gemm_with(
                DType::C64, IType::U64, InstrSet::Avx512, mm, nn, kk,
                c.as_mut_ptr() as *mut (), 1, mm as isize,
                std::ptr::null(), std::ptr::null(), DstKind::Full, Accum::Replace,
                a.as_ptr() as *const (), 1, mm as isize, false,
                std::ptr::null(), 0,
                b.as_ptr() as *const (), 1, kk as isize, false,
                &alpha as *const [f64; 2] as *const (), &fork,
            );
        }
        let maxdiff = reference
            .iter()
            .zip(c.iter())
            .map(|(x, y)| ((x[0] - y[0]).abs()).max((x[1] - y[1]).abs()))
            .fold(0.0f64, f64::max);
        assert!(maxdiff < 1e-10, "c64 self-check failed at {threads}T: maxdiff={maxdiff}");
    }
    println!("SELF_CHECK ok dtype=c64");
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    if args.iter().any(|a| a == "--check") {
        self_check_fork_threads();
        self_check_f64();
        self_check_c64();
        return;
    }
    let mut dtype = String::new();
    let mut threads: usize = 0;
    let mut revision = String::new();
    let mut sha = String::new();
    let mut placement = "allocated".to_string();
    let mut shape_filter: Option<String> = None;
    let mut reps: usize = 7;
    let mut min_ms: f64 = 50.0;
    let mut i = 1;
    while i < args.len() {
        match args[i].as_str() {
            "--dtype" => { i += 1; dtype = args[i].clone(); }
            "--threads" => { i += 1; threads = args[i].parse().expect("threads"); }
            "--revision" => { i += 1; revision = args[i].clone(); }
            "--sha" => { i += 1; sha = args[i].clone(); }
            "--placement" => { i += 1; placement = args[i].clone(); }
            "--shape" => { i += 1; shape_filter = Some(args[i].clone()); }
            "--reps" => { i += 1; reps = args[i].parse().expect("reps"); }
            "--min-sample-ms" => { i += 1; min_ms = args[i].parse().expect("min-sample-ms"); }
            other => panic!("unknown argument: {other}"),
        }
        i += 1;
    }
    assert!(threads > 0, "--threads is required");
    assert!(!revision.is_empty() && !sha.is_empty(), "--revision and --sha are required");
    if let Some(ref want) = shape_filter {
        assert!(SHAPES.iter().any(|&(label, _, _, _)| label == want), "unknown shape: {want}");
    }
    let m = meta();
    header();
    match dtype.as_str() {
        "f64" => run_f64(&m, &revision, &sha, threads, reps, min_ms, &placement, shape_filter.as_deref()),
        "c64" => run_c64(&m, &revision, &sha, threads, reps, min_ms, &placement, shape_filter.as_deref()),
        other => panic!("unsupported dtype: {other}"),
    }
}
