//! One-cell evo2 CI smoke: f64 gemm from the published `colmat` crate.
//!
//! Emits CSV rows with columns
//! `version,host,nproc,mhz,shape,threads,rep,time_ms` to stdout.
//! One unrecorded warm-up call is followed by `--reps` timed calls, and the
//! result shape and every element are checked before any CSV is printed.

use colmat::{linalg::matmul::matmul, Accum, Mat};
use std::fs;
use std::time::Instant;

const VERSION: &str = "0.37.0";

fn host_name() -> String {
    fs::read_to_string("/proc/sys/kernel/hostname")
        .map(|s| s.trim().to_owned())
        .ok()
        .filter(|s| !s.is_empty())
        .unwrap_or_else(|| "unknown".to_owned())
}

fn cpu_mhz() -> f64 {
    let mut total = 0.0;
    let mut count = 0usize;
    if let Ok(entries) = fs::read_dir("/sys/devices/system/cpu") {
        for entry in entries.flatten() {
            let name = entry.file_name();
            let name = name.to_string_lossy();
            if !name.starts_with("cpu") || !name[3..].chars().all(|c| c.is_ascii_digit()) {
                continue;
            }
            let path = entry.path().join("cpufreq/scaling_cur_freq");
            if let Ok(text) = fs::read_to_string(path) {
                if let Ok(khz) = text.trim().parse::<f64>() {
                    total += khz / 1000.0;
                    count += 1;
                }
            }
        }
    }
    if count > 0 {
        return total / count as f64;
    }
    if let Ok(text) = fs::read_to_string("/proc/cpuinfo") {
        for line in text.lines() {
            if let Some(rest) = line.strip_prefix("cpu MHz") {
                if let Some((_, value)) = rest.split_once(':') {
                    if let Ok(mhz) = value.trim().parse::<f64>() {
                        total += mhz;
                        count += 1;
                    }
                }
            }
        }
    }
    if count > 0 {
        total / count as f64
    } else {
        0.0
    }
}

fn main() {
    let mut shape = 1024usize;
    let mut threads = 16usize;
    let mut reps = 3usize;
    let mut args = std::env::args().skip(1);
    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--shape" => shape = args.next().expect("--shape needs a value").parse().expect("shape"),
            "--threads" => {
                threads = args.next().expect("--threads needs a value").parse().expect("threads")
            }
            "--reps" => reps = args.next().expect("--reps needs a value").parse().expect("reps"),
            other => panic!("unknown argument {other:?}"),
        }
    }
    assert!(threads > 0 && reps > 0);
    assert_eq!(shape, 1024, "smoke cell shape is fixed at 1024x1024");

    let a = Mat::from_fn(shape, shape, |_, _| 1.0);
    let b = Mat::from_fn(shape, shape, |_, _| 1.0);
    let mut c = Mat::<f64>::zeros(shape, shape);

    let mut samples: Vec<(f64, f64)> = Vec::with_capacity(reps);
    colmat::team::with_team(threads, |mut par| {
        // One warm-up call, not recorded.
        matmul(
            c.as_mut(),
            Accum::Replace,
            a.as_ref(),
            b.as_ref(),
            1.0,
            par.reborrow(),
        );

        for _ in 0..reps {
            let mhz = cpu_mhz();
            let start = Instant::now();
            matmul(
                c.as_mut(),
                Accum::Replace,
                a.as_ref(),
                b.as_ref(),
                1.0,
                par.reborrow(),
            );
            let time_ms = start.elapsed().as_secs_f64() * 1000.0;
            samples.push((mhz, time_ms));
        }
    });

    // Correctness before timing output: check the result shape and every
    // element outside the timed loop. With all-ones inputs and K=1024, every
    // entry is exactly 1024.0.
    assert_eq!(c.shape(), (1024, 1024), "gemm result shape");
    let expected = 1024.0;
    for i in 0..shape {
        for j in 0..shape {
            let actual = *c.get(i, j);
            assert!(
                actual == expected,
                "gemm check failed at ({i},{j}): got {actual}, expected {expected}"
            );
        }
    }

    let host = host_name();
    let nproc = std::thread::available_parallelism()
        .map(|n| n.get())
        .unwrap_or(0);
    let shape_text = format!("{shape}x{shape}x{shape}");

    println!("version,host,nproc,mhz,shape,threads,rep,time_ms");
    for (index, (mhz, time_ms)) in samples.iter().enumerate() {
        println!(
            "{VERSION},{host},{nproc},{mhz:.1},{shape_text},{threads},{},{time_ms:.3}",
            index + 1
        );
    }
}
