//! p281.2 probe: time `nano_gemm::planless` and the x86-64 general kernel
//! (`private_gemm_x86::gemm`) separately on the same column-major operands.
//!
//! One process invocation measures one (dtype, k, n) cell over a list of m values.
//! For each shape both kernels run best-of-N timed loops (minimum ns/call across loops),
//! after a numerical check against a naive reference computed from the same operands.

use nano_gemm::c64;
use nano_gemm::planless;
use private_gemm_x86::{Accum, DType, DstKind, IType, InstrSet, gemm};
use std::hint::black_box;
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

fn detect_instr() -> InstrSet {
    if std::arch::is_x86_feature_detected!("avx512f") {
        InstrSet::Avx512
    } else {
        InstrSet::Avx256
    }
}

fn calibrate_reps(mut f: impl FnMut(), min_loop: Duration) -> usize {
    let t0 = Instant::now();
    for _ in 0..16 {
        f();
    }
    let dt = t0.elapsed().as_nanos().max(1);
    let per = (dt / 16).max(1);
    let target = min_loop.as_nanos().max(1);
    let reps = (target + per - 1) / per;
    reps.clamp(1, 2_000_000) as usize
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

fn best_and_median(samples: &[f64]) -> (f64, f64) {
    let mut sorted = samples.to_vec();
    sorted.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let best = sorted[0];
    let mid = sorted.len() / 2;
    let median = if sorted.len() % 2 == 0 {
        (sorted[mid - 1] + sorted[mid]) / 2.0
    } else {
        sorted[mid]
    };
    (best, median)
}

fn run_f64(m: usize, k: usize, n: usize, loops: usize, min_loop: Duration, prime_ms: u64, instr: InstrSet, isa: &str) -> String {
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
    let mut c_nano = vec![0.0f64; m * n];
    let mut c_gen = vec![0.0f64; m * n];

    let call_nano = |c: &mut [f64]| unsafe {
        planless::execute_f64(
            m,
            n,
            k,
            c.as_mut_ptr(),
            1,
            m as isize,
            a.as_ptr(),
            1,
            m as isize,
            b.as_ptr(),
            1,
            k as isize,
            0.0,
            1.0,
            false,
            false,
        );
    };
    let call_gen = |c: &mut [f64]| unsafe {
        let alpha: f64 = 1.0;
        let alpha_ptr = (&alpha as *const f64) as *const ();
        gemm(
            DType::F64,
            IType::U64,
            instr,
            m,
            n,
            k,
            c.as_mut_ptr().cast(),
            1,
            m as isize,
            std::ptr::null(),
            std::ptr::null(),
            DstKind::Full,
            Accum::Replace,
            a.as_ptr().cast(),
            1,
            m as isize,
            false,
            std::ptr::null(),
            0,
            b.as_ptr().cast(),
            1,
            k as isize,
            false,
            alpha_ptr,
            1,
        );
    };

    call_nano(&mut c_nano);
    call_gen(&mut c_gen);
    let mut worst_nano = 0.0f64;
    let mut worst_gen = 0.0f64;
    for i in 0..m * n {
        let d_nano = (c_nano[i] - c_ref[i]).abs();
        let d_gen = (c_gen[i] - c_ref[i]).abs();
        if !d_nano.is_finite() || d_nano > worst_nano {
            worst_nano = if d_nano.is_finite() { d_nano } else { f64::INFINITY };
        }
        if !d_gen.is_finite() || d_gen > worst_gen {
            worst_gen = if d_gen.is_finite() { d_gen } else { f64::INFINITY };
        }
    }
    let verify_ok = worst_nano.is_finite() && worst_gen.is_finite() && worst_nano < 1e-8 && worst_gen < 1e-8;

    let reps_nano = calibrate_reps(|| call_nano(&mut c_nano), min_loop);
    prime(prime_ms);
    let mut nano_samples = Vec::with_capacity(loops);
    for _ in 0..loops {
        let t0 = Instant::now();
        for _ in 0..reps_nano {
            call_nano(&mut c_nano);
        }
        let dt = t0.elapsed();
        black_box(&c_nano);
        nano_samples.push(dt.as_nanos() as f64 / reps_nano as f64);
    }

    let reps_gen = calibrate_reps(|| call_gen(&mut c_gen), min_loop);
    prime(prime_ms);
    let mut gen_samples = Vec::with_capacity(loops);
    for _ in 0..loops {
        let t0 = Instant::now();
        for _ in 0..reps_gen {
            call_gen(&mut c_gen);
        }
        let dt = t0.elapsed();
        black_box(&c_gen);
        gen_samples.push(dt.as_nanos() as f64 / reps_gen as f64);
    }
    let (nano_best, nano_med) = best_and_median(&nano_samples);
    let (gen_best, gen_med) = best_and_median(&gen_samples);
    let mf = m as f64;
    let volume = m * k * n;
    let gate = if volume <= 16 * 16 * 16 { "nano_gemm" } else { "general" };
    format!(
        "f64\t{m}\t{k}\t{n}\t{volume}\t{gate}\t{:.6}\t{:.3}\t{:.6}\t{:.3}\t{:.6}\t{:.6}\t{:.3}\t{:.3}\t{:.3}\t{}\t{isa}",
        nano_best / mf,
        nano_best,
        gen_best / mf,
        gen_best,
        nano_best / gen_best,
        nano_med / mf,
        nano_med,
        gen_med / mf,
        gen_med,
        if verify_ok { 1 } else { 0 },
    )
}

fn run_c64(m: usize, k: usize, n: usize, loops: usize, min_loop: Duration, prime_ms: u64, instr: InstrSet, isa: &str) -> String {
    let mut a = vec![c64::new(0.0, 0.0); m * k];
    let mut b = vec![c64::new(0.0, 0.0); k * n];
    for j in 0..k {
        for i in 0..m {
            a[i + j * m] = c64::new(h(i, j, 31), h(i, j, 37));
        }
    }
    for j in 0..n {
        for i in 0..k {
            b[i + j * k] = c64::new(h(i, j, 41), h(i, j, 43));
        }
    }
    let mut c_ref = vec![c64::new(0.0, 0.0); m * n];
    for j in 0..n {
        for i in 0..m {
            let mut acc = c64::new(0.0, 0.0);
            for p in 0..k {
                acc = acc + a[i + p * m] * b[p + j * k];
            }
            c_ref[i + j * m] = acc;
        }
    }
    let mut c_nano = vec![c64::new(0.0, 0.0); m * n];
    let mut c_gen = vec![c64::new(0.0, 0.0); m * n];

    let call_nano = |c: &mut [c64]| unsafe {
        planless::execute_c64(
            m,
            n,
            k,
            c.as_mut_ptr(),
            1,
            m as isize,
            a.as_ptr(),
            1,
            m as isize,
            b.as_ptr(),
            1,
            k as isize,
            c64::new(0.0, 0.0),
            c64::new(1.0, 0.0),
            false,
            false,
        );
    };
    let call_gen = |c: &mut [c64]| unsafe {
        let alpha = c64::new(1.0, 0.0);
        let alpha_ptr = (&alpha as *const c64) as *const ();
        gemm(
            DType::C64,
            IType::U64,
            instr,
            m,
            n,
            k,
            c.as_mut_ptr().cast(),
            1,
            m as isize,
            std::ptr::null(),
            std::ptr::null(),
            DstKind::Full,
            Accum::Replace,
            a.as_ptr().cast(),
            1,
            m as isize,
            false,
            std::ptr::null(),
            0,
            b.as_ptr().cast(),
            1,
            k as isize,
            false,
            alpha_ptr,
            1,
        );
    };

    call_nano(&mut c_nano);
    call_gen(&mut c_gen);
    let mut worst_nano = 0.0f64;
    let mut worst_gen = 0.0f64;
    for i in 0..m * n {
        let e_nano = c_nano[i] - c_ref[i];
        let e_gen = c_gen[i] - c_ref[i];
        let d_nano = (e_nano.re * e_nano.re + e_nano.im * e_nano.im).sqrt();
        let d_gen = (e_gen.re * e_gen.re + e_gen.im * e_gen.im).sqrt();
        if !d_nano.is_finite() || d_nano > worst_nano {
            worst_nano = if d_nano.is_finite() { d_nano } else { f64::INFINITY };
        }
        if !d_gen.is_finite() || d_gen > worst_gen {
            worst_gen = if d_gen.is_finite() { d_gen } else { f64::INFINITY };
        }
    }
    let verify_ok = worst_nano.is_finite() && worst_gen.is_finite() && worst_nano < 1e-8 && worst_gen < 1e-8;

    let reps_nano = calibrate_reps(|| call_nano(&mut c_nano), min_loop);
    prime(prime_ms);
    let mut nano_samples = Vec::with_capacity(loops);
    for _ in 0..loops {
        let t0 = Instant::now();
        for _ in 0..reps_nano {
            call_nano(&mut c_nano);
        }
        let dt = t0.elapsed();
        black_box(&c_nano);
        nano_samples.push(dt.as_nanos() as f64 / reps_nano as f64);
    }

    let reps_gen = calibrate_reps(|| call_gen(&mut c_gen), min_loop);
    prime(prime_ms);
    let mut gen_samples = Vec::with_capacity(loops);
    for _ in 0..loops {
        let t0 = Instant::now();
        for _ in 0..reps_gen {
            call_gen(&mut c_gen);
        }
        let dt = t0.elapsed();
        black_box(&c_gen);
        gen_samples.push(dt.as_nanos() as f64 / reps_gen as f64);
    }
    let (nano_best, nano_med) = best_and_median(&nano_samples);
    let (gen_best, gen_med) = best_and_median(&gen_samples);
    let mf = m as f64;
    let volume = m * k * n;
    let gate = if volume <= 16 * 16 * 16 { "nano_gemm" } else { "general" };
    format!(
        "c64\t{m}\t{k}\t{n}\t{volume}\t{gate}\t{:.6}\t{:.3}\t{:.6}\t{:.3}\t{:.6}\t{:.6}\t{:.3}\t{:.3}\t{:.3}\t{}\t{isa}",
        nano_best / mf,
        nano_best,
        gen_best / mf,
        gen_best,
        nano_best / gen_best,
        nano_med / mf,
        nano_med,
        gen_med / mf,
        gen_med,
        if verify_ok { 1 } else { 0 },
    )
}

fn main() {
    let mut dtype = String::new();
    let mut k = 0usize;
    let mut n = 0usize;
    let mut m_list: Vec<usize> = Vec::new();
    let mut loops = 9usize;
    let mut min_loop_ms = 5u64;
    let mut prime_ms = 250u64;
    let mut args = std::env::args().skip(1);
    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--dtype" => dtype = args.next().expect("--dtype value"),
            "--k" => k = args.next().expect("--k value").parse().expect("k"),
            "--n" => n = args.next().expect("--n value").parse().expect("n"),
            "--m-list" => {
                m_list = args
                    .next()
                    .expect("--m-list value")
                    .split(',')
                    .filter(|s| !s.is_empty())
                    .map(|s| s.parse().expect("m"))
                    .collect();
            }
            "--loops" => loops = args.next().expect("--loops value").parse().expect("loops"),
            "--min-loop-ms" => min_loop_ms = args.next().expect("--min-loop-ms value").parse().expect("ms"),
            "--prime-ms" => prime_ms = args.next().expect("--prime-ms value").parse().expect("ms"),
            "--help" | "-h" => {
                eprintln!("usage: p281-probe --dtype f64|c64 --k K --n N --m-list m1,m2,... [--loops N] [--min-loop-ms MS] [--prime-ms MS]");
                return;
            }
            other => {
                eprintln!("p281-probe: unknown option {other}");
                std::process::exit(2);
            }
        }
    }
    if dtype != "f64" && dtype != "c64" {
        eprintln!("p281-probe: --dtype must be f64 or c64");
        std::process::exit(2);
    }
    if k == 0 || n == 0 || m_list.is_empty() {
        eprintln!("p281-probe: --k, --n and --m-list are required");
        std::process::exit(2);
    }
    let instr = detect_instr();
    let isa = match instr {
        InstrSet::Avx512 => "x86_avx512",
        InstrSet::Avx256 => "x86_avx2",
    };
    println!("dtype\tm\tk\tn\tvolume\tvolume_gate\tnano_ns_per_row\tnano_ns_per_call\tgeneral_ns_per_row\tgeneral_ns_per_call\tnano_over_general\tnano_median_ns_per_row\tnano_median_ns_per_call\tgeneral_median_ns_per_row\tgeneral_median_ns_per_call\tverify_ok\tisa");
    let min_loop = Duration::from_millis(min_loop_ms);
    for m in m_list {
        let line = if dtype == "f64" {
            run_f64(m, k, n, loops, min_loop, prime_ms, instr, isa)
        } else {
            run_c64(m, k, n, loops, min_loop, prime_ms, instr, isa)
        };
        println!("{line}");
    }
}
