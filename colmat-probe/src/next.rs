//! The external producers of the bundle (#341): colmat-next-rs (`next-probes/`: F1, F2, K2,
//! S2 and the LLT/LU driver rows) and the packing override of the kernel crate (`b1-probe/`: B1).
//!
//! They are standalone workspaces because colmat-next-rs patches `t4a-gemm` to a git revision,
//! which in this workspace would also change the colmat baseline that `collect` links. So
//! `collect` builds them with their committed lock files before anything is measured, runs them
//! pinned to the measured CPU, and turns their raw rows into `colmat-probe/1` records. Nothing
//! here re-implements a measurement.

use crate::measure::*;
use crate::probes::{frequency_block_pub, read_freq_khz_pub, rep_peak_min_pub, timing_block_pub};
use serde_json::{json, Map, Value};
use std::collections::BTreeMap;
use std::io::{BufRead, BufReader, Write};
use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};
use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::mpsc::sync_channel;
use std::sync::Mutex;
use std::time::Duration;

/// colmat-next-rs revision: `pins/colmat-next.rev`, checked against the lock file by `build.rs`.
pub const NEXT_REV: &str = env!("COLMAT_PROBE_NEXT_REV");
/// t4a-private-gemm-x86 revision the B1 producer is locked to.
pub const B1_REV: &str = env!("COLMAT_PROBE_B1_REV");

/// The producer lock files this executable was compiled with: `NEXT_REV` and `B1_REV`, which the
/// records carry, were read from them.
const LOCKS: [(&str, &str); 2] = [
    ("next-probes/Cargo.lock", include_str!("../../next-probes/Cargo.lock")),
    ("b1-probe/Cargo.lock", include_str!("../../b1-probe/Cargo.lock")),
];

/// Refuse a checkout whose producer lock files are not the compiled-in ones: `cargo build
/// --locked` would build the revisions of the checkout and the records would name the old ones.
fn verify_locks(root: &Path) -> Result<(), String> {
    for (name, compiled) in LOCKS {
        let path = root.join(name);
        let found = std::fs::read_to_string(&path).map_err(|e| format!("read {name}: {e}"))?;
        if found != compiled {
            return Err(format!(
                "{name} differs from the one this colmat-probe was compiled with \
                 (colmat-next-rs {NEXT_REV}, t4a-private-gemm-x86 {B1_REV}), so the records \
                 would name the wrong revision; rebuild colmat-probe from this checkout \
                 (cargo build --release --locked -p colmat-probe)"
            ));
        }
    }
    Ok(())
}

/// The built producer executables, and where they read their cell files.
#[derive(Clone, Debug)]
pub struct Producers {
    bins: BTreeMap<&'static str, PathBuf>,
    pub sha256: BTreeMap<String, String>,
    work: PathBuf,
}

impl Producers {
    /// `cargo build --release --locked` of every producer. Each feature set is its own build,
    /// as in `scripts/probe_runner.py`: F1 counts with `probe-counters`, S2 and K2 force kernels
    /// with `tuning`, and F2 and the driver rows are timed with neither.
    pub fn build(work: &Path, sha256_file: impl Fn(&Path) -> String) -> Result<Producers, String> {
        let root = Path::new(env!("CARGO_MANIFEST_DIR"))
            .parent()
            .ok_or("colmat-probe has no parent directory")?;
        Producers::build_from(root, work, sha256_file)
    }

    fn build_from(root: &Path, work: &Path, sha256_file: impl Fn(&Path) -> String) -> Result<Producers, String> {
        verify_locks(root)?;
        let mut plan: Vec<(&str, &str, Vec<&'static str>)> = vec![
            ("next-probes", "", vec!["probe_f2", "probe_v"]),
            ("next-probes", "tuning", vec!["probe_k2", "probe_s2"]),
            ("next-probes", "probe-counters", vec!["probe_f1"]),
        ];
        if cfg!(target_arch = "x86_64") {
            plan.push(("b1-probe", "", vec!["probe_b1"]));
        }
        let mut bins = BTreeMap::new();
        let mut sha = BTreeMap::new();
        // `cargo run` sets CARGO; a direct run of the binary may have cargo only in ~/.cargo/bin.
        let cargo = std::env::var_os("CARGO")
            .or_else(|| {
                let home = PathBuf::from(std::env::var_os("HOME")?).join(".cargo/bin/cargo");
                home.is_file().then(|| home.into_os_string())
            })
            .unwrap_or_else(|| "cargo".into());
        for (workspace, features, names) in plan {
            let mut cmd = Command::new(&cargo);
            cmd.args(["build", "--release", "--locked", "--message-format=json-render-diagnostics"])
                .arg("--manifest-path")
                .arg(root.join(workspace).join("Cargo.toml"));
            if !features.is_empty() {
                cmd.args(["--features", features]);
            }
            for name in &names {
                cmd.args(["--bin", name]);
            }
            eprintln!("building {workspace} {} ...", names.join(","));
            let out = cmd
                .stderr(Stdio::inherit())
                .output()
                .map_err(|e| format!("cargo build of {workspace}: {e}"))?;
            if !out.status.success() {
                return Err(format!("cargo build of {workspace} failed ({})", out.status));
            }
            for line in String::from_utf8_lossy(&out.stdout).lines() {
                let Ok(msg) = serde_json::from_str::<Value>(line) else { continue };
                if msg["reason"] != "compiler-artifact" {
                    continue;
                }
                let (Some(target), Some(exe)) = (msg["target"]["name"].as_str(), msg["executable"].as_str()) else {
                    continue;
                };
                if let Some(&name) = names.iter().find(|n| **n == target) {
                    sha.insert(name.to_owned(), sha256_file(Path::new(exe)));
                    bins.insert(name, PathBuf::from(exe));
                }
            }
            if let Some(missing) = names.iter().find(|n| !bins.contains_key(**n)) {
                return Err(format!("cargo build of {workspace} reported no executable for {missing}"));
            }
        }
        std::fs::create_dir_all(work).map_err(|e| format!("mkdir work: {e}"))?;
        Ok(Producers { bins, sha256: sha, work: work.to_path_buf() })
    }

    fn command(&self, name: &str) -> Result<Command, String> {
        let bin = self.bins.get(name).ok_or_else(|| format!("producer {name} was not built"))?;
        Ok(Command::new(bin))
    }
}

/// Run `cmd` (it inherits this thread's affinity) while a thread on the other CPUs samples the
/// frequency of the measured ones.
fn run_sampled(
    ctx: &Context,
    mut cmd: Command,
    measured: &[usize],
) -> Result<(String, Vec<(usize, u64)>), String> {
    let others = sampler_cpus(&ctx.host.levels, measured);
    run_sampled_on(&mut cmd, measured, &others, pin_current, read_freq_khz_pub)
}

fn sampler_cpus(levels: &crate::host::CpuSetLevel, measured: &[usize]) -> Vec<usize> {
    levels.allowed_cpus.iter().copied().filter(|cpu| {
        !measured.contains(cpu) && !levels.l3_domains.iter().chain(&levels.cores).any(|domain| {
            domain.contains(cpu) && domain.iter().any(|c| measured.contains(c))
        })
    }).collect()
}

// Stop ACK is sent after taking the window lock, so no in-flight read can cross into teardown.
fn scoped_output(
    cmd: &mut Command,
    window: &Mutex<Option<Vec<(usize, u64)>>>,
    sampler: &std::thread::Thread,
) -> Result<(std::process::Output, Vec<(usize, u64)>), String> {
    let mut child = cmd.env("COLMAT_PROBE_FREQ_SCOPE", "1")
        .stdin(Stdio::piped()).stdout(Stdio::piped()).stderr(Stdio::inherit())
        .spawn().map_err(|e| format!("producer did not start: {e}"))?;
    let mut input = child.stdin.take().unwrap();
    let reader = BufReader::new(child.stdout.take().unwrap());
    let mut stdout = Vec::new();
    let mut freq = Vec::new();
    let boundaries = (|| -> Result<usize, String> {
        let mut closed = 0;
        for line in reader.split(b'\n') {
            let line = line.map_err(|e| e.to_string())?;
            match line.as_slice() {
                b"colmat-frequency:start" => {
                    if window.lock().unwrap().replace(Vec::new()).is_some() {
                        return Err("nested frequency window".into());
                    }
                    sampler.unpark();
                }
                b"colmat-frequency:stop" => {
                    let raw = window.lock().unwrap().take().ok_or("frequency stop without start")?;
                    freq.extend(raw);
                    closed += 1;
                }
                _ => {
                    stdout.extend(line);
                    stdout.push(b'\n');
                    continue;
                }
            }
            input.write_all(b"ok\n").map_err(|e| e.to_string())?;
        }
        Ok(closed)
    })();
    drop(input);
    if boundaries.is_err() {
        let _ = child.kill();
    }
    let mut output = child.wait_with_output().map_err(|e| e.to_string())?;
    let closed = boundaries?;
    if output.status.success() && (closed == 0 || window.lock().unwrap().is_some()) {
        return Err("producer did not complete its frequency window".into());
    }
    output.stdout = stdout;
    Ok((output, freq))
}

fn run_sampled_on(
    cmd: &mut Command,
    measured: &[usize],
    others: &[usize],
    pin: impl Fn(&[usize]) -> Result<(), String> + Sync,
    read_freq: impl Fn(&[usize]) -> Vec<(usize, u64)> + Sync,
) -> Result<(String, Vec<(usize, u64)>), String> {
    // Refuse single-L3 allocations rather than let the sampler compete for the measured cache.
    if others.is_empty() {
        return Err("frequency sampler has no CPUs outside the measured shared-cache domains".into());
    }
    let stop = AtomicBool::new(false);
    let window = Mutex::new(None::<Vec<(usize, u64)>>);
    let (ready, wait_ready) = sync_channel(0);
    pin(measured)?;
    let (output, freq) = std::thread::scope(|s| {
        let stop = &stop;
        let pin = &pin;
        let window = &window;
        let read_freq = &read_freq;
        let sampler = s.spawn(move || {
            let affinity = pin(others).map_err(|e| format!("frequency sampler affinity on {others:?}: {e}"));
            let pinned = affinity.is_ok();
            if ready.send(affinity).is_err() || !pinned {
                return;
            }
            while !stop.load(Ordering::Relaxed) {
                if let Some(raw) = window.lock().unwrap().as_mut() {
                    raw.extend(read_freq(measured));
                }
                std::thread::park_timeout(Duration::from_millis(20));
            }
        });
        wait_ready.recv().map_err(|_| "frequency sampler did not report affinity")??;
        let output = scoped_output(cmd, window, sampler.thread());
        stop.store(true, Ordering::Relaxed);
        sampler.thread().unpark();
        sampler.join().map_err(|_| "frequency sampler panicked")?;
        output
    })?;
    if !output.status.success() {
        eprintln!("{}", String::from_utf8_lossy(&output.stderr));
        return Err(format!("producer failed ({})", output.status));
    }
    Ok((String::from_utf8_lossy(&output.stdout).into_owned(), freq))
}

fn parse_rows(text: &str) -> Result<Vec<Value>, String> {
    text.lines()
        .filter(|l| !l.trim().is_empty())
        .map(|l| serde_json::from_str(l).map_err(|e| format!("producer row does not parse: {e}")))
        .collect()
}

#[derive(Clone, Copy)]
struct Reps {
    sets: usize,
    prime_ms: u64,
    samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
    interleave: &'static str,
}

impl Reps {
    fn json(&self) -> Value {
        json!({
            "sets": self.sets, "prime_ms": self.prime_ms, "samples": self.samples,
            "min_sample_ms": self.min_sample_ms, "max_samples": self.max_samples,
            "interleave": self.interleave,
        })
    }
}

#[allow(clippy::too_many_arguments)]
fn grid(
    id: &str,
    class: &str,
    probe: &str,
    knob: &str,
    held_fixed: &Value,
    target: Value,
    dtypes: &[&str],
    orders: &[&str],
    shapes: &[(usize, usize, Option<usize>)],
    candidates: Vec<Value>,
    reps: Option<Reps>,
    tol: f64,
    on_failure: &str,
    counters: &[&str],
) -> Value {
    let mut g = grid_json(
        id, class, probe, knob, held_fixed.clone(), None, None, dtypes, &[1],
        &orders.iter().map(|o| (*o, *o, 0)).collect::<Vec<_>>(), shapes, candidates, None, counters,
        "producer_reference",
    );
    g["target"] = target;
    g["correctness"] = json!({"reference": "producer_reference", "tol": tol, "on_failure": on_failure});
    if let Some(r) = reps {
        g["repetitions"] = r.json();
        g["noise_rule"] = json!({
            "rule": "pair_feature_arms_v1", "set_statistic": "median", "spread": "range_over_median",
            "require_non_overlapping_ranges": true, "min_sets": 2, "min_ratio_margin": 0.0,
        });
    }
    g
}

fn next_revisions(ctx: &Context) -> Value {
    json!({
        "harness": ctx.harness_rev, "colmat": ctx.colmat_rev, "colmat_probe": ctx.harness_rev,
        "base": ctx.colmat_rev, "candidate": NEXT_REV,
    })
}

/// The fields every record of an external producer shares.
fn base_record(
    ctx: &Context,
    set: &str,
    bin: &str,
    measured: &[usize],
    idle: Value,
    revisions: Value,
) -> Map<String, Value> {
    let producers = ctx.producers.as_ref().expect("producers are built before any set runs");
    let v = json!({
        "schema": "colmat-probe/1",
        "placement": placement_json(&ctx.host, measured, None),
        "host_class": ctx.host.host_class,
        "isa": ctx.host.isa,
        "status": "ok",
        "failed_cells": [],
        "revisions": revisions,
        "toolchain": {"rustc": ctx.host.rustc, "target_cpu": ctx.host.target_cpu},
        "binary_sha256": producers.sha256.get(bin),
        "collect": {
            "collector": "colmat-probe", "version": ctx.collector_version,
            "revision": ctx.harness_rev, "set": set, "idle": idle,
            "redaction": "no-hostname-user-path", "producer": bin,
        },
    });
    match v {
        Value::Object(m) => m,
        _ => unreachable!("object literal"),
    }
}

fn add_frequency(rec: &mut Map<String, Value>, measured: &[usize], raw: &[(usize, u64)], peaks: &[u64]) {
    let freq = frequency_block_pub(measured, raw, peaks);
    rec.insert("freq_active_peak_min_khz".into(), freq["freq_active_peak_min_khz"].clone());
    rec.insert("freq_active_core_ok".into(), freq["freq_active_core_ok"].clone());
    rec.insert("frequency".into(), freq);
}

struct Timed<'a> {
    bin: &'static str,
    grid_id: &'a str,
    class: &'a str,
    probe: &'a str,
    knob: &'a str,
    held: Value,
    /// (name, knob_value, kernel declared in the grid)
    cands: Vec<(&'a str, &'a str, Option<&'a str>)>,
    reps: Reps,
    /// One cells-file line per cell, in the producer's own format.
    cells: Vec<String>,
    revisions: Value,
    fail_run: bool,
}

/// Run a timing producer cell by cell, `reps.sets` processes per cell with the candidates
/// interleaved, and build one record per cell and candidate.
fn run_timed(ctx: &Context, set: &str, cpus: &[usize], t: Timed<'_>, out: &mut SetOutput) -> Result<(), String> {
    let producers = ctx.producers.as_ref().ok_or("producers were not built")?;
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let cells_path = producers.work.join(format!("{}.cells", t.grid_id));
    let rows_path = producers.work.join(format!("{}.jsonl", t.grid_id));
    for cell in &t.cells {
        std::fs::write(&cells_path, format!("{cell}\n")).map_err(|e| format!("write cells: {e}"))?;
        pin_current(&measured)?;
        let mut idle = IdleTracker::start(&measured, false);
        let mut raw = Vec::new();
        let mut peaks = Vec::new();
        let mut rows: Vec<Value> = Vec::new();
        for rep in 0..t.reps.sets {
            idle.observe(&measured, false);
            let mut order = t.cands.clone();
            if t.reps.interleave == "abba" {
                if rep % 2 == 1 {
                    order.reverse();
                }
            } else {
                let shift = rep % order.len();
                order.rotate_left(shift);
            }
            let spec = order.iter().map(|c| format!("{}:{}", c.0, c.1)).collect::<Vec<_>>().join(",");
            let mut cmd = producers.command(t.bin)?;
            cmd.arg("--cells-file").arg(&cells_path)
                .args(["--candidates", &spec])
                .args(["--rep", &rep.to_string()])
                .args(["--prime-ms", &t.reps.prime_ms.to_string()])
                .args(["--samples", &t.reps.samples.to_string()])
                .args(["--min-sample-ms", &t.reps.min_sample_ms.to_string()])
                .args(["--max-samples", &t.reps.max_samples.to_string()])
                .arg("--out").arg(&rows_path);
            let (_, freq) = run_sampled(ctx, cmd, &measured)?;
            if let Some(p) = rep_peak_min_pub(&measured, &freq) {
                peaks.push(p);
            }
            raw.extend(freq);
            let text = std::fs::read_to_string(&rows_path).map_err(|e| format!("read rows: {e}"))?;
            rows.extend(parse_rows(&text)?);
        }
        for &(name, knob_value, _) in &t.cands {
            let mine: Vec<&Value> = rows.iter().filter(|r| r["candidate"] == name).collect();
            let passed = mine.len() == t.reps.sets
                && mine.iter().all(|r| r["passed"] == true && r["samples_ns"].as_array().is_some_and(|s| !s.is_empty()));
            if !passed {
                let label = format!("{name} @ {}", cell.replace('\t', " "));
                if t.fail_run {
                    return Err(format!("{}: {label} failed its correctness check", t.grid_id));
                }
                out.skipped.push(SkippedCell {
                    set: set.into(), class: t.class.into(), cell: label,
                    reason: "the producer's correctness check failed; the candidate is dropped from this cell".into(),
                });
                continue;
            }
            let first = mine[0];
            let samples: Vec<Vec<u64>> = mine
                .iter()
                .map(|r| r["samples_ns"].as_array().into_iter().flatten().filter_map(Value::as_u64).collect())
                .collect();
            let mut rec = base_record(ctx, set, t.bin, &measured, idle.json_pub(), t.revisions.clone());
            for key in ["primitive", "dtype", "m", "n", "k", "strides", "layout_class"] {
                rec.insert(key.into(), first[key].clone());
            }
            let c = first["strides"].get("c").and_then(Value::as_array);
            let (rs, cs) = match c {
                Some(c) => (c[0].clone(), c[1].clone()),
                None => (first["row_stride"].clone(), first["col_stride"].clone()),
            };
            rec.insert("row_stride".into(), rs);
            rec.insert("col_stride".into(), cs);
            rec.insert("class".into(), json!(t.class));
            rec.insert("probe".into(), json!(t.probe));
            rec.insert("knob".into(), json!(t.knob));
            rec.insert("knob_value".into(), json!(knob_value));
            rec.insert("candidate".into(), json!(name));
            rec.insert("held_fixed".into(), t.held.clone());
            rec.insert("driver".into(), Value::Null);
            rec.insert("flags".into(), json!({"order": first["order"], "ld_pad": 0}));
            rec.insert("shape_group".into(), first["group"].clone());
            rec.insert("width_requested".into(), json!(1));
            rec.insert("width_effective".into(), json!(1));
            rec.insert("kernel".into(), first["kernel"].clone());
            rec.insert("counters".into(), Value::Null);
            rec.insert("timing".into(), timing_block_pub(&samples, t.reps.interleave));
            rec.insert("raw_samples_ns".into(), json!(samples));
            let residual = mine.iter().filter_map(|r| r["residual"].as_f64()).fold(0.0, f64::max);
            rec.insert("residual".into(), json!(residual));
            add_frequency(&mut rec, &measured, &raw, &peaks);
            out.records.push(Value::Object(rec));
        }
    }
    Ok(())
}

const F1_COUNTERS: [&str; 5] = ["calls", "plan_builds", "scratch_queries", "validations", "dispatches"];

/// F1: driver call counts of colmat-next-rs (counting only).
pub fn probe_f1(ctx: &Context, set: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let producers = ctx.producers.as_ref().ok_or("producers were not built")?;
    let measured = cpus[..1.min(cpus.len())].to_vec();
    let sizes = [16usize, 64, 256, 1024];
    let held = json!({"width_requested": 1, "width_effective": 1, "layout_class": "col-major"});
    out.grids.insert(
        "F1-call-counts".into(),
        grid(
            "F1-call-counts", "F1", "driver-call-counts", "counter_profile", &held,
            json!({"drivers": ["llt", "lu"]}), &["f64", "c64"], &["f"],
            &sizes.map(|n| (n, n, None)),
            vec![json!({"name": "default", "knob_value": "default"})],
            None, 100.0, "fail_run", &F1_COUNTERS,
        ),
    );
    let mut cells = String::new();
    for driver in ["llt", "lu"] {
        for dtype in ["f64", "c64"] {
            for n in sizes {
                cells.push_str(&format!("{driver}\t{dtype}\t{n}\t{n}\t1\n"));
            }
        }
    }
    let cells_path = producers.work.join("F1.cells");
    let rows_path = producers.work.join("F1.jsonl");
    std::fs::write(&cells_path, cells).map_err(|e| format!("write cells: {e}"))?;
    let mut cmd = producers.command("probe_f1")?;
    cmd.arg("--cells-file").arg(&cells_path).arg("--out").arg(&rows_path);
    pin_current(&measured)?;
    let status = cmd.status().map_err(|e| format!("producer did not start: {e}"))?;
    if !status.success() {
        return Err(format!("F1 producer exited with {status}"));
    }
    let text = std::fs::read_to_string(&rows_path).map_err(|e| format!("read rows: {e}"))?;
    let idle = json!({"before_ok": true, "during_ok": true, "paused_ms": 0, "max_busy_ratio": 0.0, "skipped": true});
    for row in parse_rows(&text)? {
        if row["passed"] != true {
            return Err(format!("F1: {} {} n={} failed its residual check", row["driver"], row["dtype"], row["n"]));
        }
        let mut rec = base_record(ctx, set, "probe_f1", &measured, idle.clone(), next_revisions(ctx));
        for key in ["driver", "dtype", "m", "n", "k", "strides", "row_stride", "col_stride", "layout_class", "counters", "residual"] {
            rec.insert(key.into(), row[key].clone());
        }
        rec.insert("class".into(), json!("F1"));
        rec.insert("probe".into(), json!("driver-call-counts"));
        rec.insert("knob".into(), json!("counter_profile"));
        rec.insert("knob_value".into(), json!("default"));
        rec.insert("candidate".into(), json!("default"));
        rec.insert("held_fixed".into(), held.clone());
        rec.insert("primitive".into(), Value::Null);
        rec.insert("flags".into(), json!({"order": "f", "ld_pad": 0}));
        rec.insert("width_requested".into(), json!(1));
        rec.insert("width_effective".into(), json!(1));
        rec.insert("kernel".into(), Value::Null);
        rec.insert("timing".into(), Value::Null);
        out.records.push(Value::Object(rec));
    }
    Ok(())
}

/// F2: per-call fixed cost of colmat-next-rs.
pub fn probe_f2(ctx: &Context, set: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let primitives = ["gemm", "trsm", "gemmt", "swap_rows", "lu_leaf"];
    let sizes = [1usize, 4, 8];
    let held = json!({"width_requested": 1, "width_effective": 1, "layout_class": "col-major"});
    let cands = vec![("plan-only", "plan", None), ("scratch-only", "scratch", None), ("full-entry", "full_entry", None)];
    let reps = Reps { sets: 5, prime_ms: 250, samples: 21, min_sample_ms: 50, max_samples: 501, interleave: "rotate" };
    let id = "F2-fixed-cost-next";
    out.grids.insert(
        id.into(),
        grid(
            id, "F2", "primitive-fixed-cost", "entry_stage", &held, json!({"primitives": primitives}),
            &["f64"], &["f"], &sizes.map(|s| (s, s, Some(s))),
            cands.iter().map(|c| json!({"name": c.0, "knob_value": c.1})).collect(),
            Some(reps), 1.0e-10, "fail_run", &[],
        ),
    );
    let cells = primitives
        .iter()
        .flat_map(|p| sizes.iter().map(move |s| format!("{p}\t{s}\t{s}\t{s}\tf\ttiny")))
        .collect();
    let t = Timed {
        bin: "probe_f2", grid_id: id, class: "F2", probe: "primitive-fixed-cost", knob: "entry_stage",
        held, cands, reps, cells, revisions: next_revisions(ctx), fail_run: true,
    };
    run_timed(ctx, set, cpus, t, out)
}

/// K2: leaf kernels of colmat-next-rs.
pub fn probe_k2(ctx: &Context, set: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let primitives = ["potrf_leaf", "lu_leaf", "swap_rows", "trsm_small"];
    let sizes = [8usize, 16, 32, 64];
    let held = json!({"width_requested": 1, "width_effective": 1});
    let cands = vec![("default", "default", None), ("candidate", "candidate", None)];
    let reps = Reps { sets: 5, prime_ms: 250, samples: 11, min_sample_ms: 50, max_samples: 201, interleave: "abba" };
    let id = "K2-leaf-kernels";
    out.grids.insert(
        id.into(),
        grid(
            id, "K2", "leaf-kernels", "kernel_variant", &held, json!({"primitives": primitives}),
            &["f64", "c64"], &["f"], &sizes.map(|s| (s, s, None)),
            cands.iter().map(|c| json!({"name": c.0, "knob_value": c.1})).collect(),
            Some(reps), 1.0e-10, "drop_candidate_from_cell", &[],
        ),
    );
    let mut cells = Vec::new();
    for p in primitives {
        for dtype in ["f64", "c64"] {
            for s in sizes {
                cells.push(format!("{p}\t{dtype}\t{s}\t{s}\tnull\tf\tleaf-sizes"));
            }
        }
    }
    let t = Timed {
        bin: "probe_k2", grid_id: id, class: "K2", probe: "leaf-kernels", knob: "kernel_variant",
        held, cands, reps, cells, revisions: next_revisions(ctx), fail_run: false,
    };
    run_timed(ctx, set, cpus, t, out)
}

pub const S2_SIZES: [usize; 6] = [16, 32, 64, 128, 256, 512];
pub const S2_ORDERS: [&str; 2] = ["f", "c"];
const S2_KERNELS: [(&str, &str); 2] = [("avx2", "gemm:x86_avx2"), ("avx512", "gemm:x86_avx512")];

pub fn s2_kernels(host: &crate::host::HostInfo) -> impl Iterator<Item = (&'static str, &'static str, bool)> + '_ {
    S2_KERNELS.into_iter().map(|(name, knob)| {
        (name, knob, cfg!(target_arch = "x86_64") && host.isa.contains(name))
    })
}

/// S2: forced GEMM kernels of colmat-next-rs, one thread.
pub fn probe_s2(ctx: &Context, set: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    let mut skip = |cell: &str, reason: &str| {
        out.skipped.push(SkippedCell { set: set.into(), class: "S2".into(), cell: cell.into(), reason: reason.into() });
    };
    let mut cands = Vec::new();
    for (name, knob, supported) in s2_kernels(&ctx.host) {
        if supported {
            cands.push((name, knob, Some(name)));
        } else {
            skip(knob, &format!("this host does not offer {name}"));
        }
    }
    if cands.is_empty() {
        return Ok(());
    }
    let sizes = S2_SIZES;
    let held = json!({"primitive": "gemm", "dtype": "f64"});
    let reps = Reps { sets: 5, prime_ms: 250, samples: 11, min_sample_ms: 50, max_samples: 201, interleave: "abba" };
    let id = "S2-kernel-ab-next";
    out.grids.insert(
        id.into(),
        grid(
            id, "S2", "gemm-force-kernel", "kernel", &held, json!({"primitive": "gemm"}),
            &["f64"], &S2_ORDERS, &sizes.map(|s| (s, s, Some(s))),
            cands.iter().map(|c| json!({"name": c.0, "knob_value": c.1, "kernel": c.2})).collect(),
            Some(reps), 1.0e-10, "drop_candidate_from_cell", &[],
        ),
    );
    let cells = S2_ORDERS
        .iter()
        .flat_map(|o| sizes.iter().map(move |s| format!("gemm\t{s}\t{s}\t{s}\t{o}\tsize-buckets")))
        .collect();
    let t = Timed {
        bin: "probe_s2", grid_id: id, class: "S2", probe: "gemm-force-kernel", knob: "kernel",
        held, cands, reps, cells, revisions: next_revisions(ctx), fail_run: false,
    };
    run_timed(ctx, set, cpus, t, out)
}

/// B1: pack-auto / pack-always / pack-never through the kernel crate's run-time override.
pub fn probe_b1(ctx: &Context, set: &str, cpus: &[usize], out: &mut SetOutput) -> Result<(), String> {
    if !(cfg!(target_arch = "x86_64") && ctx.host.isa.contains("avx2")) {
        out.skipped.push(SkippedCell {
            set: set.into(), class: "B1".into(), cell: "pack-always/pack-never".into(),
            reason: "the packing override is that of the x86 kernel crate; this host does not offer AVX2".into(),
        });
        return Ok(());
    }
    let sizes = [512usize, 1023, 1024, 1025];
    let held = json!({"width_requested": 1, "width_effective": 1, "order": "f"});
    let cands = vec![("pack-auto", "auto", None), ("pack-always", "always", None), ("pack-never", "never", None)];
    let reps = Reps { sets: 5, prime_ms: 250, samples: 11, min_sample_ms: 50, max_samples: 201, interleave: "rotate" };
    let id = "B1-cache-blocking-override";
    out.grids.insert(
        id.into(),
        grid(
            id, "B1", "gemm-pack-rhs", "pack_rhs", &held, json!({"primitive": "gemm"}),
            &["f64"], &["f"], &sizes.map(|s| (s, s, Some(s))),
            cands.iter().map(|c| json!({"name": c.0, "knob_value": c.1})).collect(),
            Some(reps), 1.0e-10, "drop_candidate_from_cell", &[],
        ),
    );
    let cells = sizes.iter().map(|s| format!("gemm\t{s}\t{s}\t{s}\tf\tcliff-neighborhood")).collect();
    let revisions = json!({
        "harness": ctx.harness_rev, "colmat": ctx.colmat_rev, "colmat_probe": ctx.harness_rev,
        "t4a_private_gemm_x86": B1_REV,
    });
    let t = Timed {
        bin: "probe_b1", grid_id: id, class: "B1", probe: "gemm-pack-rhs", knob: "pack_rhs",
        held, cands, reps, cells, revisions, fail_run: false,
    };
    run_timed(ctx, set, cpus, t, out)
}

/// One repetition of the colmat-next-rs `llt`/`lu` f64 driver at one size (the `driver-bench`
/// producer): its samples, residual and the frequency readings beside them.
pub fn driver_next(
    ctx: &Context,
    driver: &str,
    n: usize,
    rep: usize,
    measured: &[usize],
) -> Result<(Vec<u64>, f64, Vec<(usize, u64)>), String> {
    let producers = ctx.producers.as_ref().ok_or("producers were not built")?;
    let mut cmd = producers.command("probe_v")?;
    cmd.args([driver, "f64"]).env("BENCH_SIZES", n.to_string()).env("BENCH_REP", rep.to_string());
    let (stdout, freq) = run_sampled(ctx, cmd, measured)?;
    let rows = parse_rows(&stdout)?;
    let samples: Vec<u64> = rows.iter().filter_map(|r| r["ns"].as_u64()).collect();
    let residual = rows.first().and_then(|r| r["residual"].as_f64()).ok_or("driver producer emitted no rows")?;
    Ok((samples, residual, freq))
}

/// The record of the colmat-next-rs driver row at one size.
#[allow(clippy::too_many_arguments)]
pub fn driver_next_record(
    ctx: &Context,
    set: &str,
    driver: &str,
    n: usize,
    held: &Value,
    measured: &[usize],
    idle: Value,
    samples: &[Vec<u64>],
    interleave: &str,
    residual: f64,
    raw: &[(usize, u64)],
    peaks: &[u64],
) -> Value {
    let mut rec = base_record(ctx, set, "probe_v", measured, idle, next_revisions(ctx));
    let fields = json!({
        "class": "V", "probe": "driver-bench", "knob": "candidate", "knob_value": "colmat-next",
        "candidate": "colmat-next", "held_fixed": held, "primitive": null, "driver": driver,
        "dtype": "f64", "m": n, "n": n, "k": null, "strides": {"a": [1, n]},
        "layout_class": "col-major", "width_requested": 1, "width_effective": 1, "kernel": null,
        "counters": null, "residual": residual,
    });
    for (k, v) in fields.as_object().into_iter().flatten() {
        rec.insert(k.clone(), v.clone());
    }
    rec.insert("timing".into(), timing_block_pub(samples, interleave));
    rec.insert("raw_samples_ns".into(), json!(samples));
    add_frequency(&mut rec, measured, raw, peaks);
    Value::Object(rec)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn sampler_excludes_shared_domains_and_refuses_failed_pin_before_launch() {
        let levels = crate::host::CpuSetLevel {
            sockets: vec![], nodes: vec![],
            l3_domains: vec![vec![0, 1], vec![2, 3], vec![4, 5]],
            cores: vec![vec![0, 1], vec![2], vec![3], vec![4, 5]],
            allowed_cpus: (0..6).collect(),
        };
        let measured = [0, 2];
        let others = sampler_cpus(&levels, &measured);
        assert_eq!(others, [4, 5]);
        assert!(sampler_cpus(&levels, &[0, 2, 4]).is_empty());
        let mut cmd = Command::new("/no-such-producer/p265.1");
        let err = run_sampled_on(&mut cmd, &measured, &others, |cpus| {
            if cpus == measured {
                Ok(())
            } else {
                assert_eq!(cpus, others);
                Err("fake scheduler denied affinity".into())
            }
        }, |_| Vec::new()).unwrap_err();
        assert_eq!(err, "frequency sampler affinity on [4, 5]: fake scheduler denied affinity");
    }

    #[test]
    fn sampler_excludes_fake_setup_and_teardown_clock() {
        let path = std::env::temp_dir().join(format!("colmat-fake-clock-{}", std::process::id()));
        let mut cmd = Command::new("sh");
        cmd.args(["-eu", "-c", r#"
            printf 100 > "$1"
            sleep 0.15
            printf 200 > "$1"
            echo colmat-frequency:start
            read -r ack; test "$ack" = ok
            sleep 0.15
            echo colmat-frequency:stop
            read -r ack; test "$ack" = ok
            printf 300 > "$1"
            sleep 0.15
        "#, "fake-producer"]).arg(&path);
        let result = run_sampled_on(&mut cmd, &[0], &[1], |_| Ok(()), |_| {
            std::fs::read_to_string(&path).ok()
                .and_then(|clock| clock.parse().ok()).map(|clock| vec![(0, clock)])
                .unwrap_or_default()
        });
        let _ = std::fs::remove_file(&path);
        let (stdout, freq) = result.unwrap();
        assert!(stdout.is_empty());
        assert!(!freq.is_empty());
        assert!(freq.iter().all(|&(cpu, clock)| cpu == 0 && clock == 200), "{freq:?}");
    }

    #[test]
    fn a_lock_file_that_left_the_compiled_pins_is_refused_before_any_build() {
        let checkout = Path::new(env!("CARGO_MANIFEST_DIR")).parent().unwrap();
        verify_locks(checkout).unwrap();
        for (changed, revision) in [(LOCKS[0].0, NEXT_REV), (LOCKS[1].0, B1_REV)] {
            let root = std::env::temp_dir().join(format!("colmat-probe-locks-{}-{revision}", std::process::id()));
            for (name, compiled) in LOCKS {
                let path = root.join(name);
                std::fs::create_dir_all(path.parent().unwrap()).unwrap();
                let text = if name == changed { compiled.replace(revision, &"f".repeat(40)) } else { compiled.to_owned() };
                std::fs::write(path, text).unwrap();
            }
            // The copy has no manifest, so reaching cargo would fail with another message.
            let err = Producers::build_from(&root, &root.join("work"), |_| String::new()).unwrap_err();
            std::fs::remove_dir_all(&root).unwrap();
            assert!(err.contains(changed) && err.contains("rebuild colmat-probe"), "{err}");
        }
    }
}
