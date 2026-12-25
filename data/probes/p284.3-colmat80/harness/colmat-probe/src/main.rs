use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::pfaffian::{pfaffian, pfaffian_scratch};
use colmat::traits::{ext::*, ComplexField};
use colmat::{c64, Mat, Par};
use std::env;
use std::fs;
use std::hint::black_box;
use std::time::{Duration, Instant};

struct Lane;
impl pulp::WithSimd for Lane {
    type Output = (&'static str, usize, usize);
    fn with_simd<S: pulp::Simd>(self, _: S) -> Self::Output {
        let real = std::mem::size_of::<S::f64s>() / 8;
        (
            std::any::type_name::<S>(),
            real,
            if S::IS_SCALAR { 1 } else { real / 2 },
        )
    }
}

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

fn run<T: ComplexField<Real = f64>>(a: Mat<T>, dtype: &str, width: usize, smoke: bool) {
    let n = a.nrows();
    let cpus_allowed = read_cpus_allowed_list();
    touch_env_path("AFFINITY_OUT", &format!("{cpus_allowed}\n"));

    let mut mem = MemBuffer::new(pfaffian_scratch::<T>(n));
    let mut times = [0.0f64; 10];
    let mut iterations = [0u64; 10];
    let mut result = None;
    let prime_ms: u64 = env::var("PRIME_MS")
        .ok()
        .and_then(|s| s.parse().ok())
        .unwrap_or(2500);
    let sample_ms: u64 = env::var("SAMPLE_MS")
        .ok()
        .and_then(|s| s.parse().ok())
        .unwrap_or(500);

    let mut execute = |mut par: Par<'_>| {
        if smoke {
            result = Some(pfaffian(a.as_ref(), par.reborrow(), MemStack::new(&mut mem)).unwrap());
        } else {
            let priming = Instant::now();
            let mut warmups = 0u64;
            while warmups < 3 || priming.elapsed() < Duration::from_millis(prime_ms) {
                black_box(pfaffian(
                    black_box(a.as_ref()),
                    par.reborrow(),
                    MemStack::new(&mut mem),
                ))
                .unwrap();
                warmups += 1;
            }
            touch_env_path("ACTIVE_START_MARKER", "active\n");
            for i in 0..10 {
                let start = Instant::now();
                loop {
                    let value = black_box(pfaffian(
                        black_box(a.as_ref()),
                        par.reborrow(),
                        MemStack::new(&mut mem),
                    ));
                    result = Some(value.unwrap());
                    iterations[i] += 1;
                    if start.elapsed() >= Duration::from_millis(sample_ms) {
                        break;
                    }
                }
                times[i] = start.elapsed().as_secs_f64() / iterations[i] as f64;
            }
            touch_env_path("ACTIVE_END_MARKER", "done\n");
        }
    };

    if width == 0 {
        execute(Par::Seq);
    } else {
        colmat::team::with_team(width, execute);
    }

    let value = result.unwrap();
    assert!(value.real().is_finite() && value.imag().is_finite());

    let mut sorted = times;
    sorted.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let median = (sorted[4] + sorted[5]) / 2.0;
    let q25 = sorted[2];
    let q75 = sorted[7];
    let (lane, real, complex) = pulp::Arch::new().dispatch(Lane);
    let impl_name = if cfg!(feature = "x86-v4") {
        "colmat-x86-v4"
    } else {
        "colmat-default"
    };
    let width_label = if width == 0 {
        "Seq".to_string()
    } else {
        format!("Team{width}")
    };
    let threads = if width == 0 { 1 } else { width };

    println!(
        "{{\"implementation\":\"{impl_name}\",\"width_label\":\"{width_label}\",\"n\":{n},\"dtype\":\"{dtype}\",\"threads\":{threads},\"width_arg\":{width},\"cpus_allowed\":\"{cpus_allowed}\",\"median_seconds\":{median:.17e},\"q25_seconds\":{q25:.17e},\"q75_seconds\":{q75:.17e},\"samples_seconds\":{times:?},\"batch_iterations\":{iterations:?},\"pf_re\":{:.17e},\"pf_im\":{:.17e},\"allocation_note\":\"matrix and scratch allocated before timing; internal immutable-input copy timed; team held for team modes\",\"runtime_lane\":\"{lane}\",\"f64_lanes\":{real},\"c64_lanes\":{complex}}}",
        value.real(),
        value.imag()
    );
}

fn main() {
    let args: Vec<_> = env::args().collect();
    assert!(
        args.len() == 5 || (args.len() == 6 && args[5] == "--smoke"),
        "usage: pfaffian-colmat-probe MATRIX_BIN N DTYPE WIDTH [--smoke]"
    );
    let n: usize = args[2].parse().unwrap();
    let dtype = &args[3];
    let width: usize = args[4].parse().unwrap();
    let smoke = args.len() == 6 && args[5] == "--smoke";
    // Team32 scaling is HELD and must not be timed on evo2 (16 cores).
    assert!(
        [0, 1, 4, 8].contains(&width),
        "unsupported width {width}; allowed: 0 (Seq), 1, 4, 8 (Team32 is HELD)"
    );
    let bytes = fs::read(&args[1]).unwrap();
    assert_eq!(bytes.len() % 8, 0);
    let words: Vec<_> = bytes
        .chunks_exact(8)
        .map(|a| f64::from_le_bytes(a.try_into().unwrap()))
        .collect();
    if dtype == "f64" {
        assert_eq!(words.len(), n * n);
        run(Mat::<f64>::from_fn(n, n, |i, j| words[j * n + i]), dtype, width, smoke);
    } else {
        assert_eq!(dtype, "c64");
        assert_eq!(words.len(), n * n * 2);
        run(
            Mat::<c64>::from_fn(n, n, |i, j| {
                c64::new(words[(j * n + i) * 2], words[(j * n + i) * 2 + 1])
            }),
            dtype,
            width,
            smoke,
        );
    }
}
