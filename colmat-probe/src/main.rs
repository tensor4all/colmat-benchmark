//! `colmat-probe`: one-command probe collection for Linux hosts (colmat-benchmark#274).
//!
//! `collect --sets core,tables` measures the selected sets, writes one self-contained bundle
//! `probe-<hostclass>-<date>.tar.zst`, and prints a redacted summary. `collect --plan` prints the
//! cells and an estimated time per set from a short calibration. `collect --show` prints the
//! bundle metadata. `--resume` skips completed sets and resumes the unfinished one.

mod host;
mod measure;
mod next;
mod probes;

use host::HostInfo;
use measure::{current_affinity, pin_current, Context, RepConfig, SetOutput, SkippedCell};
use serde_json::{json, Map, Value};
use sha2::{Digest, Sha256};
use std::collections::BTreeMap;
use std::fs;
use std::io::Write;
use std::path::{Path, PathBuf};
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};

const VERSION: &str = env!("CARGO_PKG_VERSION");

struct Args {
    sets: Vec<String>,
    plan: bool,
    show: bool,
    resume: bool,
    out: Option<PathBuf>,
    topology: Option<PathBuf>,
    bundle: Option<PathBuf>,
}

fn parse_args() -> Result<Args, String> {
    let mut args = std::env::args().skip(1).collect::<Vec<_>>();
    if args.first().map(|s| s == "collect").unwrap_or(false) {
        args.remove(0);
    }
    let mut out = Args {
        sets: Vec::new(),
        plan: false,
        show: false,
        resume: false,
        out: None,
        topology: None,
        bundle: None,
    };
    let mut i = 0;
    while i < args.len() {
        match args[i].as_str() {
            "--sets" => {
                i += 1;
                let v = args.get(i).ok_or("--sets needs a value")?;
                out.sets = v
                    .split(',')
                    .map(|s| s.trim().to_owned())
                    .filter(|s| !s.is_empty())
                    .collect();
            }
            "--plan" => out.plan = true,
            "--show" => out.show = true,
            "--resume" => out.resume = true,
            "--out" => {
                i += 1;
                out.out = Some(PathBuf::from(args.get(i).ok_or("--out needs a value")?));
            }
            "--topology" => {
                i += 1;
                out.topology = Some(PathBuf::from(args.get(i).ok_or("--topology needs a value")?));
            }
            "--bundle" => {
                i += 1;
                out.bundle = Some(PathBuf::from(args.get(i).ok_or("--bundle needs a value")?));
            }
            "-h" | "--help" => {
                println!("usage: colmat-probe collect [--sets core,tables,drivers,placement,contention,repeat] [--plan] [--show] [--resume] [--out DIR] [--topology FILE] [--bundle FILE]");
                std::process::exit(0);
            }
            other => return Err(format!("unknown argument {other}")),
        }
        i += 1;
    }
    if out.sets.is_empty() {
        out.sets = probes::valid_sets().iter().map(|s| (*s).to_owned()).collect();
    }
    for s in &out.sets {
        if !probes::valid_sets().contains(&s.as_str()) {
            return Err(format!(
                "unknown set {s:?}; expected one of {}",
                probes::valid_sets().join(",")
            ));
        }
    }
    Ok(out)
}

fn sha256_bytes(data: &[u8]) -> String {
    let mut h = Sha256::new();
    h.update(data);
    format!("{:x}", h.finalize())
}

fn sha256_file(path: &Path) -> String {
    fs::read(path).map(|b| sha256_bytes(&b)).unwrap_or_else(|_| "0".repeat(64))
}

fn utc_date() -> String {
    let secs = SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_secs()).unwrap_or(0);
    let days = (secs / 86400) as i64;
    // Civil from days (Howard Hinnant).
    let z = days + 719468;
    let era = if z >= 0 { z } else { z - 146096 } / 146097;
    let doe = (z - era * 146097) as u64;
    let yoe = (doe - doe / 1460 + doe / 36524 - doe / 146096) / 365;
    let y = yoe as i64 + era * 400;
    let doy = doe - (365 * yoe + yoe / 4 - yoe / 100);
    let mp = (5 * doy + 2) / 153;
    let d = doy - (153 * mp + 2) / 5 + 1;
    let m = if mp < 10 { mp + 3 } else { mp - 9 };
    let y = if m <= 2 { y + 1 } else { y };
    format!("{y:04}{m:02}{d:02}")
}

fn execution_identity(ctx: &Context) -> Value {
    json!({
        "collector": "colmat-probe",
        "version": ctx.collector_version,
        "harness_rev": ctx.harness_rev,
        "colmat_rev": ctx.colmat_rev,
        "binary_sha256": ctx.binary_sha256,
        "host_class": ctx.host.host_class,
        "colmat_next_rev": next::NEXT_REV,
        "producer_binaries": producer_binaries(ctx),
    })
}

fn producer_binaries(ctx: &Context) -> Value {
    json!(ctx.producers.as_ref().map(|p| p.sha256.clone()).unwrap_or_default())
}

fn load_set_file(path: &Path, expected_identity: &Value) -> Result<SetOutput, String> {
    let text = fs::read_to_string(path).map_err(|e| format!("read {}: {e}", path.display()))?;
    let v: Value = serde_json::from_str(&text).map_err(|e| format!("parse {}: {e}", path.display()))?;
    let identity = v
        .get("execution_identity")
        .ok_or_else(|| format!("{}: checkpoint has no execution_identity; refusing unverified resume", path.display()))?;
    if identity != expected_identity {
        return Err(format!(
            "{}: resume execution identity mismatch: checkpoint={identity}, current={expected_identity}",
            path.display()
        ));
    }
    let mut out = SetOutput::default();
    if let Some(recs) = v.get("records").and_then(|r| r.as_array()) {
        out.records = recs.clone();
    }
    if let Some(grids) = v.get("grids").and_then(|g| g.as_object()) {
        for (k, val) in grids {
            out.grids.insert(k.clone(), val.clone());
        }
    }
    if let Some(sk) = v.get("skipped").and_then(|s| s.as_array()) {
        for item in sk {
            out.skipped.push(SkippedCell {
                set: item.get("set").and_then(|x| x.as_str()).unwrap_or("").to_owned(),
                class: item.get("class").and_then(|x| x.as_str()).unwrap_or("").to_owned(),
                cell: item.get("cell").and_then(|x| x.as_str()).unwrap_or("").to_owned(),
                reason: item.get("reason").and_then(|x| x.as_str()).unwrap_or("").to_owned(),
            });
        }
    }
    Ok(out)
}

fn save_set_file(path: &Path, out: &SetOutput, identity: &Value) -> Result<(), String> {
    let skipped: Vec<Value> = out
        .skipped
        .iter()
        .map(|s| json!({"set": s.set, "class": s.class, "cell": s.cell, "reason": s.reason}))
        .collect();
    let v = json!({
        "execution_identity": identity,
        "records": out.records,
        "grids": out.grids,
        "skipped": skipped,
    });
    let text = serde_json::to_string_pretty(&v).map_err(|e| e.to_string())?;
    if let Some(parent) = path.parent() {
        fs::create_dir_all(parent).map_err(|e| format!("mkdir: {e}"))?;
    }
    fs::write(path, text).map_err(|e| format!("write {}: {e}", path.display()))
}

fn load_state(out: &Path, expected_identity: &Value) -> Result<Vec<String>, String> {
    let p = out.join("state.json");
    if !p.exists() {
        return Ok(Vec::new());
    }
    let text = fs::read_to_string(&p).map_err(|e| format!("read state: {e}"))?;
    let v: Value = serde_json::from_str(&text).map_err(|e| format!("parse state: {e}"))?;
    let identity = v
        .get("execution_identity")
        .ok_or("state.json has no execution_identity; refusing unverified resume")?;
    if identity != expected_identity {
        return Err(format!(
            "resume execution identity mismatch: state={identity}, current={expected_identity}"
        ));
    }
    let arr = v
        .get("completed_sets")
        .and_then(|a| a.as_array())
        .ok_or("state.json completed_sets must be a list")?;
    let mut completed = Vec::new();
    for item in arr {
        let name = item
            .as_str()
            .ok_or("state.json completed_sets entries must be strings")?;
        completed.push(name.to_owned());
    }
    Ok(completed)
}

fn save_state(out: &Path, completed: &[String], identity: &Value) -> Result<(), String> {
    let v = json!({
        "completed_sets": completed,
        "collector": "colmat-probe",
        "version": VERSION,
        "execution_identity": identity,
    });
    fs::write(out.join("state.json"), serde_json::to_string_pretty(&v).unwrap_or_default())
        .map_err(|e| format!("write state: {e}"))
}

fn calibration() -> (f64, f64) {
    // Short calibration on the host: one tiny GEMM and one team dispatch.
    let mut g = 128usize;
    let _ = &mut g;
    let cell = probes::calibration_gemm_ms();
    let t1 = probes::calibration_t1_ms();
    (cell, t1)
}

fn estimate_plan(host: &HostInfo, sets: &[String], completed: &[String], gemm_ms: f64, t1_ms: f64) -> Value {
    let mut rows = Vec::new();
    for set in sets {
        let mut cells = 0usize;
        let mut skipped: Option<String> = None;
        let mut forced_s2 = None;
        let secs = match set.as_str() {
            "core" => {
                cells = 1 + 3 + 1 + 2 * 3 + 2; // S1, F2, K1, T1(2 widths x 3), M(2)
                let t1_cells = 2 * 3;
                let core_other = 1 + 3 + 1 + 2;
                // F2 (45 cells), K2 (64 cells) at 5 x 0.3 s; F1 counts.
                cells += 16 + 45 + 64;
                let est = (core_other as f64) * 0.4
                    + 109.0 * 5.0 * 0.3 + 5.0
                    + t1_cells as f64 * (5.0 * (50.0f64).max(21.0 * t1_ms)).max(50.0) / 1000.0
                    + (2.0 * 5.0 * 20.0) / 1000.0;
                est
            }
            "tables" => {
                cells = 1 + 2 * 2 + 1 + 3;
                let g = gemm_ms.max(0.05);
                let mut s2 = Vec::new();
                let mut supported_cells = 0;
                for (kernel, knob, supported) in next::s2_kernels(host) {
                    for order in next::S2_ORDERS {
                        for n in next::S2_SIZES {
                            supported_cells += usize::from(supported);
                            s2.push(json!({"producer": "probe_s2", "kernel": kernel, "knob_value": knob,
                                "dtype": "f64", "order": order, "m": n, "n": n, "k": n,
                                "supported": supported}));
                        }
                    }
                }
                forced_s2 = Some(s2);
                // Supported forced kernels and the packing override (12 cells, large shapes).
                let est = (cells as f64) * 5.0 * (11.0 * g).max(50.0) / 1000.0
                    + supported_cells as f64 * 5.0 * 0.3 + 150.0;
                cells += supported_cells + 12;
                est
            }
            "drivers" => {
                cells = 2 * 6 * 2 + 3 * 3 + 2 * 4 + 1 * 4;
                // LLT/LU: both libraries, 2 repetitions of 1 s priming and 0.4 s samples.
                let est = 24.0 * 2.0 * 1.5 + 9.0 * 2.0 * 100.0 / 1000.0 + 12.0 * 3.0 * 20.0 / 1000.0 + 12.0 * gemm_ms * 3.0 / 1000.0;
                est
            }
            "placement" => {
                if host.levels.l3_domains.len() <= 1 {
                    cells = 0;
                    skipped = Some("placement is skipped on a host with one L3 domain".into());
                    0.0
                } else {
                    let levels = 1
                        + if host.levels.l3_domains.len() > 1 { 1 } else { 0 }
                        + if host.levels.nodes.len() > 1 { 1 } else { 0 }
                        + if host.levels.sockets.len() > 1 { 1 } else { 0 };
                    cells = levels * 2 * 3 + 2 + 2 * 3;
                    levels as f64 * 6.0 * 5.0 * 50.0 / 1000.0
                        + 2.0 * 5.0 * (11.0 * gemm_ms).max(50.0) / 1000.0
                        + 6.0 * 3.0 * 50.0 / 1000.0
                }
            }
            "contention" => {
                cells = 2 * 2;
                (cells as f64) * 5.0 * 50.0 / 1000.0
            }
            "repeat" => {
                cells = 2;
                5.0 * 50.0 / 1000.0 + 5.0 * (11.0 * gemm_ms).max(50.0) / 1000.0
            }
            _ => 0.0,
        };
        let done = completed.contains(set);
        let mut row = json!({
            "set": set,
            "cells": cells,
            "estimated_seconds": if done { 0.0 } else { (secs * 10.0).round() / 10.0 },
            "completed": done,
            "skipped": skipped,
        });
        if let Some(s2) = forced_s2 {
            row["forced_s2"] = json!(s2);
        }
        rows.push(row);
    }
    json!({
        "host_class": host.host_class,
        "topology": {
            "sockets": host.topology.socket_count(),
            "nodes": host.topology.node_count(),
            "l3_domains": host.topology.domain_count(),
            "allowed_cpus": host::format_cpu_list(host.all_cpus()),
        },
        "calibration": {"gemm_128_ms": gemm_ms, "t1_dispatch_ms": t1_ms},
        "sets": rows,
        "note": "time is a guide from a short calibration on this host; it is updated as sets finish",
    })
}

fn measure_self_cell(size: usize) -> Result<(f64, f64), String> {
    // Representative cell: GEMM at `size` on one thread, warmed before the first timed sample.
    let _ = probes::calibration_gemm_once(size, size, size)?;
    let sets = 5usize;
    let samples = 7usize;
    let mut reps = Vec::new();
    for _ in 0..sets {
        let mut vals = Vec::new();
        for _ in 0..samples {
            vals.push(probes::calibration_gemm_once(size, size, size)? * 1_000_000.0);
        }
        vals.sort_by(|a, b| a.partial_cmp(b).unwrap());
        reps.push(vals[vals.len() / 2]);
    }
    reps.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let median = reps[reps.len() / 2];
    let spread = reps[reps.len() - 1] - reps[0];
    Ok((median, spread.max(median * 0.08)))
}

fn self_check_json(
    host: &HostInfo,
    sets: &[String],
    start: &[(String, Result<(f64, f64), String>)],
    end: &[(String, Result<(f64, f64), String>)],
    out: &SetOutput,
    extra_errors: &[String],
) -> Value {
    let mut cells = Vec::new();
    let mut flagged = Vec::new();
    let mut comparisons = 0usize;
    for (name, start_res) in start {
        let end_res = end.iter().find(|(n, _)| n == name).map(|(_, r)| r);
        match (start_res, end_res) {
            (Ok((s_med, s_spread)), Some(Ok((e_med, _)))) => {
                comparisons += 1;
                let diff = (e_med - s_med).abs();
                let tol = s_spread.max(s_med * 0.10);
                let flag = diff > tol;
                if flag {
                    flagged.push(json!({"cell": name, "reason": "end median moved beyond start spread", "start_median_ns": s_med, "end_median_ns": e_med, "spread_ns": s_spread}));
                }
                cells.push(json!({
                    "cell": name,
                    "start_median_ns": s_med,
                    "end_median_ns": e_med,
                    "start_spread_ns": s_spread,
                    "relative_drift": if *s_med > 0.0 { (e_med - s_med) / s_med } else { 0.0 },
                    "flagged": flag,
                }));
            }
            (Err(err), _) => flagged.push(json!({
                "cell": name,
                "reason": format!("start self-check failed: {err}"),
            })),
            (Ok(_), None) => flagged.push(json!({
                "cell": name,
                "reason": "end self-check missing for start cell",
            })),
            (Ok(_), Some(Err(err))) => flagged.push(json!({
                "cell": name,
                "reason": format!("end self-check failed: {err}"),
            })),
        }
    }
    for (name, _) in end {
        if !start.iter().any(|(n, _)| n == name) {
            flagged.push(json!({
                "cell": name,
                "reason": "end self-check has no matching start cell",
            }));
        }
    }
    for err in extra_errors {
        flagged.push(json!({"cell": "self-check", "reason": err}));
    }
    if comparisons == 0 {
        flagged.push(json!({
            "cell": "self-check",
            "reason": "self-check produced zero start/end comparisons",
        }));
    }
    // Idle/topology flags from the records themselves.
    let mut idle_flagged = 0usize;
    for r in &out.records {
        if let Some(idle) = r.get("collect").and_then(|c| c.get("idle")) {
            let before = idle.get("before_ok").and_then(|v| v.as_bool()).unwrap_or(true);
            let during = idle.get("during_ok").and_then(|v| v.as_bool()).unwrap_or(true);
            if !before || !during {
                idle_flagged += 1;
            }
        }
    }
    if idle_flagged > 0 {
        flagged.push(json!({"cell": "idle", "reason": format!("{idle_flagged} record(s) saw foreign load on the measured CPUs")}));
    }
    let topology_ok = host.topology.socket_count() >= 1
        && host.topology.node_count() >= 1
        && host.topology.domain_count() >= 1
        && !host.all_cpus().is_empty();
    if !topology_ok {
        flagged.push(json!({"cell": "topology", "reason": "detected topology levels do not partition the allowed CPUs"}));
    }
    if sets.contains(&"placement".to_string()) && host.levels.l3_domains.len() <= 1 && !out.skipped.iter().any(|s| s.reason.contains("one L3 domain")) {
        flagged.push(json!({"cell": "topology", "reason": "placement requested on a one-L3 host without the skip record"}));
    }
    json!({
        "cells": cells,
        "comparisons": comparisons,
        "flagged": flagged,
        "quiet": flagged.is_empty(),
        "topology_ok": topology_ok,
    })
}

/// A grid member is JSON that the importer reads as YAML 1.1, where a float needs a `.` in its
/// mantissa: `serde_json` writes `1e-10`, which YAML reads as a string.
fn grid_text(grid: &Value) -> Result<String, String> {
    let text = serde_json::to_string_pretty(grid).map_err(|e| e.to_string())?;
    Ok(text.replace("\"tol\": 1e-10", "\"tol\": 1.0e-10"))
}

fn write_bundle(
    host: &HostInfo,
    args: &Args,
    completed: &[String],
    resumed: &[String],
    out: &SetOutput,
    self_check: &Value,
    ctx: &Context,
) -> Result<(PathBuf, String, Value), String> {
    let mut records_lines = String::new();
    for r in &out.records {
        records_lines.push_str(&serde_json::to_string(r).map_err(|e| e.to_string())?);
        records_lines.push('\n');
    }
    let mut grids_text: BTreeMap<String, String> = BTreeMap::new();
    for (id, grid) in &out.grids {
        grids_text.insert(format!("grids/{id}.yaml"), grid_text(grid)?);
    }
    let skipped: Vec<Value> = out
        .skipped
        .iter()
        .map(|s| json!({"set": s.set, "class": s.class, "cell": s.cell, "reason": s.reason}))
        .collect();
    let host_json = host.json();
    let mut bundle = json!({
        "schema": "colmat-probe/1",
        "kind": "collect-bundle",
        "bundle_schema_version": 1,
        "content_digest": "0".repeat(64),
        "host": host_json,
        "sets_requested": args.sets,
        "sets_completed": completed,
        "sets_resumed": resumed,
        "record_counts": {
            "total": out.records.len(),
            "by_set": out.records.iter().fold(Map::new(), |mut m, r| {
                let set = r.get("collect").and_then(|c| c.get("set")).and_then(|s| s.as_str()).unwrap_or("unknown");
                let e = m.get(set).and_then(|v| v.as_u64()).unwrap_or(0) + 1;
                m.insert(set.to_owned(), json!(e));
                m
            }),
        },
        "grids": out.grids.keys().cloned().collect::<Vec<_>>(),
        "skipped_cells": skipped,
        "self_check": self_check,
        "revisions": {
            "harness": ctx.harness_rev, "colmat": ctx.colmat_rev, "colmat_probe": ctx.harness_rev,
            "colmat_next": next::NEXT_REV, "t4a_private_gemm_x86": next::B1_REV,
        },
        "producer_binaries": producer_binaries(ctx),
        "toolchain": {"rustc": host.rustc, "target_cpu": host.target_cpu},
        "binary_sha256": ctx.binary_sha256,
        "generated_by": {"name": "colmat-probe", "version": VERSION},
        "redaction": {
            "policy": "no-hostname-user-path",
            "included": ["cpu_model", "caches", "topology", "os", "kernel", "toolchain"],
            "excluded": ["hostname", "username", "paths"],
        },
    });
    // Content digest over the manifest (with content_digest zeroed), records and grids.
    let manifest_for_digest = serde_json::to_string_pretty(&bundle).map_err(|e| e.to_string())?;
    let mut hash_inputs: BTreeMap<String, String> = BTreeMap::new();
    hash_inputs.insert("bundle.json".into(), manifest_for_digest);
    hash_inputs.insert("records.jsonl".into(), records_lines.clone());
    for (p, t) in &grids_text {
        hash_inputs.insert(p.clone(), t.clone());
    }
    let mut h = Sha256::new();
    for (name, body) in &hash_inputs {
        h.update(name.as_bytes());
        h.update([0]);
        h.update(body.as_bytes());
        h.update([0]);
    }
    let digest = format!("{:x}", h.finalize());
    bundle["content_digest"] = json!(digest);
    let bundle_text = serde_json::to_string_pretty(&bundle).map_err(|e| e.to_string())?;

    let out_dir = args.out.clone().unwrap_or_else(|| PathBuf::from("probe-run"));
    fs::create_dir_all(&out_dir).map_err(|e| format!("mkdir: {e}"))?;
    fs::write(out_dir.join("bundle.json"), &bundle_text).map_err(|e| format!("write bundle.json: {e}"))?;

    // Deterministic tar.zst.
    let mut tar_buf: Vec<u8> = Vec::new();
    {
        let mut tar = tar::Builder::new(&mut tar_buf);
        let mut add = |name: &str, body: &[u8]| -> Result<(), String> {
            let mut header = tar::Header::new_gnu();
            header.set_size(body.len() as u64);
            header.set_mode(0o644);
            header.set_mtime(0);
            header.set_cksum();
            tar.append_data(&mut header, name, body).map_err(|e| e.to_string())
        };
        add("bundle.json", bundle_text.as_bytes())?;
        add("records.jsonl", records_lines.as_bytes())?;
        for (p, t) in &grids_text {
            add(p, t.as_bytes())?;
        }
        tar.finish().map_err(|e| e.to_string())?;
    }
    let compressed = zstd::stream::encode_all(&tar_buf[..], 3).map_err(|e| e.to_string())?;
    let bundle_path = match &args.bundle {
        Some(p) => p.clone(),
        None => out_dir.join(format!("probe-{}-{}.tar.zst", host.host_class, utc_date())),
    };
    if let Some(parent) = bundle_path.parent() {
        fs::create_dir_all(parent).map_err(|e| format!("mkdir bundle parent: {e}"))?;
    }
    fs::write(&bundle_path, &compressed).map_err(|e| format!("write bundle: {e}"))?;
    // Put digest into returned bundle value too.
    if let Some(o) = bundle.as_object_mut() {
        o.insert("content_digest".into(), json!(digest));
    }
    Ok((bundle_path, digest, bundle))
}

fn show_bundle(path: &Path) -> Result<(), String> {
    let text = if path.extension().map(|e| e == "zst").unwrap_or(false) {
        let data = fs::read(path).map_err(|e| format!("read bundle: {e}"))?;
        let tar_bytes = zstd::stream::decode_all(&data[..]).map_err(|e| format!("zstd: {e}"))?;
        let mut archive = tar::Archive::new(&tar_bytes[..]);
        let mut found: Option<String> = None;
        for ent in archive.entries().map_err(|e| e.to_string())? {
            let mut ent = ent.map_err(|e| e.to_string())?;
            let p = ent.path().map_err(|e| e.to_string())?.to_string_lossy().to_string();
            if p == "bundle.json" {
                let mut s = String::new();
                use std::io::Read;
                ent.read_to_string(&mut s).map_err(|e| e.to_string())?;
                found = Some(s);
                break;
            }
        }
        found.ok_or("bundle has no bundle.json")?
    } else {
        fs::read_to_string(path).map_err(|e| format!("read bundle: {e}"))?
    };
    println!("{text}");
    Ok(())
}

fn main() {
    if let Err(e) = run() {
        eprintln!("ERROR: {e}");
        std::process::exit(1);
    }
}

fn run() -> Result<(), String> {
    let args = parse_args()?;
    if args.show {
        let path = if let Some(b) = &args.bundle {
            b.clone()
        } else {
            let out = args.out.clone().unwrap_or_else(|| PathBuf::from("probe-run"));
            let p = out.join("bundle.json");
            if p.exists() {
                p
            } else {
                // find a bundle tar.zst in out
                let mut found = None;
                if let Ok(rd) = fs::read_dir(&out) {
                    for ent in rd.flatten() {
                        let name = ent.file_name().to_string_lossy().to_string();
                        if name.starts_with("probe-") && name.ends_with(".tar.zst") {
                            found = Some(ent.path());
                            break;
                        }
                    }
                }
                found.ok_or("no bundle found for --show; pass --bundle FILE or --out DIR")?
            }
        };
        return show_bundle(&path);
    }
    let host = HostInfo::detect(args.topology.as_deref())?;
    if host.target_cpu == "native" {
        return Err("target_cpu='native' is forbidden; collect is a baseline build with run-time dispatch".into());
    }
    let out_dir = args.out.clone().unwrap_or_else(|| PathBuf::from("probe-run"));
    // Actual collection context (also needed to verify resume identity before any work).
    let exe = std::env::current_exe().map_err(|e| format!("current_exe: {e}"))?;
    // `driver-bench/common.rs` reads these; a value left in the environment would change the
    // timing protocol of one side of the driver rows.
    for key in ["BENCH_SIZES", "BENCH_PRIME_MS", "BENCH_MS", "BENCH_MIN_SAMPLES", "BENCH_MAX_SAMPLES", "BENCH_REP"] {
        std::env::remove_var(key);
    }
    // Built before anything is measured, so no build runs beside a measurement.
    let producers = next::Producers::build(&out_dir.join("work"), sha256_file)?;
    let ctx = Context {
        producers: Some(producers),
        host: host.clone(),
        binary_sha256: sha256_file(&exe),
        harness_rev: env!("COLMAT_PROBE_HARNESS_REV").to_owned(),
        colmat_rev: env!("COLMAT_PROBE_COLMAT_REV").to_owned(),
        collector_version: VERSION.to_owned(),
    };
    let identity = execution_identity(&ctx);
    let completed_before = if args.resume { load_state(&out_dir, &identity)? } else { Vec::new() };
    if args.plan {
        let (gemm_ms, t1_ms) = calibration();
        let mut plan = estimate_plan(&host, &args.sets, &completed_before, gemm_ms, t1_ms);
        if let Some(obj) = plan.as_object_mut() {
            obj.insert("execution_identity".into(), identity.clone());
        }
        println!("{}", serde_json::to_string_pretty(&plan).unwrap());
        return Ok(());
    }
    let original_affinity = current_affinity().unwrap_or_else(|_| host.all_cpus().to_vec());
    fs::create_dir_all(out_dir.join("sets")).map_err(|e| format!("mkdir sets: {e}"))?;
    let mut completed: Vec<String> = completed_before.clone();
    let mut resumed: Vec<String> = Vec::new();
    let mut aggregate = SetOutput::default();
    let selected_non_contention = args.sets.iter().any(|s| s != "contention");
    let mut start_cells: Vec<(String, Result<(f64, f64), String>)> = Vec::new();
    let mut end_cells: Vec<(String, Result<(f64, f64), String>)> = Vec::new();
    if selected_non_contention {
        start_cells.push(("gemm.128^3@1".into(), measure_self_cell(128)));
        start_cells.push(("gemm.256^3@1".into(), measure_self_cell(256)));
    }
    for set in &args.sets {
        let set_path = out_dir.join("sets").join(format!("{set}.json"));
        if args.resume && completed_before.contains(set) && set_path.exists() {
            let loaded = load_set_file(&set_path, &identity)?;
            aggregate.merge(loaded);
            if !resumed.contains(set) {
                resumed.push(set.clone());
            }
            eprintln!("resumed set {set}: {} records", aggregate.records.len());
            continue;
        }
        eprintln!("collecting set {set} ...");
        let t0 = Instant::now();
        let out = probes::collect_set(&ctx, set)?;
        save_set_file(&set_path, &out, &identity)?;
        eprintln!("finished set {set}: {} records in {:.1}s", out.records.len(), t0.elapsed().as_secs_f64());
        aggregate.merge(out);
        if !completed.contains(set) {
            completed.push(set.clone());
        }
        save_state(&out_dir, &completed, &identity)?;
        if set == "contention" {
            // contention runs last; self-check end is taken before it when possible
        }
    }
    let mut self_check_errors: Vec<String> = Vec::new();
    if let Err(err) = pin_current(&original_affinity) {
        self_check_errors.push(format!(
            "failed to restore original CPU affinity before terminal self-check: {err}"
        ));
    }
    if selected_non_contention {
        end_cells.push(("gemm.128^3@1".into(), measure_self_cell(128)));
        end_cells.push(("gemm.256^3@1".into(), measure_self_cell(256)));
    }
    let self_check = self_check_json(
        &host,
        &args.sets,
        &start_cells,
        &end_cells,
        &aggregate,
        &self_check_errors,
    );
    let (bundle_path, digest, _bundle) =
        write_bundle(&host, &args, &completed, &resumed, &aggregate, &self_check, &ctx)?;
    println!("host_class: {}", host.host_class);
    println!("sets_completed: {}", completed.join(","));
    println!("records: {}", aggregate.records.len());
    println!("self_check_quiet: {}", self_check.get("quiet").and_then(|v| v.as_bool()).unwrap_or(false));
    println!("content_digest: {digest}");
    println!("bundle: {}", bundle_path.display());
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn grid_tolerance_stays_a_yaml_float() {
        let text = grid_text(&json!({"correctness": {"tol": 1.0e-10}})).unwrap();
        assert!(text.contains("\"tol\": 1.0e-10"), "{text}");
    }

    #[test]
    fn self_check_zero_comparisons_is_not_quiet() {
        let host = HostInfo::detect(None).expect("host detect");
        let out = SetOutput::default();
        let sc = self_check_json(&host, &["core".into()], &[], &[], &out, &[]);
        assert_eq!(sc.get("comparisons").and_then(|v| v.as_u64()), Some(0));
        assert_eq!(sc.get("quiet").and_then(|v| v.as_bool()), Some(false));
        let flagged = sc.get("flagged").and_then(|v| v.as_array()).unwrap();
        assert!(flagged.iter().any(|f| {
            f.get("reason").and_then(|r| r.as_str()).unwrap_or("").contains("zero start/end comparisons")
        }));
    }

    #[test]
    fn self_check_start_failure_is_flagged_not_dropped() {
        let host = HostInfo::detect(None).expect("host detect");
        let out = SetOutput::default();
        let start = vec![("gemm.128^3@1".to_string(), Err("simulated start failure".to_string()))];
        let end = vec![("gemm.128^3@1".to_string(), Ok((100.0, 5.0)))];
        let sc = self_check_json(&host, &["core".into()], &start, &end, &out, &[]);
        assert_eq!(sc.get("quiet").and_then(|v| v.as_bool()), Some(false));
        let flagged = sc.get("flagged").and_then(|v| v.as_array()).unwrap();
        assert!(flagged.iter().any(|f| {
            f.get("reason").and_then(|r| r.as_str()).unwrap_or("").contains("simulated start failure")
        }));
    }

    #[test]
    fn self_check_extra_error_from_pin_restore_is_flagged() {
        let host = HostInfo::detect(None).expect("host detect");
        let out = SetOutput::default();
        let start = vec![("gemm.128^3@1".to_string(), Ok((100.0, 5.0)))];
        let end = vec![("gemm.128^3@1".to_string(), Ok((101.0, 5.0)))];
        let sc = self_check_json(
            &host,
            &["core".into()],
            &start,
            &end,
            &out,
            &["failed to restore original CPU affinity before terminal self-check".into()],
        );
        assert_eq!(sc.get("quiet").and_then(|v| v.as_bool()), Some(false));
        let flagged = sc.get("flagged").and_then(|v| v.as_array()).unwrap();
        assert!(flagged.iter().any(|f| {
            f.get("reason").and_then(|r| r.as_str()).unwrap_or("").contains("restore original CPU affinity")
        }));
    }
}
