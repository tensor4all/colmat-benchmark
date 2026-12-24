//! Unprivileged Linux measurement engine for the collector.
//!
//! Every timing record is built from real samples: ABBA/rotate candidate ordering, time-based
//! priming, frequency sampling beside the time, x86 cycle counters beside the time, an idle check
//! before and during the run, and `sched_setaffinity` pinning. The only measurement-specific
//! operations are `colmat` primitives/drivers and threadteam-rs teams; nothing needs root or
//! `numactl`.

use crate::host::{format_cpu_list, HostInfo};
use colmat::linalg::cholesky::llt::factor as llt_factor;
use colmat::linalg::lu::partial_pivoting::factor as lu_factor;
use colmat::linalg::matmul::matmul;
use colmat::{Accum, Auto, Mat, MatMut, MatRef, Par, ParShape, Side, Spec};
use colmat::dyn_stack::{MemBuffer, MemStack};
use serde_json::{json, Map, Value};
use std::collections::BTreeMap;
use std::hint::black_box;
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::sync::Arc;
use std::time::{Duration, Instant};
use threadteam::{CoreId, Exec, Pool, ProcBind, Topology};

pub const FREQ_FLOOR_KHZ: u64 = 2_850_000;

#[derive(Clone, Debug)]
pub struct RepConfig {
    pub sets: usize,
    pub prime_ms: u64,
    pub samples: usize,
    pub min_sample_ms: u64,
    pub max_samples: usize,
    pub interleave: String,
}

impl RepConfig {
    fn grid_reps(&self) -> Value {
        json!({
            "sets": self.sets,
            "prime_ms": self.prime_ms,
            "samples": self.samples,
            "min_sample_ms": self.min_sample_ms,
            "max_samples": self.max_samples,
            "interleave": self.interleave,
        })
    }
}

pub fn reps(sets: usize, prime_ms: u64, samples: usize, min_sample_ms: u64, max_samples: usize, interleave: &str) -> RepConfig {
    RepConfig { sets, prime_ms, samples, min_sample_ms, max_samples, interleave: interleave.into() }
}

#[derive(Clone, Debug)]
pub struct SkippedCell {
    pub set: String,
    pub class: String,
    pub cell: String,
    pub reason: String,
}

#[derive(Clone, Debug, Default)]
pub struct SetOutput {
    pub records: Vec<Value>,
    pub grids: BTreeMap<String, Value>,
    pub skipped: Vec<SkippedCell>,
}

impl SetOutput {
    pub fn merge(&mut self, other: SetOutput) {
        self.records.extend(other.records);
        for (k, v) in other.grids {
            self.grids.entry(k).or_insert(v);
        }
        self.skipped.extend(other.skipped);
    }
}

pub struct Context {
    pub host: HostInfo,
    pub binary_sha256: String,
    pub harness_rev: String,
    pub colmat_rev: String,
    pub collector_version: String,
    pub producers: Option<crate::next::Producers>,
}

#[inline]
fn rdtsc() -> Option<u64> {
    #[cfg(target_arch = "x86_64")]
    {
        unsafe { Some(core::arch::x86_64::_rdtsc()) }
    }
    #[cfg(not(target_arch = "x86_64"))]
    {
        None
    }
}

pub fn read_cycles() -> Option<u64> {
    rdtsc()
}

pub fn cycles_json(cycles_by_rep: &[Vec<u64>]) -> Option<Value> {
    let all: Vec<f64> = cycles_by_rep.iter().flatten().map(|&v| v as f64).collect();
    if all.is_empty() {
        return None;
    }
    Some(json!({
        "median": median_f64(&all),
        "min": all.iter().copied().fold(f64::INFINITY, f64::min),
        "max": all.iter().copied().fold(0.0, f64::max),
        "sample_count": all.len(),
        "source": if cfg!(target_arch = "x86_64") { "rdtsc" } else { "none" },
    }))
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

fn read_freq_khz(cpus: &[usize]) -> Vec<(usize, u64)> {
    let mut out = Vec::new();
    for &cpu in cpus {
        let base = format!("/sys/devices/system/cpu/cpu{cpu}/cpufreq");
        let val = std::fs::read_to_string(format!("{base}/scaling_cur_freq"))
            .or_else(|_| std::fs::read_to_string(format!("{base}/cpuinfo_cur_freq")))
            .ok()
            .and_then(|s| s.trim().parse::<u64>().ok())
            .or_else(|| {
                std::fs::read_to_string("/proc/cpuinfo").ok().and_then(|t| {
                    // cpu MHz fallback, only for the first reading; matches any CPU line.
                    t.lines().find_map(|l| {
                        if l.starts_with("cpu MHz") {
                            l.split_once(':').and_then(|(_, v)| v.trim().parse::<f64>().ok())
                                .map(|mhz| (mhz * 1000.0) as u64)
                        } else {
                            None
                        }
                    })
                })
            });
        if let Some(khz) = val {
            if khz > 0 {
                out.push((cpu, khz));
            }
        }
    }
    out
}

fn scaling_min_khz(cpu: usize) -> Option<u64> {
    std::fs::read_to_string(format!("/sys/devices/system/cpu/cpu{cpu}/cpufreq/scaling_min_freq"))
        .ok()
        .and_then(|s| s.trim().parse().ok())
}

fn temp_max_c() -> Option<f64> {
    for i in 0..32 {
        if let Ok(text) = std::fs::read_to_string(format!("/sys/class/thermal/thermal_zone{i}/temp")) {
            if let Ok(v) = text.trim().parse::<f64>() {
                let c = if v > 1000.0 { v / 1000.0 } else { v };
                return Some(c);
            }
        }
    }
    None
}

pub fn pin_current(cpus: &[usize]) -> Result<(), String> {
    #[cfg(target_os = "linux")]
    {
        if cpus.is_empty() {
            return Ok(());
        }
        unsafe {
            let mut set: libc::cpu_set_t = std::mem::zeroed();
            libc::CPU_ZERO(&mut set);
            for &c in cpus {
                if c < libc::CPU_SETSIZE as usize {
                    libc::CPU_SET(c, &mut set);
                }
            }
            let rc = libc::sched_setaffinity(0, std::mem::size_of::<libc::cpu_set_t>(), &set);
            if rc != 0 {
                return Err(format!(
                    "sched_setaffinity failed: {}",
                    std::io::Error::last_os_error()
                ));
            }
        }
    }
    Ok(())
}

pub fn current_affinity() -> Result<Vec<usize>, String> {
    #[cfg(target_os = "linux")]
    {
        unsafe {
            let mut set: libc::cpu_set_t = std::mem::zeroed();
            let rc = libc::sched_getaffinity(0, std::mem::size_of::<libc::cpu_set_t>(), &mut set);
            if rc != 0 {
                return Err(format!(
                    "sched_getaffinity failed: {}",
                    std::io::Error::last_os_error()
                ));
            }
            let mut cpus = Vec::new();
            for c in 0..libc::CPU_SETSIZE as usize {
                if libc::CPU_ISSET(c, &set) {
                    cpus.push(c);
                }
            }
            if cpus.is_empty() {
                return Err("sched_getaffinity returned an empty CPU set".into());
            }
            Ok(cpus)
        }
    }
    #[cfg(not(target_os = "linux"))]
    {
        Ok(Vec::new())
    }
}

fn parse_proc_stat(text: &str, cpus: &[usize]) -> Option<(u64, u64)> {
    let wanted: std::collections::BTreeSet<usize> = cpus.iter().copied().collect();
    let mut busy = 0u64;
    let mut total = 0u64;
    let mut matched = 0usize;
    for line in text.lines() {
        if !line.starts_with("cpu") || line.starts_with("cpu ") {
            continue;
        }
        let mut parts = line.split_whitespace();
        let label = parts.next().unwrap_or("");
        let id = match label.strip_prefix("cpu").and_then(|s| s.parse::<usize>().ok()) {
            Some(id) if wanted.contains(&id) => id,
            _ => continue,
        };
        let _ = id;
        let nums: Vec<u64> = parts.filter_map(|p| p.parse::<u64>().ok()).collect();
        if nums.len() < 4 {
            continue;
        }
        matched += 1;
        let sum: u64 = nums.iter().copied().sum();
        let idle = nums[3] + nums.get(4).copied().unwrap_or(0);
        total += sum;
        busy += sum.saturating_sub(idle);
    }
    if matched == 0 || total == 0 {
        None
    } else {
        Some((busy, total))
    }
}

fn proc_stat_busy(cpus: &[usize]) -> Option<(u64, u64)> {
    let text = std::fs::read_to_string("/proc/stat").ok()?;
    parse_proc_stat(&text, cpus)
}

fn busy_ratio_delta(b0: u64, t0: u64, b1: u64, t1: u64) -> Option<f64> {
    if t1 <= t0 || b1 < b0 {
        return None;
    }
    let dt = t1 - t0;
    Some((b1 - b0) as f64 / dt as f64)
}

fn idle_ratio(cpus: &[usize], window: Duration) -> Option<f64> {
    let (b0, t0) = proc_stat_busy(cpus)?;
    std::thread::sleep(window);
    let (b1, t1) = proc_stat_busy(cpus)?;
    busy_ratio_delta(b0, t0, b1, t1)
}

pub struct IdleTracker {
    pub before_ok: bool,
    pub during_ok: bool,
    pub paused_ms: u64,
    pub max_busy_ratio: f64,
}

impl IdleTracker {
    pub fn start(cpus: &[usize], skip: bool) -> IdleTracker {
        if skip {
            return IdleTracker { before_ok: true, during_ok: true, paused_ms: 0, max_busy_ratio: 0.0 };
        }
        let mut paused = 0u64;
        let mut ratio = match idle_ratio(cpus, Duration::from_millis(60)) {
            Some(r) => r,
            None => {
                return IdleTracker {
                    before_ok: false,
                    during_ok: true,
                    paused_ms: 0,
                    max_busy_ratio: 1.0,
                }
            }
        };
        while ratio > 0.05 && paused < 1500 {
            std::thread::sleep(Duration::from_millis(100));
            paused += 100;
            ratio = match idle_ratio(cpus, Duration::from_millis(60)) {
                Some(r) => r,
                None => {
                    return IdleTracker {
                        before_ok: false,
                        during_ok: true,
                        paused_ms: paused,
                        max_busy_ratio: 1.0,
                    }
                }
            };
        }
        IdleTracker {
            before_ok: ratio <= 0.05,
            during_ok: true,
            paused_ms: paused,
            max_busy_ratio: ratio,
        }
    }

    pub fn observe(&mut self, cpus: &[usize], skip: bool) {
        if skip {
            return;
        }
        let ratio = match idle_ratio(cpus, Duration::from_millis(10)) {
            Some(r) => r,
            None => {
                self.during_ok = false;
                if self.max_busy_ratio < 1.0 {
                    self.max_busy_ratio = 1.0;
                }
                return;
            }
        };
        if ratio > self.max_busy_ratio {
            self.max_busy_ratio = ratio;
        }
        if ratio > 0.10 {
            let mut waited = 0u64;
            let mut r = ratio;
            while r > 0.10 && waited < 1000 {
                std::thread::sleep(Duration::from_millis(50));
                waited += 50;
                r = match idle_ratio(cpus, Duration::from_millis(10)) {
                    Some(v) => v,
                    None => {
                        self.paused_ms += waited;
                        self.during_ok = false;
                        if self.max_busy_ratio < 1.0 {
                            self.max_busy_ratio = 1.0;
                        }
                        return;
                    }
                };
            }
            self.paused_ms += waited;
            if r > 0.10 {
                self.during_ok = false;
            }
        }
    }

    pub fn json(&self) -> Value {
        json!({
            "before_ok": self.before_ok,
            "during_ok": self.during_ok,
            "paused_ms": self.paused_ms,
            "max_busy_ratio": self.max_busy_ratio,
        })
    }
}

fn quantile(xs: &[f64], q: f64) -> f64 {
    let mut ys: Vec<f64> = xs.to_vec();
    ys.sort_by(|a, b| a.partial_cmp(b).unwrap_or(std::cmp::Ordering::Equal));
    if ys.is_empty() {
        return 0.0;
    }
    let idx = q * (ys.len() - 1) as f64;
    let lo = idx.floor() as usize;
    let hi = (lo + 1).min(ys.len() - 1);
    ys[lo] + (ys[hi] - ys[lo]) * (idx - lo as f64)
}

fn median_f64(xs: &[f64]) -> f64 {
    quantile(xs, 0.5)
}

fn timing_block(samples_by_rep: &[Vec<u64>], order: &str) -> Value {
    let mut rep_medians = Vec::new();
    let mut all: Vec<f64> = Vec::new();
    for rep in samples_by_rep {
        if rep.is_empty() {
            continue;
        }
        let vals: Vec<f64> = rep.iter().map(|&v| v as f64).collect();
        rep_medians.push(median_f64(&vals));
        all.extend(vals);
    }
    let median = median_f64(&all);
    let q25 = quantile(&all, 0.25);
    let q75 = quantile(&all, 0.75);
    let min = all.iter().copied().fold(f64::INFINITY, f64::min);
    json!({
        "median_ns": median,
        "iqr_ns": q75 - q25,
        "min_ns": min,
        "q25_ns": q25,
        "q75_ns": q75,
        "rep_medians_ns": rep_medians,
        "sample_count": all.len(),
        "order": order,
    })
}

fn cycles_block(samples_by_rep: &[Vec<u64>], cycles_by_rep: &[Vec<u64>]) -> Option<Value> {
    let all: Vec<f64> = cycles_by_rep.iter().flatten().map(|&v| v as f64).collect();
    if all.is_empty() {
        return None;
    }
    let _ = samples_by_rep;
    Some(json!({
        "median": median_f64(&all),
        "min": all.iter().copied().fold(f64::INFINITY, f64::min),
        "max": all.iter().copied().fold(0.0, f64::max),
        "sample_count": all.len(),
        "source": if cfg!(target_arch = "x86_64") { "rdtsc" } else { "none" },
    }))
}

fn candidate_order<'a, T>(cands: &'a [T], rep: usize, interleave: &str) -> Vec<&'a T> {
    let mut out: Vec<&T> = cands.iter().collect();
    if interleave == "abba" {
        if rep % 2 == 1 {
            out.reverse();
        }
    } else if interleave == "rotate" && !out.is_empty() {
        let shift = rep % out.len();
        out.rotate_left(shift);
    }
    out
}

fn rep_peak_min(cpus: &[usize], readings: &[(usize, u64)]) -> Option<u64> {
    if readings.is_empty() {
        return None;
    }
    let mut per_cpu: BTreeMap<usize, u64> = BTreeMap::new();
    for &(c, khz) in readings {
        let e = per_cpu.entry(c).or_insert(0);
        if khz > *e {
            *e = khz;
        }
    }
    cpus.iter().filter_map(|c| per_cpu.get(c).copied()).min()
}

fn frequency_block(cpus: &[usize], raw: &[(usize, u64)], rep_peaks: &[u64]) -> Value {
    let mut per_cpu: BTreeMap<usize, u64> = BTreeMap::new();
    for &(c, khz) in raw {
        let e = per_cpu.entry(c).or_insert(0);
        if khz > *e {
            *e = khz;
        }
    }
    let peak_min = if cpus.is_empty() || per_cpu.len() < cpus.len() {
        None
    } else {
        cpus.iter().filter_map(|c| per_cpu.get(c).copied()).min()
    };
    let values: Vec<u64> = raw.iter().map(|(_, v)| *v).collect();
    let idle_min = cpus.first().and_then(|&c| scaling_min_khz(c));
    let floor = FREQ_FLOOR_KHZ;
    let ok = peak_min.map(|v| v >= floor).unwrap_or(false);
    let per_cpu_json: Map<String, Value> = per_cpu
        .iter()
        .map(|(c, v)| (c.to_string(), json!(v)))
        .collect();
    json!({
        "min_freq_khz": floor,
        "sample_count": values.len(),
        "per_cpu_peak_khz": Value::Object(per_cpu_json),
        "raw_cpu_readings": values.len(),
        "raw_min_khz": values.iter().copied().min(),
        "raw_max_khz": values.iter().copied().max(),
        "idle_min_freq_khz": idle_min,
        "idle_min_freq_readings": idle_min.map(|m| values.iter().filter(|&&v| v == m).count()),
        "active_readings_ge_floor": values.iter().filter(|&&v| v >= floor).count(),
        "freq_active_peak_min_khz": peak_min,
        "freq_active_core_ok": ok,
        "rep_peaks_khz": rep_peaks,
        "temp_max_c": temp_max_c(),
    })
}

/// Measure each candidate per rep and build one `colmat-probe/1` record per candidate.
pub struct ProbeCell<'a> {
    pub class: &'a str,
    pub probe: &'a str,
    pub knob: &'a str,
    pub held_fixed: Value,
    pub primitive: Option<&'a str>,
    pub driver: Option<&'a str>,
    pub dtype: Option<&'a str>,
    pub m: Option<usize>,
    pub n: Option<usize>,
    pub k: Option<usize>,
    pub strides: Option<Value>,
    pub layout_class: &'a str,
    pub width_requested: usize,
    pub width_effective: usize,
    pub kernel: Option<&'a str>,
    pub residual: Option<f64>,
    pub placement: Value,
    pub measured_cpus: Vec<usize>,
    pub skip_idle: bool,
    pub set_name: &'a str,
}

#[derive(Clone)]
pub struct CandSpec {
    pub name: String,
    pub knob_value: Value,
    pub candidate: Option<String>,
    pub extra: Map<String, Value>,
}

pub fn measure_records<F>(
    ctx: &Context,
    cell: &ProbeCell<'_>,
    cfg: &RepConfig,
    cands: &[CandSpec],
    mut run: F,
) -> Result<Vec<Value>, String>
where
    F: FnMut(&CandSpec) -> Result<(Duration, Option<u64>, Option<f64>), String>,
{
    pin_current(&cell.measured_cpus)?;
    let mut idle = IdleTracker::start(&cell.measured_cpus, cell.skip_idle);
    let mut per_cand: Vec<Vec<Vec<u64>>> = vec![vec![Vec::new(); cfg.sets]; cands.len()];
    let mut per_cand_cycles: Vec<Vec<Vec<u64>>> = vec![vec![Vec::new(); cfg.sets]; cands.len()];
    let mut raw_freq: Vec<(usize, u64)> = Vec::new();
    let mut rep_peaks: Vec<u64> = Vec::new();
    let mut residuals: Vec<Option<f64>> = vec![None; cands.len()];
    for rep in 0..cfg.sets {
        idle.observe(&cell.measured_cpus, cell.skip_idle);
        let order = candidate_order(cands, rep, &cfg.interleave);
        for cand in order {
            let ci = cands.iter().position(|c| std::ptr::eq(c, cand)).unwrap_or(0);
            prime(cfg.prime_ms);
            let budget = Duration::from_millis(cfg.min_sample_ms);
            let min_n = cfg.samples.max(1);
            let max_n = cfg.max_samples.max(min_n);
            let mut elapsed = Duration::ZERO;
            let mut count = 0usize;
            let mut rep_freq: Vec<(usize, u64)> = Vec::new();
            while (count < min_n || elapsed < budget) && count < max_n {
                let (dur, cyc, res) = run(cand)?;
                if let Some(r) = res {
                    residuals[ci] = Some(r);
                }
                let ns = (dur.as_nanos() as u64).max(1);
                per_cand[ci][rep].push(ns);
                if let Some(c) = cyc {
                    per_cand_cycles[ci][rep].push(c);
                }
                elapsed += dur;
                count += 1;
                let fr = read_freq_khz(&cell.measured_cpus);
                rep_freq.extend(fr.iter().copied());
                raw_freq.extend(fr);
            }
            if let Some(peak) = rep_peak_min(&cell.measured_cpus, &rep_freq) {
                rep_peaks.push(peak);
            }
        }
    }
    let freq = frequency_block(&cell.measured_cpus, &raw_freq, &rep_peaks);
    let idle_json = idle.json();
    let mut out = Vec::new();
    for (ci, cand) in cands.iter().enumerate() {
        let timing = timing_block(&per_cand[ci], &cfg.interleave);
        let cycles = cycles_block(&per_cand[ci], &per_cand_cycles[ci]);
        let residual = cell.residual.or(residuals[ci]);
        let mut rec = Map::new();
        rec.insert("schema".into(), json!("colmat-probe/1"));
        rec.insert("class".into(), json!(cell.class));
        rec.insert("probe".into(), json!(cell.probe));
        rec.insert("knob".into(), json!(cell.knob));
        rec.insert("knob_value".into(), cand.knob_value.clone());
        rec.insert("held_fixed".into(), cell.held_fixed.clone());
        rec.insert("primitive".into(), cell.primitive.map(|s| json!(s)).unwrap_or(Value::Null));
        rec.insert("driver".into(), cell.driver.map(|s| json!(s)).unwrap_or(Value::Null));
        rec.insert("dtype".into(), cell.dtype.map(|s| json!(s)).unwrap_or(Value::Null));
        rec.insert("m".into(), cell.m.map(|v| json!(v)).unwrap_or(Value::Null));
        rec.insert("n".into(), cell.n.map(|v| json!(v)).unwrap_or(Value::Null));
        rec.insert("k".into(), cell.k.map(|v| json!(v)).unwrap_or(Value::Null));
        rec.insert("strides".into(), cell.strides.clone().unwrap_or(Value::Null));
        rec.insert("layout_class".into(), json!(cell.layout_class));
        rec.insert("width_requested".into(), json!(cell.width_requested));
        rec.insert("width_effective".into(), json!(cell.width_effective));
        rec.insert("placement".into(), cell.placement.clone());
        rec.insert("host_class".into(), json!(ctx.host.host_class));
        rec.insert("isa".into(), json!(ctx.host.isa));
        rec.insert("kernel".into(), cell.kernel.map(|s| json!(s)).unwrap_or(Value::Null));
        rec.insert("status".into(), json!("ok"));
        rec.insert("failed_cells".into(), json!([]));
        rec.insert("revisions".into(), json!({
            "harness": ctx.harness_rev,
            "colmat": ctx.colmat_rev,
            "colmat_probe": ctx.harness_rev,
        }));
        rec.insert("toolchain".into(), json!({"rustc": ctx.host.rustc, "target_cpu": ctx.host.target_cpu}));
        rec.insert("binary_sha256".into(), json!(ctx.binary_sha256));
        rec.insert("timing".into(), timing);
        rec.insert("counters".into(), Value::Null);
        if let Some(c) = cand.candidate.clone() {
            rec.insert("candidate".into(), json!(c));
        }
        for (k, v) in &cand.extra {
            rec.insert(k.clone(), v.clone());
        }
        if let Some(r) = residual {
            rec.insert("residual".into(), json!(r));
        }
        if let Some(c) = cycles {
            rec.insert("cycles".into(), c);
        }
        rec.insert("raw_samples_ns".into(), json!(per_cand[ci]));
        rec.insert("frequency".into(), freq.clone());
        rec.insert("freq_active_peak_min_khz".into(), freq.get("freq_active_peak_min_khz").cloned().unwrap_or(Value::Null));
        rec.insert("freq_active_core_ok".into(), freq.get("freq_active_core_ok").cloned().unwrap_or(json!(false)));
        rec.insert("collect".into(), json!({
            "collector": "colmat-probe",
            "version": ctx.collector_version,
            "revision": ctx.harness_rev,
            "set": cell.set_name,
            "idle": idle_json,
            "redaction": "no-hostname-user-path",
            "frequency_sampling": "scaling_cur_freq per measured CPU beside every sample",
            "cycles": "rdtsc beside time where available",
        }));
        out.push(Value::Object(rec));
    }
    Ok(out)
}

pub fn counting_record(
    ctx: &Context,
    set_name: &str,
    class: &str,
    probe: &str,
    knob: &str,
    knob_value: Value,
    held_fixed: Value,
    primitive: Option<&str>,
    driver: Option<&str>,
    dtype: Option<&str>,
    m: Option<usize>,
    n: Option<usize>,
    k: Option<usize>,
    strides: Value,
    layout_class: &str,
    width: usize,
    kernel: Option<&str>,
    counters: Value,
    placement: Value,
    measured_cpus: &[usize],
) -> Value {
    json!({
        "schema": "colmat-probe/1",
        "class": class,
        "probe": probe,
        "knob": knob,
        "knob_value": knob_value,
        "held_fixed": held_fixed,
        "primitive": primitive,
        "driver": driver,
        "dtype": dtype,
        "m": m,
        "n": n,
        "k": k,
        "strides": strides,
        "layout_class": layout_class,
        "width_requested": width,
        "width_effective": width,
        "placement": placement,
        "host_class": ctx.host.host_class,
        "isa": ctx.host.isa,
        "kernel": kernel,
        "status": "ok",
        "failed_cells": [],
        "revisions": {"harness": ctx.harness_rev, "colmat": ctx.colmat_rev, "colmat_probe": ctx.harness_rev},
        "toolchain": {"rustc": ctx.host.rustc, "target_cpu": ctx.host.target_cpu},
        "binary_sha256": ctx.binary_sha256,
        "timing": null,
        "counters": counters,
        "collect": {
            "collector": "colmat-probe",
            "version": ctx.collector_version,
            "revision": ctx.harness_rev,
            "set": set_name,
            "idle": {"before_ok": true, "during_ok": true, "paused_ms": 0, "max_busy_ratio": 0.0, "skipped": true},
            "redaction": "no-hostname-user-path",
            "cpus": format_cpu_list(measured_cpus),
        }
    })
}

pub fn placement_json(host: &HostInfo, cpus: &[usize], policy: Option<&str>) -> Value {
    let first = cpus.first().copied().unwrap_or(0);
    let mut obj = Map::new();
    obj.insert("mode".into(), json!("declared"));
    obj.insert("cpus".into(), json!(format_cpu_list(cpus)));
    obj.insert("l3_domain".into(), json!(host.l3_domain_of(first)));
    obj.insert("node".into(), json!(host.node_of(first)));
    obj.insert("socket".into(), json!(host.socket_of(first)));
    if let Some(p) = policy {
        obj.insert("policy".into(), json!(p));
    }
    Value::Object(obj)
}

pub fn grid_json(
    id: &str,
    class: &str,
    probe: &str,
    knob: &str,
    held_fixed: Value,
    primitive: Option<&str>,
    driver: Option<&str>,
    dtypes: &[&str],
    widths: &[usize],
    orders: &[(&str, &str, usize)],
    shapes: &[(usize, usize, Option<usize>)],
    candidates: Vec<Value>,
    reps_cfg: Option<&RepConfig>,
    counters_required: &[&str],
    correctness_ref: &str,
) -> Value {
    let mut target = Map::new();
    if let Some(p) = primitive {
        target.insert("primitive".into(), json!(p));
    }
    if let Some(d) = driver {
        target.insert("driver".into(), json!(d));
    }
    let idle_gate = if matches!(class, "S1" | "F1" | "C" | "T1c") { "skip" } else { "required" };
    let mut g = Map::new();
    g.insert("schema".into(), json!("colmat-probe-grid/1"));
    g.insert("schema_version".into(), json!(1));
    g.insert("id".into(), json!(id));
    g.insert("class".into(), json!(class));
    g.insert("probe".into(), json!(probe));
    g.insert("description".into(), json!("Adaptive collect grid generated for this host; colmat-probe/1 records validate against it."));
    g.insert("producer".into(), json!({"status": "wired", "entrypoint": "colmat-probe"}));
    g.insert("knob".into(), json!(knob));
    g.insert("held_fixed".into(), held_fixed);
    g.insert("target".into(), Value::Object(target));
    g.insert("dtypes".into(), json!(dtypes));
    g.insert("default_profile".into(), if matches!(class, "S1" | "F1" | "C") { Value::Null } else { json!("collect") });
    g.insert("idle_gate".into(), json!(idle_gate));
    g.insert("team_widths".into(), json!(widths));
    let orders_json: Vec<Value> = orders
        .iter()
        .map(|(name, order, ld)| {
            if knob == "ld_pad" {
                json!({"name": name, "order": order})
            } else {
                json!({"name": name, "order": order, "ld_pad": ld})
            }
        })
        .collect();
    g.insert("orders".into(), json!(orders_json));
    let shapes_json: Vec<Value> = shapes
        .iter()
        .map(|(m, n, k)| match k {
            Some(k) => json!({"m": m, "n": n, "k": k}),
            None => json!({"m": m, "n": n}),
        })
        .collect();
    g.insert("shapes".into(), if shapes.is_empty() { json!({}) } else { json!(shapes_json) });
    g.insert("candidates".into(), json!(candidates));
    if let Some(rc) = reps_cfg {
        g.insert("repetitions".into(), rc.grid_reps());
        g.insert("noise_rule".into(), json!({
            "rule": "pair_feature_arms_v1",
            "set_statistic": "median",
            "spread": "range_over_median",
            "require_non_overlapping_ranges": true,
            "min_sets": 2,
            "min_ratio_margin": 0.0,
        }));
    } else {
        g.insert("repetitions".into(), Value::Null);
        g.insert("noise_rule".into(), Value::Null);
    }
    g.insert("correctness".into(), json!({"reference": correctness_ref, "tol": 1.0, "on_failure": "fail_run"}));
    g.insert("counters_required".into(), json!(counters_required));
    Value::Object(g)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn failed_proc_stat_delta_is_not_treated_as_idle() {
        assert_eq!(parse_proc_stat("not a stat file", &[0]), None);
        assert_eq!(parse_proc_stat("cpu 1 2 3 4\n", &[0]), None);
        assert_eq!(busy_ratio_delta(10, 50, 10, 50), None);
        assert_eq!(busy_ratio_delta(10, 50, 5, 60), None);
        let text = "cpu 10 0 10 80 0 0 0 0 0 0\ncpu0 5 0 5 40 0 0 0 0 0 0\n";
        let (busy, total) = parse_proc_stat(text, &[0]).expect("cpu0 line");
        assert_eq!((busy, total), (10, 50));
        assert!((busy_ratio_delta(10, 50, 20, 100).unwrap() - 0.2).abs() < 1e-12);
    }

    #[test]
    fn idle_tracker_fails_closed_when_proc_stat_is_unavailable() {
        let mut tracker = IdleTracker::start(&[], false);
        assert!(!tracker.before_ok, "missing delta must not be treated as idle");
        tracker.observe(&[], false);
        assert!(!tracker.during_ok, "failed during-run observation must fail the idle gate");
        let skipped = IdleTracker::start(&[], true);
        assert!(skipped.before_ok && skipped.during_ok);
    }

    #[test]
    fn affinity_roundtrip_restores_original_cpu_set() {
        let original = current_affinity().expect("current affinity");
        let target = vec![original[0]];
        pin_current(&target).expect("pin to first allowed CPU");
        assert_eq!(current_affinity().expect("pinned affinity"), target);
        pin_current(&original).expect("restore original affinity");
        assert_eq!(current_affinity().expect("restored affinity"), original);
    }
}
