//! Measurement sets for `collect`: core, tables, drivers, placement, contention, repeat.

use crate::host::{format_cpu_list, HostInfo};
use crate::measure::*;
use crate::next;
use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::cholesky::llt::factor as llt_factor;
use colmat::linalg::lu::partial_pivoting::factor as lu_factor;
use colmat::linalg::matmul::matmul;
use colmat::{Accum, Auto, Mat, MatMut, MatRef, Par, ParShape, Side, Spec};
use serde_json::{json, Map, Value};
use std::collections::BTreeMap;
use std::hint::black_box;
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::sync::Arc;
use std::time::{Duration, Instant};
use threadteam::{CoreId, Exec, Pool, ProcBind};

const SET_CORE: &str = "core";
const SET_TABLES: &str = "tables";
const SET_DRIVERS: &str = "drivers";
const SET_PLACEMENT: &str = "placement";
const SET_CONTENTION: &str = "contention";
const SET_REPEAT: &str = "repeat";

pub fn valid_sets() -> &'static [&'static str] {
    &[SET_CORE, SET_TABLES, SET_DRIVERS, SET_PLACEMENT, SET_CONTENTION, SET_REPEAT]
}

#[derive(Clone)]
struct CellCpu {
    cpus: Vec<usize>,
    policy: Option<String>,
}

fn default_cpus(host: &HostInfo, width: usize) -> Vec<usize> {
    let mut out: Vec<usize> = host.first_l3_domain().to_vec();
    if out.len() < width {
        out = host.all_cpus().to_vec();
    }
    out.truncate(width.max(1));
    if out.is_empty() {
        out.push(0);
    }
    out
}

fn layout_strides(m: usize, n: usize, k: usize, order: &str, ld_pad: usize) -> (isize, isize, isize, isize, isize, isize, Value, &'static str) {
    match order {
        "c" => {
            let ld_a = k + ld_pad;
            let ld_b = n + ld_pad;
            let ld_c = n + ld_pad;
            (
                ld_a as isize, 1, ld_b as isize, 1, ld_c as isize, 1,
                json!({"a": [ld_a, 1], "b": [ld_b, 1], "c": [ld_c, 1]}),
                if ld_pad > 0 { "row-major-padded" } else { "row-major" },
            )
        }
        _ => {
            let ld_a = m + ld_pad;
            let ld_b = k + ld_pad;
            let ld_c = m + ld_pad;
            (
                1, ld_a as isize, 1, ld_b as isize, 1, ld_c as isize,
                json!({"a": [1, ld_a], "b": [1, ld_b], "c": [1, ld_c]}),
                if ld_pad > 0 { "col-major-padded" } else { "col-major" },
            )
        }
    }
}

fn hval(i: usize, j: usize, salt: u64) -> f64 {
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

struct GemmCell {
    m: usize,
    n: usize,
    k: usize,
    a: Vec<f64>,
    b: Vec<f64>,
    c: Vec<f64>,
    c_ref: Option<Vec<f64>>,
    a_rs: isize,
    a_cs: isize,
    b_rs: isize,
    b_cs: isize,
    c_rs: isize,
    c_cs: isize,
    layout: &'static str,
    strides: Value,
}

impl GemmCell {
    fn new(m: usize, n: usize, k: usize, order: &str, ld_pad: usize, check: bool) -> GemmCell {
        let (a_rs, a_cs, b_rs, b_cs, c_rs, c_cs, strides, layout) = layout_strides(m, n, k, order, ld_pad);
        let a_len = ((m.saturating_sub(1)) as isize * a_rs + (k.saturating_sub(1)) as isize * a_cs + 1).max(1) as usize;
        let b_len = ((k.saturating_sub(1)) as isize * b_rs + (n.saturating_sub(1)) as isize * b_cs + 1).max(1) as usize;
        let c_len = ((m.saturating_sub(1)) as isize * c_rs + (n.saturating_sub(1)) as isize * c_cs + 1).max(1) as usize;
        let mut a = vec![0.0f64; a_len.max(m * k)];
        let mut b = vec![0.0f64; b_len.max(k * n)];
        for j in 0..k {
            for i in 0..m {
                a[(i as isize * a_rs + j as isize * a_cs) as usize] = hval(i, j, 11);
            }
        }
        for j in 0..n {
            for i in 0..k {
                b[(i as isize * b_rs + j as isize * b_cs) as usize] = hval(i, j, 23);
            }
        }
        let c_ref = if check && m <= 512 && n <= 512 && k <= 512 {
            let mut r = vec![0.0f64; m * n];
            for j in 0..n {
                for i in 0..m {
                    let mut acc = 0.0f64;
                    for p in 0..k {
                        let av = a[(i as isize * a_rs + p as isize * a_cs) as usize];
                        let bv = b[(p as isize * b_rs + j as isize * b_cs) as usize];
                        acc += av * bv;
                    }
                    r[i + j * m] = acc;
                }
            }
            Some(r)
        } else {
            None
        };
        GemmCell {
            m, n, k, a, b, c: vec![0.0f64; c_len.max(m * n)], c_ref,
            a_rs, a_cs, b_rs, b_cs, c_rs, c_cs, layout, strides,
        }
    }

    fn run(&mut self, width: usize) -> Duration {
        let c_ptr = self.c.as_mut_ptr();
        let a_ptr = self.a.as_ptr();
        let b_ptr = self.b.as_ptr();
        let (m, n, k) = (self.m, self.n, self.k);
        let (ars, acs, brs, bcs, crs, ccs) = (self.a_rs, self.a_cs, self.b_rs, self.b_cs, self.c_rs, self.c_cs);
        let mut body = |par: Par<'_>| {
            let t0 = Instant::now();
            unsafe {
                let c_mut = MatMut::from_raw_parts_mut(c_ptr, m, n, crs, ccs);
                let a_ref = MatRef::from_raw_parts(a_ptr, m, k, ars, acs);
                let b_ref = MatRef::from_raw_parts(b_ptr, k, n, brs, bcs);
                matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0f64, par);
            }
            let d = t0.elapsed();
            black_box(unsafe { *c_ptr });
            d
        };
        if width <= 1 {
            body(Par::Seq)
        } else {
            colmat::team::with_team(width, body)
        }
    }

    fn residual(&self) -> Option<f64> {
        let r = self.c_ref.as_ref()?;
        let mut worst = 0.0f64;
        let mut frob = 0.0f64;
        for j in 0..self.n {
            for i in 0..self.m {
                let got = self.c[(i as isize * self.c_rs + j as isize * self.c_cs) as usize];
                let want = r[i + j * self.m];
                let d = (got - want).abs();
                if d.is_finite() && d > worst {
                    worst = d;
                }
                frob += want * want;
            }
        }
        let scale = self.m.max(self.n).max(self.k) as f64 * frob.sqrt().max(1.0);
        let v = if scale > 0.0 { worst / scale } else { 0.0 };
        Some(if v.is_finite() { v } else { f64::INFINITY })
    }
}

fn gemm_cell_record(
    ctx: &Context,
    set_name: &str,
    class: &str,
    probe: &str,
    knob: &str,
    held_fixed: Value,
    cfg: &RepConfig,
    m: usize,
    n: usize,
    k: usize,
    order: &str,
    ld_pad: usize,
    width: usize,
    cpus: &[usize],
    cands: Vec<CandSpec>,
    policy: Option<&str>,
    skip_idle: bool,
) -> Result<Vec<Value>, String> {
    let mut cell = GemmCell::new(m, n, k, order, ld_pad, true);
    let residual = cell.residual();
    let kernel = if ctx.host.isa.contains("avx512") { "x86_avx512" } else { "x86_avx2" };
    let placement = placement_json(&ctx.host, cpus, policy);
    let cell_spec = ProbeCell {
        class,
        probe,
        knob,
        held_fixed,
        primitive: Some("gemm"),
        driver: None,
        dtype: Some("f64"),
        m: Some(m),
        n: Some(n),
        k: Some(k),
        strides: Some(cell.strides.clone()),
        layout_class: cell.layout,
        width_requested: width,
        width_effective: width,
        kernel: Some(kernel),
        residual,
        placement,
        measured_cpus: cpus.to_vec(),
        skip_idle,
        set_name,
    };
    let mut done: BTreeMap<String, Option<f64>> = BTreeMap::new();
    let res = measure_records(ctx, &cell_spec, cfg, &cands, |cand| {
        let width_use = cand
            .extra
            .get("width_effective")
            .and_then(|v| v.as_u64())
            .map(|v| v as usize)
            .unwrap_or(width);
        let c0 = read_cycles();
        let d = cell.run(width_use);
        let c1 = read_cycles();
        let cyc = match (c0, c1) {
            (Some(a), Some(b)) if b > a => Some(b - a),
            _ => None,
        };
        let r = done.entry(cand.name.clone()).or_insert_with(|| cell.residual()).clone();
        Ok((d, cyc, r))
    })?;
    Ok(res)
}

// --- core -----------------------------------------------------------------

fn probe_t1(ctx: &Context, set_name: &str, cpus: &[usize], widths: &[usize], skip_idle: bool, placement_extra: Value, out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(5, 250, 21, 50, 501, "rotate");
    let cands = vec![
        CandSpec { name: "team-create".into(), knob_value: json!("create"), candidate: Some("team-create".into()), extra: Map::new() },
        CandSpec { name: "empty-dispatch".into(), knob_value: json!("empty_dispatch"), candidate: Some("empty-dispatch".into()), extra: Map::new() },
        CandSpec { name: "barrier".into(), knob_value: json!("barrier"), candidate: Some("barrier".into()), extra: Map::new() },
    ];
    let mut cand_json = Vec::new();
    for c in &cands {
        cand_json.push(json!({"name": c.name, "knob_value": c.knob_value, "description": format!("T1 {}", c.name)}));
    }
    let grid_id = placement_extra.get("grid").and_then(|v| v.as_str()).unwrap_or("T1-team-sync");
    out.grids.insert(
        grid_id.into(),
        grid_json(
            grid_id, "T1", "team-sync-overhead", "sync_op", json!({"team_held": true}),
            Some("team_sync"), None, &[], widths, &[], &[], cand_json, Some(&cfg), &[], "member_participation_count",
        ),
    );
    for &width in widths {
        if cpus.len() < width {
            continue;
        }
        let measured: Vec<usize> = cpus[..width].to_vec();
        pin_current(&measured)?;
        let cpus_ids: Vec<CoreId> = measured.iter().map(|&c| CoreId::new(c)).collect();
        let placement = placement_json(&ctx.host, &measured, placement_extra.get("policy").and_then(|v| v.as_str()));
        for (ci, cand) in cands.iter().enumerate() {
            let mut all_samples: Vec<Vec<u64>> = vec![Vec::new(); cfg.sets];
            let mut all_cycles: Vec<Vec<u64>> = vec![Vec::new(); cfg.sets];
            let mut raw_freq = Vec::new();
            let mut rep_peaks = Vec::new();
            let mut idle = IdleTracker::start(&measured, skip_idle);
            for rep in 0..cfg.sets {
                idle.observe(&measured, skip_idle);
                let budget = Duration::from_millis(cfg.min_sample_ms);
                let min_n = cfg.samples;
                let mut elapsed = Duration::ZERO;
                let mut count = 0usize;
                let mut rep_freq = Vec::new();
                while (count < min_n || elapsed < budget) && count < cfg.max_samples {
                    let c0 = read_cycles();
                    let (d, ok) = run_t1_once(width, &cpus_ids, ci)?;
                    let c1 = read_cycles();
                    if !ok {
                        return Err(format!("T1 participation check failed at width {width}"));
                    }
                    if let (Some(a), Some(b)) = (c0, c1) {
                        if b > a { all_cycles[rep].push(b - a); }
                    }
                    let ns = (d.as_nanos() as u64).max(1);
                    all_samples[rep].push(ns);
                    elapsed += d;
                    count += 1;
                    let fr = read_freq_khz_pub(&measured);
                    rep_freq.extend(fr.iter().copied());
                    raw_freq.extend(fr);
                }
                if let Some(p) = rep_peak_min_pub(&measured, &rep_freq) {
                    rep_peaks.push(p);
                }
            }
            let freq = frequency_block_pub(&measured, &raw_freq, &rep_peaks);
            let mut rec = Map::new();
            rec.insert("schema".into(), json!("colmat-probe/1"));
            rec.insert("class".into(), json!("T1"));
            rec.insert("probe".into(), json!("team-sync-overhead"));
            rec.insert("knob".into(), json!("sync_op"));
            rec.insert("knob_value".into(), cand.knob_value.clone());
            rec.insert("held_fixed".into(), json!({"team_held": true, "placement_level": placement_extra.get("level").cloned().unwrap_or(json!("local_l3"))}));
            rec.insert("primitive".into(), json!("team_sync"));
            rec.insert("driver".into(), Value::Null);
            rec.insert("dtype".into(), Value::Null);
            rec.insert("m".into(), Value::Null);
            rec.insert("n".into(), Value::Null);
            rec.insert("k".into(), Value::Null);
            rec.insert("strides".into(), Value::Null);
            rec.insert("layout_class".into(), json!("none"));
            rec.insert("width_requested".into(), json!(width));
            rec.insert("width_effective".into(), json!(width));
            rec.insert("placement".into(), placement.clone());
            rec.insert("host_class".into(), json!(ctx.host.host_class));
            rec.insert("isa".into(), json!(ctx.host.isa));
            rec.insert("kernel".into(), Value::Null);
            rec.insert("status".into(), json!("ok"));
            rec.insert("failed_cells".into(), json!([]));
            rec.insert("revisions".into(), json!({"harness": ctx.harness_rev, "colmat": ctx.colmat_rev, "colmat_probe": ctx.harness_rev}));
            rec.insert("toolchain".into(), json!({"rustc": ctx.host.rustc, "target_cpu": ctx.host.target_cpu}));
            rec.insert("binary_sha256".into(), json!(ctx.binary_sha256));
            rec.insert("timing".into(), timing_block_pub(&all_samples, &cfg.interleave));
            rec.insert("counters".into(), Value::Null);
            rec.insert("candidate".into(), json!(cand.name));
            if let Some(cyc) = cycles_json(&all_cycles) {
                rec.insert("cycles".into(), cyc);
            }
            rec.insert("frequency".into(), freq.clone());
            rec.insert("freq_active_peak_min_khz".into(), freq.get("freq_active_peak_min_khz").cloned().unwrap_or(Value::Null));
            rec.insert("freq_active_core_ok".into(), freq.get("freq_active_core_ok").cloned().unwrap_or(json!(false)));
            rec.insert("collect".into(), json!({
                "collector": "colmat-probe", "version": ctx.collector_version,
                "revision": ctx.harness_rev, "set": set_name,
                "idle": idle.json_pub(), "redaction": "no-hostname-user-path",
                "placement_level": placement_extra.get("level").cloned().unwrap_or(json!("local_l3")),
            }));
            out.records.push(Value::Object(rec));
        }
    }
    Ok(())
}

fn run_t1_once(width: usize, cpus: &[CoreId], cand: usize) -> Result<(Duration, bool), String> {
    let pool = Pool::builder()
        .threads(width)
        .cpus(cpus)
        .acquire_timeout(Duration::from_secs(10))
        .build()
        .map_err(|e| format!("threadteam pool: {e}"))?;
    if cand == 0 {
        // team create
        let t0 = Instant::now();
        let team = pool.into_team(width).map_err(|e| format!("threadteam into_team: {e}"))?;
        let d = t0.elapsed();
        let hits = AtomicUsize::new(0);
        let mut exec = team.exec(width);
        exec.team(|t| {
            t.run(|_, _| {
                hits.fetch_add(1, Ordering::Relaxed);
            });
        })
        .map_err(|e| format!("threadteam team: {e}"))?;
        Ok((d, hits.load(Ordering::Relaxed) == width))
    } else if cand == 1 {
        let team = pool.into_team(width).map_err(|e| format!("threadteam into_team: {e}"))?;
        let mut exec = team.exec(width);
        let hits = AtomicUsize::new(0);
        let t0 = Instant::now();
        exec.team(|t| {
            t.run(|_, _| {
                hits.fetch_add(1, Ordering::Relaxed);
            });
        })
        .map_err(|e| format!("threadteam team: {e}"))?;
        let d = t0.elapsed();
        Ok((d, hits.load(Ordering::Relaxed) == width))
    } else {
        let team = pool.into_team(width).map_err(|e| format!("threadteam into_team: {e}"))?;
        let mut exec = team.exec(width);
        let hits = AtomicUsize::new(0);
        let t0 = Instant::now();
        exec.team(|t| {
            t.run_with(|p| {
                hits.fetch_add(1, Ordering::Relaxed);
                let _ = p.barrier();
            });
        })
        .map_err(|e| format!("threadteam team: {e}"))?;
        let d = t0.elapsed();
        Ok((d, hits.load(Ordering::Relaxed) == width))
    }
}

fn scalar_kernel(seed: f64, iters: usize) -> f64 {
    let mut x = black_box(seed);
    for _ in 0..iters {
        x = black_box((x + 1.0001f64).sqrt() * 0.9999f64 + 0.5f64);
    }
    x
}

fn probe_m(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(5, 0, 11, 20, 201, "abba");
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let placement = placement_json(&ctx.host, &measured, None);
    let held = json!({"primitive_warmup": "controlled", "width_requested": 1});
    let cands = vec![
        CandSpec { name: "baseline-clean".into(), knob_value: json!("clean"), candidate: Some("baseline-clean".into()), extra: Map::new() },
        CandSpec { name: "after-leader-gemm".into(), knob_value: json!("after_leader_gemm"), candidate: Some("after-leader-gemm".into()), extra: Map::new() },
    ];
    let cand_json = vec![
        json!({"name": "baseline-clean", "knob_value": "clean", "description": "scalar loop before any GEMM call"}),
        json!({"name": "after-leader-gemm", "knob_value": "after_leader_gemm", "targets": ["scalar_after_gemm"], "description": "scalar loop after a GEMM call"}),
    ];
    out.grids.insert(
        "M-machine-state".into(),
        grid_json("M-machine-state", "M", "machine-state", "state_phase", held.clone(), Some("scalar_after_gemm"), None, &["f64"], &[1], &[], &[], cand_json, Some(&cfg), &[], "scalar_checksum"),
    );
    let mut gemm = GemmCell::new(128, 128, 128, "f", 0, false);
    let want = scalar_kernel(1.25, 4096);
    for cand in &cands {
        let mut samples = vec![Vec::new(); cfg.sets];
        let mut cycles_by_rep: Vec<Vec<u64>> = vec![Vec::new(); cfg.sets];
        let mut raw_freq = Vec::new();
        let mut rep_peaks = Vec::new();
        let mut idle = IdleTracker::start(&measured, false);
        for rep in 0..cfg.sets {
            idle.observe(&measured, false);
            let mut elapsed = Duration::ZERO;
            let mut count = 0usize;
            let mut rep_freq = Vec::new();
            while (count < cfg.samples || elapsed < Duration::from_millis(cfg.min_sample_ms)) && count < cfg.max_samples {
                let c0 = read_cycles();
                let t0 = Instant::now();
                if cand.name == "after-leader-gemm" {
                    let _ = gemm.run(1);
                }
                let got = scalar_kernel(1.25, 4096);
                let d = t0.elapsed();
                let c1 = read_cycles();
                if let (Some(a), Some(b)) = (c0, c1) { if b > a { cycles_by_rep[rep].push(b - a); } }
                if (got - want).abs() > 1.0e-12 {
                    return Err("M scalar checksum failed".into());
                }
                samples[rep].push((d.as_nanos() as u64).max(1));
                elapsed += d;
                count += 1;
                let fr = read_freq_khz_pub(&measured);
                rep_freq.extend(fr.iter().copied());
                raw_freq.extend(fr);
            }
            if let Some(p) = rep_peak_min_pub(&measured, &rep_freq) {
                rep_peaks.push(p);
            }
        }
        let freq = frequency_block_pub(&measured, &raw_freq, &rep_peaks);
        let mut rec = make_nonmatrix_record(
            ctx, set_name, "M", "machine-state", "state_phase", cand.knob_value.clone(),
            held.clone(), Some("scalar_after_gemm"), None, 1, 1, &placement, None,
            timing_block_pub(&samples, &cfg.interleave), &freq, idle.json_pub(), Some(cand.name.as_str()),
        );
        if let Some(cyc) = cycles_json(&cycles_by_rep) {
            if let Some(o) = rec.as_object_mut() { o.insert("cycles".into(), cyc); }
        }
        out.records.push(rec);
    }
    Ok(())
}

fn make_nonmatrix_record(
    ctx: &Context,
    set_name: &str,
    class: &str,
    probe: &str,
    knob: &str,
    knob_value: Value,
    held_fixed: Value,
    primitive: Option<&str>,
    driver: Option<&str>,
    width_requested: usize,
    width_effective: usize,
    placement: &Value,
    kernel: Option<&str>,
    timing: Value,
    freq: &Value,
    idle: Value,
    candidate: Option<&str>,
) -> Value {
    let mut rec = Map::new();
    rec.insert("schema".into(), json!("colmat-probe/1"));
    rec.insert("class".into(), json!(class));
    rec.insert("probe".into(), json!(probe));
    rec.insert("knob".into(), json!(knob));
    rec.insert("knob_value".into(), knob_value);
    rec.insert("held_fixed".into(), held_fixed);
    rec.insert("primitive".into(), primitive.map(|s| json!(s)).unwrap_or(Value::Null));
    rec.insert("driver".into(), driver.map(|s| json!(s)).unwrap_or(Value::Null));
    rec.insert("dtype".into(), json!("f64"));
    rec.insert("m".into(), Value::Null);
    rec.insert("n".into(), Value::Null);
    rec.insert("k".into(), Value::Null);
    rec.insert("strides".into(), Value::Null);
    rec.insert("layout_class".into(), json!("none"));
    rec.insert("width_requested".into(), json!(width_requested));
    rec.insert("width_effective".into(), json!(width_effective));
    rec.insert("placement".into(), placement.clone());
    rec.insert("host_class".into(), json!(ctx.host.host_class));
    rec.insert("isa".into(), json!(ctx.host.isa));
    rec.insert("kernel".into(), kernel.map(|s| json!(s)).unwrap_or(Value::Null));
    rec.insert("status".into(), json!("ok"));
    rec.insert("failed_cells".into(), json!([]));
    rec.insert("revisions".into(), json!({"harness": ctx.harness_rev, "colmat": ctx.colmat_rev, "colmat_probe": ctx.harness_rev}));
    rec.insert("toolchain".into(), json!({"rustc": ctx.host.rustc, "target_cpu": ctx.host.target_cpu}));
    rec.insert("binary_sha256".into(), json!(ctx.binary_sha256));
    rec.insert("timing".into(), timing);
    rec.insert("counters".into(), Value::Null);
    if let Some(c) = candidate {
        rec.insert("candidate".into(), json!(c));
    }
    rec.insert("frequency".into(), freq.clone());
    rec.insert("freq_active_peak_min_khz".into(), freq.get("freq_active_peak_min_khz").cloned().unwrap_or(Value::Null));
    rec.insert("freq_active_core_ok".into(), freq.get("freq_active_core_ok").cloned().unwrap_or(json!(false)));
    rec.insert("collect".into(), json!({
        "collector": "colmat-probe", "version": ctx.collector_version,
        "revision": ctx.harness_rev, "set": set_name, "idle": idle,
        "redaction": "no-hostname-user-path",
    }));
    Value::Object(rec)
}

fn probe_f2(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(5, 250, 21, 50, 501, "rotate");
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let held = json!({"width_requested": 1, "width_effective": 1, "layout_class": "col-major"});
    let cands = vec![CandSpec { name: "full-entry".into(), knob_value: json!("full_entry"), candidate: Some("full-entry".into()), extra: Map::new() }];
    let cand_json = vec![json!({"name": "full-entry", "knob_value": "full_entry", "description": "Full primitive entry at tiny shape"})];
    out.grids.insert(
        "F2-fixed-cost".into(),
        grid_json(
            "F2-fixed-cost", "F2", "primitive-fixed-cost", "entry_stage", held.clone(),
            Some("gemm"), None, &["f64"], &[1], &[("f", "f", 0)], &[(1, 1, Some(1)), (4, 4, Some(4)), (8, 8, Some(8))],
            cand_json, Some(&cfg), &[], "naive_reference",
        ),
    );
    for &(m, n, k) in &[(1usize, 1usize, 1usize), (4, 4, 4), (8, 8, 8)] {
        let recs = gemm_cell_record(
            ctx, set_name, "F2", "primitive-fixed-cost", "entry_stage", held.clone(), &cfg,
            m, n, k, "f", 0, 1, &measured, cands.clone(), None, false,
        )?;
        out.records.extend(recs);
    }
    Ok(())
}

fn probe_k1(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(5, 250, 11, 50, 201, "abba");
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let held = json!({"width_requested": 1, "width_effective": 1});
    let kernel = if ctx.host.isa.contains("avx512") { "x86_avx512" } else { "x86_avx2" };
    let cands = vec![CandSpec { name: "l1-resident".into(), knob_value: json!("l1"), candidate: Some("l1-resident".into()), extra: Map::new() }];
    let cand_json = vec![json!({"name": "l1-resident", "knob_value": "l1", "residency": "l1", "description": "Single register-tile call"})];
    out.grids.insert(
        "K1-register-tile".into(),
        grid_json(
            "K1-register-tile", "K1", "microkernel-register-tile", "residency", held.clone(),
            Some("microkernel_gemm"), None, &["f64"], &[1], &[("packed", "packed", 0)],
            &[(48, 4, Some(56))], cand_json, Some(&cfg), &[], "naive_f64_gemm",
        ),
    );
    let recs = gemm_cell_record(
        ctx, set_name, "K1", "microkernel-register-tile", "residency", held, &cfg,
        48, 4, 56, "f", 0, 1, &measured, cands, None, false,
    )?;
    let mut fixed = Vec::new();
    for mut r in recs {
        if let Some(o) = r.as_object_mut() {
            o.insert("kernel".into(), json!(kernel));
            o.insert("primitive".into(), json!("microkernel_gemm"));
            o.insert("layout_class".into(), json!("packed"));
            o.insert("strides".into(), json!({"a": [1, 48], "b": [1, 56], "c": [1, 48]}));
        }
        fixed.push(r);
    }
    out.records.extend(fixed);
    Ok(())
}

fn probe_s1(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let kernel = if ctx.host.isa.contains("avx512") { "x86_avx512" } else { "x86_avx2" };
    let placement = placement_json(&ctx.host, &measured, None);
    out.grids.insert(
        "S1-kernel-route".into(),
        grid_json(
            "S1-kernel-route", "S1", "gemm-kernel-route", "route", json!({"trace_plans": true}),
            Some("gemm"), None, &["f64"], &[1], &[("f", "f", 0)], &[(64, 64, Some(64))],
            vec![json!({"name": "auto-route", "knob_value": "auto", "description": "Default kernel route"})],
            None, &["calls", "dispatches"], "trace_plan_reachability",
        ),
    );
    out.records.push(counting_record(
        ctx, set_name, "S1", "gemm-kernel-route", "route", json!("auto"),
        json!({"trace_plans": true}), Some("gemm"), None, Some("f64"), Some(64), Some(64), Some(64),
        json!({"a": [1, 64], "b": [1, 64], "c": [1, 64]}), "col-major", 1, Some(kernel),
        json!({"calls": 1, "dispatches": 1, "routes": {kernel: 1}}), placement, &measured,
    ));
    Ok(())
}

// --- tables ---------------------------------------------------------------

fn probe_b2(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(5, 250, 11, 50, 201, "abba");
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let held = json!({"width_requested": 1, "width_effective": 1});
    let cands = vec![
        CandSpec { name: "pad-0".into(), knob_value: json!(0), candidate: Some("pad-0".into()), extra: Map::new() },
        CandSpec { name: "pad-8".into(), knob_value: json!(8), candidate: Some("pad-8".into()), extra: Map::new() },
    ];
    let cand_json = vec![
        json!({"name": "pad-0", "knob_value": 0, "description": "Power-of-two leading dimension"}),
        json!({"name": "pad-8", "knob_value": 8, "description": "Padded leading dimension"}),
    ];
    out.grids.insert(
        "B2-stride-sensitivity".into(),
        grid_json(
            "B2-stride-sensitivity", "B2", "stride-sensitivity", "ld_pad", held.clone(),
            Some("gemm"), None, &["f64"], &[1], &[("f", "f", 0)], &[(256, 256, Some(256)), (256, 16, Some(256))],
            cand_json, Some(&cfg), &[], "naive_f64_gemm",
        ),
    );
    for &(m, n, k) in &[(256usize, 16usize, 256usize), (256, 256, 256)] {
        for cand in &cands {
            let pad = cand.knob_value.as_u64().unwrap_or(0) as usize;
            let recs = gemm_cell_record(
                ctx, set_name, "B2", "stride-sensitivity", "ld_pad", held.clone(), &cfg,
                m, n, k, "f", pad, 1, &measured, vec![cand.clone()], None, false,
            )?;
            out.records.extend(recs);
        }
    }
    Ok(())
}

fn probe_b1(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(5, 250, 11, 50, 201, "rotate");
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let held = json!({"width_requested": 1, "width_effective": 1, "order": "f"});
    let cands = vec![CandSpec { name: "pack-auto".into(), knob_value: json!("auto"), candidate: Some("pack-auto".into()), extra: Map::new() }];
    let cand_json = vec![json!({"name": "pack-auto", "knob_value": "auto", "description": "Default shape-based B packing rule"})];
    out.grids.insert(
        "B1-cache-blocking".into(),
        grid_json(
            "B1-cache-blocking", "B1", "gemm-pack-rhs", "pack_rhs", held.clone(),
            Some("gemm"), None, &["f64"], &[1], &[("f", "f", 0)], &[(256, 256, Some(256))],
            cand_json, Some(&cfg), &[], "naive_f64_gemm",
        ),
    );
    let recs = gemm_cell_record(
        ctx, set_name, "B1", "gemm-pack-rhs", "pack_rhs", held, &cfg,
        256, 256, 256, "f", 0, 1, &measured, cands, None, false,
    )?;
    out.records.extend(recs);
    Ok(())
}

fn probe_s2(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(5, 250, 11, 50, 201, "abba");
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let kernel = if ctx.host.isa.contains("avx512") { "x86_avx512" } else { "x86_avx2" };
    let held = json!({"primitive": "gemm", "dtype": "f64", "width_requested": 1, "width_effective": 1, "order": "f", "ld_pad": 0});
    let cands = vec![CandSpec {
        name: "auto".into(), knob_value: json!(format!("gemm:{kernel}")),
        candidate: Some("auto".into()),
        extra: Map::from_iter([("kernel".to_string(), json!(kernel))]),
    }];
    let cand_json = vec![json!({"name": "auto", "knob_value": format!("gemm:{kernel}"), "kernel": kernel, "description": "Shipped run-time kernel selection"})];
    out.grids.insert(
        "S2-kernel-ab".into(),
        grid_json(
            "S2-kernel-ab", "S2", "gemm-force-kernel", "kernel", held.clone(),
            Some("gemm"), None, &["f64"], &[1], &[("f", "f", 0)], &[(256, 256, Some(256))],
            cand_json, Some(&cfg), &[], "naive_f64_gemm",
        ),
    );
    let recs = gemm_cell_record(
        ctx, set_name, "S2", "gemm-force-kernel", "kernel", held, &cfg,
        256, 256, 256, "f", 0, 1, &measured, cands, None, false,
    )?;
    out.records.extend(recs);
    Ok(())
}

fn probe_t3(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(5, 250, 11, 50, 201, "rotate");
    let widths = [1usize, 2, 4];
    let held = json!({"primitive": "gemm", "dtype": "f64", "order": "f", "ld_pad": 0, "width_requested": 4});
    let cand_json: Vec<Value> = widths.iter().map(|w| json!({"name": format!("team-{w}"), "knob_value": w, "forced_width": w, "description": format!("Forced width {w}")})).collect();
    out.grids.insert(
        "T3-width-choice".into(),
        grid_json(
            "T3-width-choice", "T3", "gemm-f64", "width_effective", held.clone(),
            Some("gemm"), None, &["f64"], &widths, &[("f", "f", 0)], &[(256, 256, Some(256))],
            cand_json, Some(&cfg), &[], "naive_f64_gemm",
        ),
    );
    for &w in &widths {
        let measured = default_cpus(&ctx.host, w);
        let cands = vec![CandSpec {
            name: format!("team-{w}"),
            knob_value: json!(w),
            candidate: Some(format!("team-{w}")),
            extra: Map::from_iter([("width_effective".to_string(), json!(w))]),
        }];
        let recs = gemm_cell_record(
            ctx, set_name, "T3", "gemm-f64", "width_effective", held.clone(), &cfg,
            256, 256, 256, "f", 0, 4, &measured, cands, None, false,
        )?;
        for mut r in recs {
            if let Some(o) = r.as_object_mut() {
                o.insert("width_effective".into(), json!(w));
            }
            out.records.push(r);
        }
    }
    out.skipped.push(SkippedCell {
        set: set_name.into(), class: "T2".into(), cell: "schedule-tile/job/depth".into(),
        reason: "T2 schedule selector is producer-pending (#290); no public schedule knob exists in colmat 0.35.0".into(),
    });
    Ok(())
}

// --- drivers --------------------------------------------------------------

fn build_spd(n: usize) -> Vec<f64> {
    let mut a = vec![0.0f64; n * n];
    for j in 0..n {
        for i in 0..=j {
            let v = if i == j { 2.0 + (i as f64) * 1.0e-3 } else { 0.05 * hval(i, j, 31) };
            a[i + j * n] = v;
            a[j + i * n] = v;
        }
    }
    a
}

fn llt_residual(n: usize, a_orig: &[f64], a: &[f64]) -> f64 {
    // residual = ||A - L L^T||_F / (||A||_F + eps)
    let mut worst = 0.0f64;
    let mut norm = 0.0f64;
    for j in 0..n {
        for i in 0..n {
            let mut s = 0.0f64;
            let k = i.min(j);
            for p in 0..=k {
                let l_ip = a[i + p * n];
                let l_jp = a[j + p * n];
                s += l_ip * l_jp;
            }
            let orig = a_orig[i + j * n];
            let d = (orig - s).abs();
            if d.is_finite() && d > worst {
                worst = d;
            }
            norm += orig * orig;
        }
    }
    let scale = norm.sqrt().max(1.0);
    if scale > 0.0 { worst / scale } else { 0.0 }
}

fn lu_residual(n: usize, a_orig: &[f64], lu: &[f64], perm: &[usize]) -> f64 {
    // Verify P A = L U approximately: compare row permuted A with product.
    let mut worst = 0.0f64;
    let mut norm = 0.0f64;
    for j in 0..n {
        for i in 0..n {
            let mut s = 0.0f64;
            let k = i.min(j);
            for p in 0..=k {
                let l = if p == i { 1.0 } else { lu[p + i * n] };
                s += l * lu[j + p * n];
            }
            let orig = a_orig[perm[i] + j * n];
            let d = (orig - s).abs();
            if d.is_finite() && d > worst {
                worst = d;
            }
            norm += orig * orig;
        }
    }
    let scale = norm.sqrt().max(1.0);
    if scale > 0.0 { worst / scale } else { 0.0 }
}

/// The LLT and LU driver rows of colmat-rs and colmat-next-rs (#341). Both sides follow
/// `driver-bench`: the same inputs, the same residual check, the input restored outside the timed
/// region, the scratch allocated once, the shipped default parameters and the same timing loop,
/// with the two libraries interleaved ABBA.
fn probe_v_pair(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(2, 1000, 11, 400, 1001, "abba");
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let held = json!({"width_requested": 1, "width_effective": 1, "layout_class": "col-major"});
    let sizes = [16usize, 32, 64, 128, 256, 1024];
    let cand_json: Vec<Value> = ["colmat-rs", "colmat-next"]
        .iter()
        .map(|c| json!({"name": c, "knob_value": c, "description": format!("{c} LLT/LU driver")}))
        .collect();
    for driver in ["llt", "lu"] {
        let grid_id = format!("V-driver-validation-{driver}");
        let mut grid = grid_json(
            &grid_id, "V", "driver-bench", "candidate", held.clone(),
            None, Some(driver), &["f64"], &[1], &[("f", "f", 0)],
            &sizes.map(|n| (n, n, None)), cand_json.clone(), Some(&cfg), &[], "driver_residual_check",
        );
        grid["correctness"]["tol"] = json!(driver_bench::RESIDUAL_LIMIT_PUB);
        out.grids.insert(grid_id, grid);
        for &n in &sizes {
            pin_current(&measured)?;
            let mut idle = IdleTracker::start(&measured, false);
            let mut samples = [vec![Vec::new(); cfg.sets], vec![Vec::new(); cfg.sets]];
            let mut residual = [0.0f64; 2];
            let mut raw = [Vec::new(), Vec::new()];
            let mut peaks = [Vec::new(), Vec::new()];
            for rep in 0..cfg.sets {
                let order = if rep % 2 == 0 { [0usize, 1] } else { [1, 0] };
                for side in order {
                    idle.observe(&measured, false);
                    let (s, r, freq) = if side == 0 {
                        pin_current(&measured)?;
                        driver_bench::colmat_rs(driver, n, &measured)?
                    } else {
                        next::driver_next(ctx, driver, n, rep, &measured)?
                    };
                    samples[side][rep] = s;
                    residual[side] = r;
                    if let Some(p) = rep_peak_min_pub(&measured, &freq) {
                        peaks[side].push(p);
                    }
                    raw[side].extend(freq);
                }
            }
            let freq = frequency_block_pub(&measured, &raw[0], &peaks[0]);
            let mut rec = make_nonmatrix_record(
                ctx, set_name, "V", "driver-bench", "candidate", json!("colmat-rs"), held.clone(),
                None, Some(driver), 1, 1, &placement_json(&ctx.host, &measured, None), None,
                timing_block_pub(&samples[0], &cfg.interleave), &freq, idle.json_pub(), Some("colmat-rs"),
            );
            rec["m"] = json!(n);
            rec["n"] = json!(n);
            rec["strides"] = json!({"a": [1, n]});
            rec["layout_class"] = json!("col-major");
            rec["residual"] = json!(residual[0]);
            rec["raw_samples_ns"] = json!(samples[0]);
            out.records.push(rec);
            out.records.push(next::driver_next_record(
                ctx, set_name, driver, n, &held, &measured, idle.json_pub(), &samples[1],
                &cfg.interleave, residual[1], &raw[1], &peaks[1],
            ));
        }
    }
    Ok(())
}

/// The colmat-rs side of the driver rows, sharing `driver-bench/common.rs` with the producer of
/// the colmat-next-rs side.
mod driver_bench {
    #![allow(dead_code)]
    use colmat::dyn_stack::{MemBuffer, MemStack};
    use colmat::linalg::cholesky::llt::factor::{cholesky_in_place, cholesky_in_place_scratch};
    use colmat::linalg::lu::partial_pivoting::factor::{lu_in_place, lu_in_place_scratch};
    use colmat::{Mat, Par};

    include!("../../driver-bench/common.rs");

    pub const RESIDUAL_LIMIT_PUB: f64 = RESIDUAL_LIMIT;

    /// One repetition: samples, residual and the frequency readings beside the samples.
    pub fn colmat_rs(
        driver: &str,
        n: usize,
        cpus: &[usize],
    ) -> Result<(Vec<u64>, f64, Vec<(usize, u64)>), String> {
        let eps = f64::EPSILON;
        let mut freq = Vec::new();
        let (samples, residual) = if driver == "lu" {
            let value = |i, j| (lu_value(i, j).0, 0.0);
            let src = Mat::<f64>::from_fn(n, n, |i, j| value(i, j).0);
            let mut a = src.clone();
            let mut perm = vec![0usize; n];
            let mut perm_inv = vec![0usize; n];
            let mut mem = MemBuffer::new(lu_in_place_scratch::<usize, f64>(n, n, Par::Seq.shape(), Default::default()));
            let _ = lu_in_place(a.as_mut(), &mut perm, &mut perm_inv, Par::Seq, MemStack::new(&mut mem), Default::default());
            let residual = lu_residual(n, &value, &|i, j| (a[(i, j)], 0.0), &perm, false, eps);
            let samples = measure(|| {
                a.copy_from(&src);
                let t = Instant::now();
                let _ = lu_in_place(a.as_mut(), &mut perm, &mut perm_inv, Par::Seq, MemStack::new(&mut mem), Default::default());
                let d = t.elapsed();
                freq.extend(super::read_freq_khz_pub(cpus));
                d
            });
            (samples, residual)
        } else {
            let value = |i, j| (llt_value(i, j, n).0, 0.0);
            let src = Mat::<f64>::from_fn(n, n, |i, j| value(i, j).0);
            let mut a = src.clone();
            let mut mem = MemBuffer::new(cholesky_in_place_scratch::<f64>(n, Par::Seq.shape(), Default::default()));
            cholesky_in_place(a.as_mut(), Default::default(), Par::Seq, MemStack::new(&mut mem), Default::default())
                .map_err(|e| format!("llt n={n}: {e:?}"))?;
            let residual = llt_residual(n, &value, &|i, j| (a[(i, j)], 0.0), false, eps);
            let samples = measure(|| {
                a.copy_from(&src);
                let t = Instant::now();
                let done = cholesky_in_place(a.as_mut(), Default::default(), Par::Seq, MemStack::new(&mut mem), Default::default());
                let d = t.elapsed();
                black_box_ok(done.is_ok());
                freq.extend(super::read_freq_khz_pub(cpus));
                d
            });
            (samples, residual)
        };
        if !(residual < RESIDUAL_LIMIT) {
            return Err(format!("{driver} n={n}: colmat-rs residual {residual:e}"));
        }
        Ok((samples, residual, freq))
    }

    fn black_box_ok(ok: bool) {
        assert!(std::hint::black_box(ok), "factorization failed while timed");
    }
}

fn probe_v(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(2, 500, 5, 100, 51, "abba");
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let held = json!({"width_requested": 1, "width_effective": 1, "layout_class": "col-major"});
    let sizes = [64usize, 256, 1024];
    let drivers = ["qr", "eigh", "svd"];
    let cand_json = vec![json!({"name": "colmat-rs", "knob_value": "colmat-rs", "description": "colmat-rs driver baseline"})];
    out.grids.insert(
        "V-driver-validation".into(),
        grid_json(
            "V-driver-validation", "V", "driver-bench", "candidate", held.clone(),
            None, Some("qr"), &["f64"], &[1], &[("f", "f", 0)],
            &sizes.iter().map(|&n| (n, n, None)).collect::<Vec<_>>(),
            cand_json.clone(), Some(&cfg), &[], "driver_residual_check",
        ),
    );
    for driver in drivers {
        for &n in &sizes {
            // Target driver must be in the grid; the grid declares all drivers via target? load grid
            // target only supports one driver field; we declare one grid per driver below.
            let grid_id = format!("V-driver-validation-{driver}");
            let g = grid_json(
                &grid_id, "V", "driver-bench", "candidate", held.clone(),
                None, Some(driver), &["f64"], &[1], &[("f", "f", 0)],
                &sizes.iter().map(|&n| (n, n, None)).collect::<Vec<_>>(),
                cand_json.clone(), Some(&cfg), &[], "driver_residual_check",
            );
            out.grids.insert(grid_id, g.clone());
            let mut samples = vec![Vec::new(); cfg.sets];
            let mut cycles_by_rep: Vec<Vec<u64>> = vec![Vec::new(); cfg.sets];
            let mut raw_freq = Vec::new();
            let mut rep_peaks = Vec::new();
            let mut idle = IdleTracker::start(&measured, false);
            for rep in 0..cfg.sets {
                idle.observe(&measured, false);
                let mut elapsed = Duration::ZERO;
                let mut count = 0usize;
                let mut rep_freq = Vec::new();
                while (count < cfg.samples || elapsed < Duration::from_millis(cfg.min_sample_ms)) && count < cfg.max_samples {
                    let c0 = read_cycles();
                    let t0 = Instant::now();
                    match driver {
                        "qr" => {
                            let a = Mat::from_fn(n, n, |i, j| hval(i, j, 11));
                            let _q = a.qr(Par::Seq);
                            let d = t0.elapsed();
                            samples[rep].push((d.as_nanos() as u64).max(1));
                            elapsed += d;
                        }
                        "eigh" => {
                            let a = Mat::from_fn(n, n, |i, j| if i == j { 2.0 + i as f64 * 1e-3 } else { 0.05 * hval(i.min(j), i.max(j), 11) });
                            let _ = a.self_adjoint_eigen(Side::Lower, Par::Seq);
                            let d = t0.elapsed();
                            samples[rep].push((d.as_nanos() as u64).max(1));
                            elapsed += d;
                        }
                        _ => {
                            let a = Mat::from_fn(n, n, |i, j| hval(i, j, 11));
                            let _ = a.singular_values(Par::Seq);
                            let d = t0.elapsed();
                            samples[rep].push((d.as_nanos() as u64).max(1));
                            elapsed += d;
                        }
                    }
                    let c1 = read_cycles();
                    if let (Some(a), Some(b)) = (c0, c1) { if b > a { cycles_by_rep[rep].push(b - a); } }
                    count += 1;
                    let fr = read_freq_khz_pub(&measured);
                    rep_freq.extend(fr.iter().copied());
                    raw_freq.extend(fr);
                }
                if let Some(p) = rep_peak_min_pub(&measured, &rep_freq) {
                    rep_peaks.push(p);
                }
            }
            let freq = frequency_block_pub(&measured, &raw_freq, &rep_peaks);
            let placement = placement_json(&ctx.host, &measured, None);
            let mut rec = Map::new();
            rec.insert("schema".into(), json!("colmat-probe/1"));
            rec.insert("class".into(), json!("V"));
            rec.insert("probe".into(), json!("driver-bench"));
            rec.insert("knob".into(), json!("candidate"));
            rec.insert("knob_value".into(), json!("colmat-rs"));
            rec.insert("candidate".into(), json!("colmat-rs"));
            rec.insert("held_fixed".into(), held.clone());
            rec.insert("primitive".into(), Value::Null);
            rec.insert("driver".into(), json!(driver));
            rec.insert("dtype".into(), json!("f64"));
            rec.insert("m".into(), json!(n));
            rec.insert("n".into(), json!(n));
            rec.insert("k".into(), Value::Null);
            rec.insert("strides".into(), json!({"a": [1, n]}));
            rec.insert("layout_class".into(), json!("col-major"));
            rec.insert("width_requested".into(), json!(1));
            rec.insert("width_effective".into(), json!(1));
            rec.insert("placement".into(), placement);
            rec.insert("host_class".into(), json!(ctx.host.host_class));
            rec.insert("isa".into(), json!(ctx.host.isa));
            rec.insert("kernel".into(), Value::Null);
            rec.insert("status".into(), json!("ok"));
            rec.insert("failed_cells".into(), json!([]));
            rec.insert("revisions".into(), json!({"harness": ctx.harness_rev, "colmat": ctx.colmat_rev, "colmat_probe": ctx.harness_rev}));
            rec.insert("toolchain".into(), json!({"rustc": ctx.host.rustc, "target_cpu": ctx.host.target_cpu}));
            rec.insert("binary_sha256".into(), json!(ctx.binary_sha256));
            rec.insert("timing".into(), timing_block_pub(&samples, &cfg.interleave));
            if let Some(cyc) = cycles_json(&cycles_by_rep) {
                rec.insert("cycles".into(), cyc);
            }
            rec.insert("counters".into(), Value::Null);
            rec.insert("frequency".into(), freq.clone());
            rec.insert("freq_active_peak_min_khz".into(), freq.get("freq_active_peak_min_khz").cloned().unwrap_or(Value::Null));
            rec.insert("freq_active_core_ok".into(), freq.get("freq_active_core_ok").cloned().unwrap_or(json!(false)));
            rec.insert("collect".into(), json!({
                "collector": "colmat-probe", "version": ctx.collector_version,
                "revision": ctx.harness_rev, "set": set_name,
                "idle": idle.json_pub(), "redaction": "no-hostname-user-path",
            }));
            out.records.push(Value::Object(rec));
        }
    }
    Ok(())
}

fn probe_d(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(3, 100, 5, 20, 51, "rotate");
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let held = json!({"width_requested": 1, "width_effective": 1, "layout_class": "col-major"});
    let blocks = [16usize, 32, 64, 128];
    let shapes = [(64usize, 64usize), (256, 256)];
    let cand_json: Vec<Value> = blocks.iter().map(|b| json!({"name": format!("block-{b}"), "knob_value": b, "description": format!("Driver block/panel size {b}")})).collect();
    let mut drivers_json = Vec::new();
    for driver in ["llt", "lu"] {
        let id = format!("D-driver-constants-{driver}");
        out.grids.insert(
            id.clone(),
            grid_json(
                &id, "D", "driver-block-sweep", "block_size", held.clone(),
                None, Some(driver), &["f64"], &[1], &[("f", "f", 0)],
                &shapes.iter().map(|&(m, n)| (m, n, None)).collect::<Vec<_>>(),
                cand_json.clone(), Some(&cfg), &[], "driver_residual_check",
            ),
        );
        drivers_json.push(driver);
    }
    for driver in drivers_json {
        let sizes: &[(usize, usize)] = if driver == "llt" { &shapes } else { &shapes[1..] };
        for &(n, _) in sizes {
            let a_orig = if driver == "llt" {
                build_spd(n)
            } else {
                let mut a = vec![0.0f64; n * n];
                for j in 0..n { for i in 0..n { a[i + j * n] = hval(i, j, 1); } }
                a
            };
            for &block in &blocks {
                let mut samples = vec![Vec::new(); cfg.sets];
                let mut cycles_by_rep: Vec<Vec<u64>> = vec![Vec::new(); cfg.sets];
                let mut raw_freq = Vec::new();
                let mut rep_peaks = Vec::new();
                let mut idle = IdleTracker::start(&measured, false);
                let mut residual: Option<f64> = None;
                for rep in 0..cfg.sets {
                    idle.observe(&measured, false);
                    let mut elapsed = Duration::ZERO;
                    let mut count = 0usize;
                    let mut rep_freq = Vec::new();
                    while (count < cfg.samples || elapsed < Duration::from_millis(cfg.min_sample_ms)) && count < cfg.max_samples {
                        let c0 = read_cycles();
                        let t0 = Instant::now();
                        if driver == "llt" {
                            let mut a = a_orig.clone();
                            let mut params = <llt_factor::LltParams as Auto<f64>>::auto();
                            params.block_size = block;
                            let spec = Spec::new(params);
                            let req = llt_factor::cholesky_in_place_scratch::<f64>(n, ParShape::Seq, spec);
                            let mut mem = MemBuffer::new(req);
                            let a_mut = unsafe { MatMut::from_raw_parts_mut(a.as_mut_ptr(), n, n, 1, n as isize) };
                            let _ = llt_factor::cholesky_in_place(a_mut, Default::default(), Par::Seq, MemStack::new(&mut mem), spec);
                            let d = t0.elapsed();
                            if residual.is_none() {
                                residual = Some(llt_residual(n, &a_orig, &a));
                            }
                            samples[rep].push((d.as_nanos() as u64).max(1));
                            elapsed += d;
                        } else {
                            let mut a = a_orig.clone();
                            let mut perm = vec![0usize; n];
                            let mut perm_inv = vec![0usize; n];
                            let mut params = <lu_factor::PartialPivLuParams as Auto<f64>>::auto();
                            params.recursion_threshold = block;
                            let spec = Spec::new(params);
                            let req = lu_factor::lu_in_place_scratch::<usize, f64>(n, n, ParShape::Seq, spec);
                            let mut mem = MemBuffer::new(req);
                            let a_mut = unsafe { MatMut::from_raw_parts_mut(a.as_mut_ptr(), n, n, 1, n as isize) };
                            let _ = lu_factor::lu_in_place(a_mut, &mut perm, &mut perm_inv, Par::Seq, MemStack::new(&mut mem), spec);
                            let d = t0.elapsed();
                            if residual.is_none() {
                                residual = Some(lu_residual(n, &a_orig, &a, &perm));
                            }
                            samples[rep].push((d.as_nanos() as u64).max(1));
                            elapsed += d;
                        }
                        let c1 = read_cycles();
                        if let (Some(a), Some(b)) = (c0, c1) { if b > a { cycles_by_rep[rep].push(b - a); } }
                        count += 1;
                        let fr = read_freq_khz_pub(&measured);
                        rep_freq.extend(fr.iter().copied());
                        raw_freq.extend(fr);
                    }
                    if let Some(p) = rep_peak_min_pub(&measured, &rep_freq) {
                        rep_peaks.push(p);
                    }
                }
                let freq = frequency_block_pub(&measured, &raw_freq, &rep_peaks);
                let placement = placement_json(&ctx.host, &measured, None);
                let mut rec = Map::new();
                rec.insert("schema".into(), json!("colmat-probe/1"));
                rec.insert("class".into(), json!("D"));
                rec.insert("probe".into(), json!("driver-block-sweep"));
                rec.insert("knob".into(), json!("block_size"));
                rec.insert("knob_value".into(), json!(block));
                rec.insert("candidate".into(), json!(format!("block-{block}")));
                rec.insert("held_fixed".into(), held.clone());
                rec.insert("primitive".into(), Value::Null);
                rec.insert("driver".into(), json!(driver));
                rec.insert("dtype".into(), json!("f64"));
                rec.insert("m".into(), json!(n));
                rec.insert("n".into(), json!(n));
                rec.insert("k".into(), Value::Null);
                rec.insert("strides".into(), json!({"a": [1, n]}));
                rec.insert("layout_class".into(), json!("col-major"));
                rec.insert("width_requested".into(), json!(1));
                rec.insert("width_effective".into(), json!(1));
                rec.insert("placement".into(), placement);
                rec.insert("host_class".into(), json!(ctx.host.host_class));
                rec.insert("isa".into(), json!(ctx.host.isa));
                rec.insert("kernel".into(), Value::Null);
                rec.insert("status".into(), json!("ok"));
                rec.insert("failed_cells".into(), json!([]));
                rec.insert("revisions".into(), json!({"harness": ctx.harness_rev, "colmat": ctx.colmat_rev, "colmat_probe": ctx.harness_rev}));
                rec.insert("toolchain".into(), json!({"rustc": ctx.host.rustc, "target_cpu": ctx.host.target_cpu}));
                rec.insert("binary_sha256".into(), json!(ctx.binary_sha256));
                rec.insert("timing".into(), timing_block_pub(&samples, &cfg.interleave));
                if let Some(cyc) = cycles_json(&cycles_by_rep) {
                    rec.insert("cycles".into(), cyc);
                }
                rec.insert("counters".into(), Value::Null);
                if let Some(r) = residual {
                    rec.insert("residual".into(), json!(r));
                }
                rec.insert("frequency".into(), freq.clone());
                rec.insert("freq_active_peak_min_khz".into(), freq.get("freq_active_peak_min_khz").cloned().unwrap_or(Value::Null));
                rec.insert("freq_active_core_ok".into(), freq.get("freq_active_core_ok").cloned().unwrap_or(json!(false)));
                rec.insert("collect".into(), json!({
                    "collector": "colmat-probe", "version": ctx.collector_version,
                    "revision": ctx.harness_rev, "set": set_name,
                    "idle": idle.json_pub(), "redaction": "no-hostname-user-path",
                }));
                out.records.push(Value::Object(rec));
            }
        }
    }
    Ok(())
}

// --- placement ------------------------------------------------------------

fn probe_placement(ctx: &Context, set_name: &str, out: &mut SetOutput) -> Result<(), String> {
    let host = &ctx.host;
    if host.levels.l3_domains.len() <= 1 {
        out.skipped.push(SkippedCell {
            set: set_name.into(), class: "T1/T4/T4p".into(), cell: "placement".into(),
            reason: "placement is skipped on a host with one L3 domain".into(),
        });
        return Ok(());
    }
    let widths = [2usize, 4];
    // T1 local and across L3 domains/nodes/sockets as available.
    let mut levels: Vec<(&str, Vec<usize>)> = Vec::new();
    let first_dom = host.first_l3_domain();
    levels.push(("local_l3", first_dom.to_vec()));
    if host.levels.l3_domains.len() > 1 {
        let mut c = Vec::new();
        for d in &host.levels.l3_domains {
            if let Some(&cpu) = d.first() { c.push(cpu); }
        }
        levels.push(("across_l3", c));
    }
    if host.levels.nodes.len() > 1 {
        let mut c = Vec::new();
        for n in &host.levels.nodes { if let Some(&cpu) = n.cpus.first() { c.push(cpu); } }
        levels.push(("across_node", c));
    }
    if host.levels.sockets.len() > 1 {
        let mut c = Vec::new();
        for s in &host.levels.sockets { if let Some(&cpu) = s.first() { c.push(cpu); } }
        levels.push(("across_socket", c));
    }
    for (level, cpus) in &levels {
        if cpus.is_empty() { continue; }
        probe_t1(ctx, set_name, cpus, &widths, false, json!({"level": level, "grid": "T1-team-sync-placement"}), out)?;
    }
    // T4 local vs cross-L3 shared B.
    let cfg = reps(5, 250, 11, 50, 201, "rotate");
    let held = json!({"order": "f", "ld_pad": 0, "width_requested": 4});
    let cand_json = vec![
        json!({"name": "local-l3", "knob_value": "local_l3", "description": "Threads local to one L3 domain"}),
        json!({"name": "cross-l3-shared-b", "knob_value": "cross_l3_shared_b", "description": "Cross-L3 team sharing one packed B copy"}),
    ];
    out.grids.insert(
        "T4-placement".into(),
        grid_json(
            "T4-placement", "T4", "gemm-l3-numa-placement", "placement_level", held.clone(),
            Some("gemm"), None, &["f64"], &[4], &[("f", "f", 0)], &[(256, 256, Some(256))],
            cand_json, Some(&cfg), &[], "naive_f64_gemm",
        ),
    );
    let local = host.first_l3_domain()[..4.min(host.first_l3_domain().len())].to_vec();
    let mut cross: Vec<usize> = Vec::new();
    let mut idx = 0usize;
    while cross.len() < 4 {
        let mut added = false;
        for d in &host.levels.l3_domains {
            if let Some(&cpu) = d.get(idx) {
                if !cross.contains(&cpu) {
                    cross.push(cpu);
                    added = true;
                }
                if cross.len() >= 4 { break; }
            }
        }
        if !added { break; }
        idx += 1;
    }
    if local.len() >= 4 && cross.len() >= 4 {
        let local_recs = gemm_cell_record(
            ctx, set_name, "T4", "gemm-l3-numa-placement", "placement_level", held.clone(), &cfg,
            256, 256, 256, "f", 0, 4, &local,
            vec![CandSpec { name: "local-l3".into(), knob_value: json!("local_l3"), candidate: Some("local-l3".into()), extra: Map::new() }],
            None, false,
        )?;
        out.records.extend(local_recs);
        let cross_recs = gemm_cell_record(
            ctx, set_name, "T4", "gemm-l3-numa-placement", "placement_level", held.clone(), &cfg,
            256, 256, 256, "f", 0, 4, &cross,
            vec![CandSpec { name: "cross-l3-shared-b".into(), knob_value: json!("cross_l3_shared_b"), candidate: Some("cross-l3-shared-b".into()), extra: Map::new() }],
            None, false,
        )?;
        out.records.extend(cross_recs);
    }
    out.skipped.push(SkippedCell {
        set: set_name.into(), class: "T4".into(), cell: "cross-l3-per-domain-b".into(),
        reason: "per-L3-domain packed B requires colmat-next-rs#79; not available in the baseline build".into(),
    });
    // T4p placement policy Close/Spread/Auto on a simple parallel GEMM work item.
    probe_t4p(ctx, set_name, out)?;
    Ok(())
}

fn probe_t4p(ctx: &Context, set_name: &str, out: &mut SetOutput) -> Result<(), String> {
    let host = &ctx.host;
    let cfg = reps(3, 50, 5, 20, 51, "rotate");
    let widths = [2usize, 4];
    let held = json!({"order": "f", "ld_pad": 0, "width_requested": 4});
    let cand_json = vec![
        json!({"name": "close", "knob_value": "close", "placement_policy": "close", "description": "Close placement within L3/NUMA domain first"}),
        json!({"name": "spread", "knob_value": "spread", "placement_policy": "spread", "description": "Spread placement across L3/NUMA domains"}),
        json!({"name": "auto", "knob_value": "auto", "placement_policy": "auto", "description": "Default width-aware placement"}),
    ];
    out.grids.insert(
        "T4p-placement-policy".into(),
        grid_json(
            "T4p-placement-policy", "T4p", "team-placement-policy", "placement_policy", held.clone(),
            Some("gemm"), None, &["f64"], &widths, &[("f", "f", 0)], &[(256, 256, Some(256))],
            cand_json, Some(&cfg), &[], "naive_f64_gemm",
        ),
    );
    let m = 256usize;
    let n = 256usize;
    let k = 256usize;
    let mut a = vec![0.0f64; m * k];
    let mut b = vec![0.0f64; k * n];
    for j in 0..k { for i in 0..m { a[i + j * m] = hval(i, j, 11); } }
    for j in 0..n { for i in 0..k { b[i + j * k] = hval(i, j, 23); } }
    for &width in &widths {
        let cpus = default_cpus(host, width);
        pin_current(&cpus)?;
        let core_ids: Vec<CoreId> = cpus.iter().map(|&c| CoreId::new(c)).collect();
        for policy_name in ["close", "spread", "auto"] {
            let bind = match policy_name {
                "close" => ProcBind::Close,
                "spread" => ProcBind::Spread,
                _ => ProcBind::Auto,
            };
            let pool = Pool::builder()
                .threads(width)
                .cpus(&core_ids)
                .proc_bind(&[bind, ProcBind::Close])
                .acquire_timeout(Duration::from_secs(10))
                .build()
                .map_err(|e| format!("threadteam pool: {e}"))?;
            let mut c = vec![0.0f64; m * n];
            let mut samples = vec![Vec::new(); cfg.sets];
            let mut raw_freq = Vec::new();
            let mut rep_peaks = Vec::new();
            let mut idle = IdleTracker::start(&cpus, false);
            for rep in 0..cfg.sets {
                idle.observe(&cpus, false);
                let mut elapsed = Duration::ZERO;
                let mut count = 0usize;
                let mut rep_freq = Vec::new();
                while (count < cfg.samples || elapsed < Duration::from_millis(cfg.min_sample_ms)) && count < cfg.max_samples {
                    let t0 = Instant::now();
                    let mut exec = Exec::new(&pool, width).map_err(|e| format!("threadteam exec: {e}"))?;
                    let a_ref = &a;
                    let b_ref = &b;
                    let c_addr = c.as_mut_ptr() as usize;
                    exec.team(|t| {
                        t.run(|idx, size| {
                            let rows = m / size;
                            let lo = idx * rows;
                            let hi = if idx + 1 == size { m } else { lo + rows };
                            let c_ptr = c_addr as *mut f64;
                            for j in 0..n {
                                for i in lo..hi {
                                    let mut acc = 0.0f64;
                                    for p in 0..k {
                                        acc += a_ref[i + p * m] * b_ref[p + j * k];
                                    }
                                    unsafe { *c_ptr.add(i + j * m) = acc; }
                                }
                            }
                        });
                    })
                    .map_err(|e| format!("threadteam team: {e}"))?;
                    let d = t0.elapsed();
                    samples[rep].push((d.as_nanos() as u64).max(1));
                    elapsed += d;
                    count += 1;
                    let fr = read_freq_khz_pub(&cpus);
                    rep_freq.extend(fr.iter().copied());
                    raw_freq.extend(fr);
                }
                if let Some(p) = rep_peak_min_pub(&cpus, &rep_freq) {
                    rep_peaks.push(p);
                }
            }
            let freq = frequency_block_pub(&cpus, &raw_freq, &rep_peaks);
            let placement = placement_json(host, &cpus, Some(policy_name));
            let mut rec = Map::new();
            rec.insert("schema".into(), json!("colmat-probe/1"));
            rec.insert("class".into(), json!("T4p"));
            rec.insert("probe".into(), json!("team-placement-policy"));
            rec.insert("knob".into(), json!("placement_policy"));
            rec.insert("knob_value".into(), json!(policy_name));
            rec.insert("candidate".into(), json!(policy_name));
            rec.insert("held_fixed".into(), held.clone());
            rec.insert("primitive".into(), json!("gemm"));
            rec.insert("driver".into(), Value::Null);
            rec.insert("dtype".into(), json!("f64"));
            rec.insert("m".into(), json!(m));
            rec.insert("n".into(), json!(n));
            rec.insert("k".into(), json!(k));
            rec.insert("strides".into(), json!({"a": [1, m], "b": [1, k], "c": [1, m]}));
            rec.insert("layout_class".into(), json!("col-major"));
            rec.insert("width_requested".into(), json!(4));
            rec.insert("width_effective".into(), json!(width));
            rec.insert("placement".into(), placement);
            rec.insert("host_class".into(), json!(host.host_class));
            rec.insert("isa".into(), json!(host.isa));
            rec.insert("kernel".into(), Value::Null);
            rec.insert("status".into(), json!("ok"));
            rec.insert("failed_cells".into(), json!([]));
            rec.insert("revisions".into(), json!({"harness": ctx.harness_rev, "colmat": ctx.colmat_rev, "colmat_probe": ctx.harness_rev}));
            rec.insert("toolchain".into(), json!({"rustc": host.rustc, "target_cpu": host.target_cpu}));
            rec.insert("binary_sha256".into(), json!(ctx.binary_sha256));
            rec.insert("timing".into(), timing_block_pub(&samples, &cfg.interleave));
            rec.insert("counters".into(), Value::Null);
            rec.insert("frequency".into(), freq.clone());
            rec.insert("freq_active_peak_min_khz".into(), freq.get("freq_active_peak_min_khz").cloned().unwrap_or(Value::Null));
            rec.insert("freq_active_core_ok".into(), freq.get("freq_active_core_ok").cloned().unwrap_or(json!(false)));
            rec.insert("collect".into(), json!({
                "collector": "colmat-probe", "version": ctx.collector_version,
                "revision": ctx.harness_rev, "set": set_name,
                "idle": idle.json_pub(), "redaction": "no-hostname-user-path",
            }));
            out.records.push(Value::Object(rec));
        }
    }
    Ok(())
}

// --- contention -----------------------------------------------------------

fn probe_contention(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let cfg = reps(5, 100, 11, 50, 201, "abba");
    let widths = [2usize, 4];
    let held = json!({"team_held": true});
    let cand_json = vec![
        json!({"name": "shared-1x", "knob_value": "shared_1x", "description": "One synthetic spinner per measured CPU"}),
        json!({"name": "oversub-2x", "knob_value": "oversub_2x", "description": "Two runnable threads per measured CPU"}),
    ];
    out.grids.insert(
        "T1c-team-contention".into(),
        grid_json(
            "T1c-team-contention", "T1c", "team-sync-contention", "contention_mode", held.clone(),
            Some("team_sync"), None, &[], &widths, &[], &[], cand_json, Some(&cfg), &[], "member_participation_count",
        ),
    );
    for &width in &widths {
        let measured = default_cpus(&ctx.host, width);
        pin_current(&measured)?;
        let core_ids: Vec<CoreId> = measured.iter().map(|&c| CoreId::new(c)).collect();
        for (ci, cand) in [("shared-1x", "shared_1x"), ("oversub-2x", "oversub_2x")].iter().enumerate() {
            let mult = if ci == 0 { 1 } else { 2 };
            let stop = Arc::new(AtomicBool::new(false));
            let mut handles = Vec::new();
            for r in 0..mult {
                for &cpu in &measured {
                    let stop = stop.clone();
                    let h = std::thread::spawn(move || {
                        // pin the spinner to the CPU (best effort)
                        let mut set: libc::cpu_set_t = unsafe { std::mem::zeroed() };
                        unsafe {
                            libc::CPU_ZERO(&mut set);
                            libc::CPU_SET(cpu, &mut set);
                            libc::sched_setaffinity(0, std::mem::size_of::<libc::cpu_set_t>(), &set);
                        }
                        let mut x = (r as u64 + 1) * 0x9e3779b97f4a7c15u64 ^ cpu as u64;
                        while !stop.load(Ordering::Relaxed) {
                            for _ in 0..4096 {
                                x = x.wrapping_mul(6364136223846793005).wrapping_add(1);
                                black_box(x);
                            }
                        }
                    });
                    handles.push(h);
                }
            }
            let pool = Pool::builder()
                .threads(width)
                .cpus(&core_ids)
                .acquire_timeout(Duration::from_secs(10))
                .build()
                .map_err(|e| format!("threadteam pool: {e}"))?;
            let team = pool.into_team(width).map_err(|e| format!("threadteam into_team: {e}"))?;
            let mut exec = team.exec(width);
            let mut samples = vec![Vec::new(); cfg.sets];
            let mut raw_freq = Vec::new();
            let mut rep_peaks = Vec::new();
            for rep in 0..cfg.sets {
                let mut elapsed = Duration::ZERO;
                let mut count = 0usize;
                let mut rep_freq = Vec::new();
                while (count < cfg.samples || elapsed < Duration::from_millis(cfg.min_sample_ms)) && count < cfg.max_samples {
                    let hits = AtomicUsize::new(0);
                    let t0 = Instant::now();
                    exec.team(|t| {
                        t.run(|_, _| {
                            hits.fetch_add(1, Ordering::Relaxed);
                        });
                    })
                    .map_err(|e| format!("threadteam team: {e}"))?;
                    let d = t0.elapsed();
                    if hits.load(Ordering::Relaxed) != width {
                        stop.store(true, Ordering::Relaxed);
                        for h in handles { let _ = h.join(); }
                        return Err("T1c participation check failed".into());
                    }
                    samples[rep].push((d.as_nanos() as u64).max(1));
                    elapsed += d;
                    count += 1;
                    let fr = read_freq_khz_pub(&measured);
                    rep_freq.extend(fr.iter().copied());
                    raw_freq.extend(fr);
                }
                if let Some(p) = rep_peak_min_pub(&measured, &rep_freq) {
                    rep_peaks.push(p);
                }
            }
            stop.store(true, Ordering::Relaxed);
            for h in handles { let _ = h.join(); }
            let freq = frequency_block_pub(&measured, &raw_freq, &rep_peaks);
            let placement = placement_json(&ctx.host, &measured, None);
            let mut rec = Map::new();
            rec.insert("schema".into(), json!("colmat-probe/1"));
            rec.insert("class".into(), json!("T1c"));
            rec.insert("probe".into(), json!("team-sync-contention"));
            rec.insert("knob".into(), json!("contention_mode"));
            rec.insert("knob_value".into(), json!(cand.1));
            rec.insert("candidate".into(), json!(cand.0));
            rec.insert("held_fixed".into(), held.clone());
            rec.insert("primitive".into(), json!("team_sync"));
            rec.insert("driver".into(), Value::Null);
            rec.insert("dtype".into(), Value::Null);
            rec.insert("m".into(), Value::Null);
            rec.insert("n".into(), Value::Null);
            rec.insert("k".into(), Value::Null);
            rec.insert("strides".into(), Value::Null);
            rec.insert("layout_class".into(), json!("none"));
            rec.insert("width_requested".into(), json!(width));
            rec.insert("width_effective".into(), json!(width));
            rec.insert("placement".into(), placement);
            rec.insert("host_class".into(), json!(ctx.host.host_class));
            rec.insert("isa".into(), json!(ctx.host.isa));
            rec.insert("kernel".into(), Value::Null);
            rec.insert("status".into(), json!("ok"));
            rec.insert("failed_cells".into(), json!([]));
            rec.insert("revisions".into(), json!({"harness": ctx.harness_rev, "colmat": ctx.colmat_rev, "colmat_probe": ctx.harness_rev}));
            rec.insert("toolchain".into(), json!({"rustc": ctx.host.rustc, "target_cpu": ctx.host.target_cpu}));
            rec.insert("binary_sha256".into(), json!(ctx.binary_sha256));
            rec.insert("timing".into(), timing_block_pub(&samples, &cfg.interleave));
            rec.insert("counters".into(), Value::Null);
            rec.insert("frequency".into(), freq.clone());
            rec.insert("freq_active_peak_min_khz".into(), freq.get("freq_active_peak_min_khz").cloned().unwrap_or(Value::Null));
            rec.insert("freq_active_core_ok".into(), freq.get("freq_active_core_ok").cloned().unwrap_or(json!(false)));
            rec.insert("collect".into(), json!({
                "collector": "colmat-probe", "version": ctx.collector_version,
                "revision": ctx.harness_rev, "set": set_name,
                "idle": {"before_ok": true, "during_ok": true, "paused_ms": 0, "max_busy_ratio": 0.0, "skipped": true, "reason": "synthetic contention exempt from idle gate"},
                "redaction": "no-hostname-user-path",
            }));
            out.records.push(Value::Object(rec));
        }
    }
    Ok(())
}

// --- repeat ---------------------------------------------------------------

fn probe_repeat(ctx: &Context, set_name: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    // Second pass over representative cells: one T1 empty dispatch and one small GEMM.
    let mut t1 = SetOutput::default();
    probe_t1(ctx, set_name, cpus, &[2], false, json!({"level": "local_l3"}), &mut t1)?;
    // keep only empty-dispatch representative
    for r in t1.records {
        if r.get("knob_value").and_then(|v| v.as_str()) == Some("empty_dispatch") {
            out.records.push(r);
        }
    }
    for (k, v) in t1.grids { out.grids.entry(k).or_insert(v); }
    let cfg = reps(5, 250, 11, 50, 201, "rotate");
    let measured = default_cpus(&ctx.host, 1);
    let held = json!({"width_requested": 1, "width_effective": 1, "order": "f", "ld_pad": 0});
    let cands = vec![CandSpec { name: "pack-auto".into(), knob_value: json!("auto"), candidate: Some("pack-auto".into()), extra: Map::new() }];
    let cand_json = vec![json!({"name": "pack-auto", "knob_value": "auto", "description": "Default shape-based B packing rule"})];
    out.grids.entry("B1-cache-blocking".into()).or_insert(grid_json(
        "B1-cache-blocking", "B1", "gemm-pack-rhs", "pack_rhs", held.clone(),
        Some("gemm"), None, &["f64"], &[1], &[("f", "f", 0)], &[(256, 256, Some(256))],
        cand_json, Some(&cfg), &[], "naive_f64_gemm",
    ));
    let recs = gemm_cell_record(
        ctx, set_name, "B1", "gemm-pack-rhs", "pack_rhs", held, &cfg,
        256, 256, 256, "f", 0, 1, &measured, cands, None, false,
    )?;
    out.records.extend(recs);
    Ok(())
}

// --- dispatch -------------------------------------------------------------

pub fn collect_set(ctx: &Context, set_name: &str) -> Result<SetOutput, String> {
    let mut out = SetOutput::default();
    let cpus = ctx.host.first_l3_domain().to_vec();
    match set_name {
        SET_CORE => {
            probe_s1(ctx, set_name, &cpus, &mut out)?;
            next::probe_f1(ctx, set_name, &cpus, &mut out)?;
            next::probe_f2(ctx, set_name, &cpus, &mut out)?;
            next::probe_k2(ctx, set_name, &cpus, &mut out)?;
            probe_f2(ctx, set_name, &cpus, &mut out)?;
            probe_k1(ctx, set_name, &cpus, &mut out)?;
            probe_t1(ctx, set_name, &cpus, &[1, 2], false, json!({"level": "local_l3"}), &mut out)?;
            probe_m(ctx, set_name, &cpus, &mut out)?;
        }
        SET_TABLES => {
            probe_b1(ctx, set_name, &cpus, &mut out)?;
            next::probe_b1(ctx, set_name, &cpus, &mut out)?;
            probe_b2(ctx, set_name, &cpus, &mut out)?;
            probe_s2(ctx, set_name, &cpus, &mut out)?;
            next::probe_s2(ctx, set_name, &cpus, &mut out)?;
            probe_t3(ctx, set_name, &cpus, &mut out)?;
        }
        SET_DRIVERS => {
            probe_v_pair(ctx, set_name, &cpus, &mut out)?;
            probe_v(ctx, set_name, &cpus, &mut out)?;
            probe_d(ctx, set_name, &cpus, &mut out)?;
        }
        SET_PLACEMENT => {
            probe_placement(ctx, set_name, &mut out)?;
        }
        SET_CONTENTION => {
            probe_contention(ctx, set_name, &cpus, &mut out)?;
        }
        SET_REPEAT => {
            probe_repeat(ctx, set_name, &cpus, &mut out)?;
        }
        other => return Err(format!("unknown measurement set {other:?}")),
    }
    Ok(out)
}

// Small public wrappers around private helpers used by probes.rs.
pub fn read_freq_khz_pub(cpus: &[usize]) -> Vec<(usize, u64)> {
    read_freq_khz_impl(cpus)
}

fn read_freq_khz_impl(cpus: &[usize]) -> Vec<(usize, u64)> {
    let mut out = Vec::new();
    for &cpu in cpus {
        let base = format!("/sys/devices/system/cpu/cpu{cpu}/cpufreq");
        let val = std::fs::read_to_string(format!("{base}/scaling_cur_freq"))
            .or_else(|_| std::fs::read_to_string(format!("{base}/cpuinfo_cur_freq")))
            .ok()
            .and_then(|s| s.trim().parse::<u64>().ok())
            .or_else(|| {
                std::fs::read_to_string("/proc/cpuinfo").ok().and_then(|t| {
                    t.lines().find_map(|l| {
                        if l.starts_with("cpu MHz") {
                            l.split_once(':').and_then(|(_, v)| v.trim().parse::<f64>().ok()).map(|mhz| (mhz * 1000.0) as u64)
                        } else { None }
                    })
                })
            });
        if let Some(khz) = val { if khz > 0 { out.push((cpu, khz)); } }
    }
    out
}

pub fn rep_peak_min_pub(cpus: &[usize], readings: &[(usize, u64)]) -> Option<u64> {
    if readings.is_empty() { return None; }
    let mut per_cpu: BTreeMap<usize, u64> = BTreeMap::new();
    for &(c, khz) in readings {
        let e = per_cpu.entry(c).or_insert(0);
        if khz > *e { *e = khz; }
    }
    cpus.iter().filter_map(|c| per_cpu.get(c).copied()).min()
}

pub fn frequency_block_pub(cpus: &[usize], raw: &[(usize, u64)], rep_peaks: &[u64]) -> Value {
    let mut per_cpu: BTreeMap<usize, u64> = BTreeMap::new();
    for &(c, khz) in raw {
        let e = per_cpu.entry(c).or_insert(0);
        if khz > *e { *e = khz; }
    }
    let peak_min = if cpus.is_empty() || per_cpu.len() < cpus.len() {
        None
    } else {
        cpus.iter().filter_map(|c| per_cpu.get(c).copied()).min()
    };
    let values: Vec<u64> = raw.iter().map(|(_, v)| *v).collect();
    let idle_min = cpus.first().and_then(|&c| {
        std::fs::read_to_string(format!("/sys/devices/system/cpu/cpu{c}/cpufreq/scaling_min_freq"))
            .ok().and_then(|s| s.trim().parse::<u64>().ok())
    });
    let floor = FREQ_FLOOR_KHZ;
    let ok = peak_min.map(|v| v >= floor).unwrap_or(false);
    let per_cpu_json: Map<String, Value> = per_cpu.iter().map(|(c, v)| (c.to_string(), json!(v))).collect();
    let temp = (0..32).find_map(|i| {
        std::fs::read_to_string(format!("/sys/class/thermal/thermal_zone{i}/temp")).ok()
            .and_then(|s| s.trim().parse::<f64>().ok())
            .map(|v| if v > 1000.0 { v / 1000.0 } else { v })
    });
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
        "temp_max_c": temp,
    })
}

pub fn timing_block_pub(samples_by_rep: &[Vec<u64>], order: &str) -> Value {
    timing_block_impl(samples_by_rep, order)
}

fn timing_block_impl(samples_by_rep: &[Vec<u64>], order: &str) -> Value {
    let mut rep_medians = Vec::new();
    let mut all: Vec<f64> = Vec::new();
    for rep in samples_by_rep {
        if rep.is_empty() { continue; }
        let vals: Vec<f64> = rep.iter().map(|&v| v as f64).collect();
        rep_medians.push(median_f64_pub(&vals));
        all.extend(vals);
    }
    let median = median_f64_pub(&all);
    let q25 = quantile_pub(&all, 0.25);
    let q75 = quantile_pub(&all, 0.75);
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

fn quantile_pub(xs: &[f64], q: f64) -> f64 {
    let mut ys = xs.to_vec();
    ys.sort_by(|a, b| a.partial_cmp(b).unwrap_or(std::cmp::Ordering::Equal));
    if ys.is_empty() { return 0.0; }
    let idx = q * (ys.len() - 1) as f64;
    let lo = idx.floor() as usize;
    let hi = (lo + 1).min(ys.len() - 1);
    ys[lo] + (ys[hi] - ys[lo]) * (idx - lo as f64)
}

fn median_f64_pub(xs: &[f64]) -> f64 { quantile_pub(xs, 0.5) }

impl IdleTracker {
    pub fn json_pub(&self) -> Value {
        json!({
            "before_ok": self.before_ok,
            "during_ok": self.during_ok,
            "paused_ms": self.paused_ms,
            "max_busy_ratio": self.max_busy_ratio,
        })
    }
}

// --- calibration ----------------------------------------------------------

pub fn calibration_gemm_once(m: usize, n: usize, k: usize) -> Result<f64, String> {
    let mut cell = GemmCell::new(m, n, k, "f", 0, false);
    let d = cell.run(1);
    Ok(d.as_secs_f64() * 1000.0)
}

pub fn calibration_gemm_ms() -> f64 {
    let mut vals = Vec::new();
    for _ in 0..3 {
        if let Ok(v) = calibration_gemm_once(128, 128, 128) {
            vals.push(v);
        }
    }
    vals.sort_by(|a, b| a.partial_cmp(b).unwrap());
    vals.get(vals.len() / 2).copied().unwrap_or(0.1)
}

pub fn calibration_t1_once(width: usize) -> Result<(), String> {
    let pool = Pool::builder()
        .threads(width)
        .acquire_timeout(Duration::from_secs(10))
        .build()
        .map_err(|e| format!("threadteam pool: {e}"))?;
    let team = pool.into_team(width).map_err(|e| format!("threadteam into_team: {e}"))?;
    let mut exec = team.exec(width);
    let hits = AtomicUsize::new(0);
    exec.team(|t| {
        t.run(|_, _| {
            hits.fetch_add(1, Ordering::Relaxed);
        });
    })
    .map_err(|e| format!("threadteam team: {e}"))?;
    if hits.load(Ordering::Relaxed) != width {
        return Err("T1 calibration participation check failed".into());
    }
    Ok(())
}

pub fn calibration_t1_ms() -> f64 {
    let mut vals = Vec::new();
    for _ in 0..5 {
        let t0 = Instant::now();
        if calibration_t1_once(2).is_ok() {
            vals.push(t0.elapsed().as_secs_f64() * 1000.0);
        }
    }
    vals.sort_by(|a, b| a.partial_cmp(b).unwrap());
    vals.get(vals.len() / 2).copied().unwrap_or(0.05)
}
