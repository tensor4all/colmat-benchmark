// p378.1 colmat-rs#516 short f64 LU panel probe.
//
// Measures one column-major (F order) f64 `lu_in_place` on an m x n matrix with an explicit
// `recursion_threshold` (8 = default, 24 = threshold-24 control) and reports the residual and
// timings.  Used only for the supplemental 1T threshold-24 and width-8 cells that fbench does
// not expose through its suite grid.

use std::env;
use std::hint::black_box;
use std::time::{Duration, Instant};

use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::lu::partial_pivoting::factor as lu_factor;
use colmat::{Auto, MatMut, Par, ParShape, Spec};

fn fill(m: usize, n: usize, salt: u64) -> Vec<f64> {
    let mut state = salt.wrapping_mul(0x9E37_79B9_7F4A_7C15) | 1;
    let mut next = move || {
        state ^= state << 13;
        state ^= state >> 7;
        state ^= state << 17;
        state
    };
    let mut unit = || (next() >> 11) as f64 / ((1u64 << 53) as f64);
    (0..m * n).map(|_| 2.0 * unit() - 1.0).collect()
}

fn lu_residual(m: usize, n: usize, a0: &[f64], lu: &[f64], perm: &[usize]) -> f64 {
    let size = m.min(n);
    let mut max_diff = 0.0f64;
    let mut max_a = 0.0f64;
    for j in 0..n {
        for i in 0..m {
            max_a = max_a.max(a0[i + j * m].abs());
        }
    }
    for j in 0..n {
        for i in 0..m {
            let mut sum = 0.0;
            for k in 0..size {
                let l = if i == k {
                    1.0
                } else if i > k {
                    lu[i + k * m]
                } else {
                    0.0
                };
                let u = if k <= j { lu[k + j * m] } else { 0.0 };
                sum += l * u;
            }
            let pa = a0[perm[i] + j * m];
            max_diff = max_diff.max((pa - sum).abs());
        }
    }
    if max_a > 0.0 { max_diff / max_a } else { max_diff }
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

fn main() {
    let mut args = env::args().skip(1);
    let mut m = 0usize;
    let mut n = 0usize;
    let mut threshold = 8usize;
    let mut reps = 5usize;
    let mut prime_ms = 250u64;
    let mut variant = "standard".to_owned();
    let mut label = String::new();
    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--m" => m = args.next().unwrap().parse().unwrap(),
            "--n" => n = args.next().unwrap().parse().unwrap(),
            "--threshold" => threshold = args.next().unwrap().parse().unwrap(),
            "--reps" => reps = args.next().unwrap().parse().unwrap(),
            "--prime-ms" => prime_ms = args.next().unwrap().parse().unwrap(),
            "--variant" => variant = args.next().unwrap(),
            "--label" => label = args.next().unwrap(),
            other => {
                eprintln!("probe_lu: unknown option {other}");
                std::process::exit(2);
            }
        }
    }
    if m == 0 || n == 0 || reps == 0 {
        eprintln!("probe_lu: --m, --n and --reps are required");
        std::process::exit(2);
    }
    let a0 = fill(m, n, (m as u64) * 1000 + n as u64);
    let mut a = a0.clone();
    let mut perm = vec![0usize; m];
    let mut perm_inv = vec![0usize; m];
    let mut params = <lu_factor::PartialPivLuParams as Auto<f64>>::auto();
    params.recursion_threshold = threshold;
    let spec = Spec::new(params);
    let req = lu_factor::lu_in_place_scratch::<usize, f64>(m, n, ParShape::Seq, spec);
    let scratch_bytes = req.size_bytes();
    let mut mem = MemBuffer::new(req);

    let mut call = |a: &mut Vec<f64>, perm: &mut Vec<usize>, perm_inv: &mut Vec<usize>| {
        let a_mut = unsafe { MatMut::from_raw_parts_mut(a.as_mut_ptr(), m, n, 1isize, m as isize) };
        lu_factor::lu_in_place(
            a_mut,
            perm,
            perm_inv,
            Par::Seq,
            MemStack::new(&mut mem),
            spec,
        );
    };

    // Warm / prime.
    let until = Instant::now() + Duration::from_millis(prime_ms);
    while Instant::now() < until {
        a.copy_from_slice(&a0);
        call(&mut a, &mut perm, &mut perm_inv);
    }

    let mut samples_ns = Vec::with_capacity(reps);
    for _ in 0..reps {
        a.copy_from_slice(&a0);
        let t0 = Instant::now();
        call(&mut a, &mut perm, &mut perm_inv);
        let d = t0.elapsed();
        samples_ns.push(d.as_nanos() as u64);
        black_box(a[0]);
    }
    let residual = lu_residual(m, n, &a0, &a, &perm);
    let mut sorted = samples_ns.clone();
    sorted.sort_unstable();
    let median = if sorted.len() % 2 == 1 {
        sorted[sorted.len() / 2] as f64
    } else {
        (sorted[sorted.len() / 2 - 1] as f64 + sorted[sorted.len() / 2] as f64) / 2.0
    };
    let samples_json = samples_ns
        .iter()
        .map(|v| v.to_string())
        .collect::<Vec<_>>()
        .join(",");
    println!(
        concat!(
            "{{\"label\":{},\"variant\":{},\"m\":{},\"n\":{},\"threshold\":{},",
            "\"dtype\":\"f64\",\"order\":\"f\",\"threads\":1,\"isa\":{},",
            "\"scratch_bytes\":{},\"residual\":{:e},\"median_ns\":{:.3},",
            "\"min_ns\":{},\"max_ns\":{},\"samples_ns\":[{}]}}"
        ),
        js(&label),
        js(&variant),
        m,
        n,
        threshold,
        js(&detect_isa()),
        scratch_bytes,
        residual,
        median,
        sorted.first().copied().unwrap_or(0),
        sorted.last().copied().unwrap_or(0),
        samples_json
    );
}
