use num_complex::Complex64;
use pfapack::{pfaffian_ltl_complex, pfaffian_ltl_real, SqMat};
use std::env;
use std::fs;
use std::hint::black_box;
use std::time::{Duration, Instant};

fn read_cpus_allowed_list() -> String {
    let status = fs::read_to_string("/proc/self/status").unwrap_or_default();
    for line in status.lines() {
        if let Some(rest) = line.strip_prefix("Cpus_allowed_list:") {
            return rest.trim().to_string();
        }
    }
    String::new()
}

fn touch_env_path(var: &str, content: &str) {
    if let Ok(path) = env::var(var) {
        if !path.is_empty() {
            fs::write(&path, content).expect("failed to write marker/affinity file");
        }
    }
}

fn measure<F: FnMut() -> (f64, f64)>(
    n: usize,
    dtype: &str,
    smoke: bool,
    mut call: F,
) {
    let cpus_allowed = read_cpus_allowed_list();
    touch_env_path("AFFINITY_OUT", &format!("{cpus_allowed}\n"));

    let mut times = [0.0f64; 10];
    let mut iterations = [0u64; 10];
    let mut result = (0.0f64, 0.0f64);
    let prime_ms: u64 = env::var("PRIME_MS")
        .ok()
        .and_then(|s| s.parse().ok())
        .unwrap_or(2500);
    let sample_ms: u64 = env::var("SAMPLE_MS")
        .ok()
        .and_then(|s| s.parse().ok())
        .unwrap_or(500);

    if smoke {
        result = call();
    } else {
        let priming = Instant::now();
        let mut warmups = 0u64;
        while warmups < 3 || priming.elapsed() < Duration::from_millis(prime_ms) {
            black_box(call());
            warmups += 1;
        }
        touch_env_path("ACTIVE_START_MARKER", "active\n");
        for i in 0..10 {
            let start = Instant::now();
            loop {
                result = black_box(call());
                iterations[i] += 1;
                if start.elapsed() >= Duration::from_millis(sample_ms) {
                    break;
                }
            }
            times[i] = start.elapsed().as_secs_f64() / iterations[i] as f64;
        }
        touch_env_path("ACTIVE_END_MARKER", "done\n");
    }

    assert!(result.0.is_finite() && result.1.is_finite());
    let mut sorted = times;
    sorted.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let median = (sorted[4] + sorted[5]) / 2.0;
    let q25 = sorted[2];
    let q75 = sorted[7];

    println!(
        "{{\"implementation\":\"mvmc-rs\",\"width_label\":\"1T\",\"n\":{n},\"dtype\":\"{dtype}\",\"threads\":1,\"cpus_allowed\":\"{cpus_allowed}\",\"median_seconds\":{median:.17e},\"q25_seconds\":{q25:.17e},\"q75_seconds\":{q75:.17e},\"samples_seconds\":{times:?},\"batch_iterations\":{iterations:?},\"pf_re\":{:.17e},\"pf_im\":{:.17e},\"allocation_note\":\"work buffer preallocated; reset copy and public pfaffian_ltl_* internal allocations timed; default scalar backend (no faer-backend)\",\"runtime_lane\":\"scalar\",\"f64_lanes\":1,\"c64_lanes\":1}}",
        result.0, result.1
    );
}

fn main() {
    let args: Vec<_> = env::args().collect();
    assert!(
        args.len() == 5 || (args.len() == 6 && args[5] == "--smoke"),
        "usage: pfaffian-mvmc-probe MATRIX_BIN N DTYPE 1 [--smoke]"
    );
    let n: usize = args[2].parse().unwrap();
    let dtype = &args[3];
    let width: usize = args[4].parse().unwrap();
    assert_eq!(width, 1, "mvmc-rs pfapack API is single-threaded (width must be 1)");
    let smoke = args.len() == 6 && args[5] == "--smoke";

    let bytes = fs::read(&args[1]).unwrap();
    assert_eq!(bytes.len() % 8, 0);
    let words: Vec<f64> = bytes
        .chunks_exact(8)
        .map(|a| f64::from_le_bytes(a.try_into().unwrap()))
        .collect();

    if dtype == "f64" {
        assert_eq!(words.len(), n * n);
        let ref_data = words;
        let mut work = vec![0.0f64; n * n];
        measure(n, dtype, smoke, || {
            work.copy_from_slice(&ref_data);
            let mut mat = SqMat::new(&mut work, n);
            let pf = pfaffian_ltl_real(black_box(&mut mat));
            (pf, 0.0)
        });
    } else {
        assert_eq!(dtype, "c64");
        assert_eq!(words.len(), n * n * 2);
        let ref_data: Vec<Complex64> = words
            .chunks_exact(2)
            .map(|c| Complex64::new(c[0], c[1]))
            .collect();
        let mut work = vec![Complex64::new(0.0, 0.0); n * n];
        measure(n, dtype, smoke, || {
            work.copy_from_slice(&ref_data);
            let mut mat = SqMat::new(&mut work, n);
            let pf = pfaffian_ltl_complex(black_box(&mut mat));
            (pf.re, pf.im)
        });
    }
}
