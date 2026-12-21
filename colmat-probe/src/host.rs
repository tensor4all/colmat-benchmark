//! Host facts and topology for the collector.
//!
//! Linux only. The topology is read from sysfs once, restricted to the CPUs the process may use,
//! and represented by threadteam-rs's `Topology` (socket, NUMA node, L3 domain and core as
//! separate levels). No host name, user name or path is ever placed in the record.

use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use std::collections::BTreeMap;
use std::fs;
use std::path::{Path, PathBuf};
use threadteam::{CoreId, Topology};

#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct CpuSetLevel {
    pub sockets: Vec<Vec<usize>>,
    pub nodes: Vec<NodeSet>,
    pub l3_domains: Vec<Vec<usize>>,
    pub cores: Vec<Vec<usize>>,
    pub allowed_cpus: Vec<usize>,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct NodeSet {
    pub node: usize,
    pub cpus: Vec<usize>,
}

#[derive(Clone, Debug)]
pub struct HostInfo {
    pub cpu_model: String,
    pub isa: String,
    pub arch: String,
    pub os_name: String,
    pub kernel: String,
    pub rustc: String,
    pub target_cpu: String,
    pub caches: BTreeMap<String, u64>,
    pub levels: CpuSetLevel,
    pub topology: Topology,
    pub topology_source: String,
    pub host_class: String,
    pub l3_bytes: u64,
    pub l2_bytes: u64,
}

fn read(path: &Path) -> Option<String> {
    fs::read_to_string(path).ok().map(|s| s.trim().to_owned())
}

fn parse_cpu_list(text: &str) -> Vec<usize> {
    let mut out = Vec::new();
    for part in text.trim().split(',') {
        let part = part.trim();
        if part.is_empty() {
            continue;
        }
        if let Some((lo, hi)) = part.split_once('-') {
            if let (Ok(lo), Ok(hi)) = (lo.parse::<usize>(), hi.parse::<usize>()) {
                if lo <= hi && hi < 4096 {
                    out.extend(lo..=hi);
                }
            }
        } else if let Ok(v) = part.parse::<usize>() {
            out.push(v);
        }
    }
    out.sort_unstable();
    out.dedup();
    out
}

pub fn format_cpu_list(cpus: &[usize]) -> String {
    let mut cpus = cpus.to_vec();
    cpus.sort_unstable();
    cpus.dedup();
    let mut out: Vec<String> = Vec::new();
    let mut i = 0;
    while i < cpus.len() {
        let lo = cpus[i];
        let mut hi = lo;
        while i + 1 < cpus.len() && cpus[i + 1] == hi + 1 {
            i += 1;
            hi = cpus[i];
        }
        if lo == hi {
            out.push(lo.to_string());
        } else {
            out.push(format!("{lo}-{hi}"));
        }
        i += 1;
    }
    out.join(",")
}

fn parse_size_bytes(text: &str) -> Option<u64> {
    let t = text.trim().to_uppercase();
    let (num, mult) = if let Some(v) = t.strip_suffix('K') {
        (v, 1024u64)
    } else if let Some(v) = t.strip_suffix('M') {
        (v, 1024 * 1024)
    } else if let Some(v) = t.strip_suffix('G') {
        (v, 1024 * 1024 * 1024)
    } else {
        (t.as_str(), 1)
    };
    num.trim().parse::<u64>().ok().map(|v| v * mult)
}

fn allowed_cpus() -> Vec<usize> {
    if let Ok(text) = fs::read_to_string("/proc/self/status") {
        for line in text.lines() {
            if let Some(rest) = line.strip_prefix("Cpus_allowed_list:") {
                let cpus = parse_cpu_list(rest);
                if !cpus.is_empty() {
                    return cpus;
                }
            }
        }
    }
    // Fallback: online CPUs from sysfs.
    let mut out = Vec::new();
    if let Ok(rd) = fs::read_dir("/sys/devices/system/cpu") {
        for ent in rd.flatten() {
            let name = ent.file_name();
            let name = name.to_string_lossy();
            if let Some(rest) = name.strip_prefix("cpu") {
                if let Ok(id) = rest.parse::<usize>() {
                    out.push(id);
                }
            }
        }
    }
    out.sort_unstable();
    out.dedup();
    if out.is_empty() {
        out.push(0);
    }
    out
}

fn restrict(set: &[usize], allowed: &[usize]) -> Vec<usize> {
    let mut v: Vec<usize> = set.iter().copied().filter(|c| allowed.contains(c)).collect();
    v.sort_unstable();
    v.dedup();
    v
}

fn dedup_sets(mut sets: Vec<Vec<usize>>) -> Vec<Vec<usize>> {
    sets.retain(|s| !s.is_empty());
    sets.sort();
    sets.dedup();
    sets.sort_by_key(|s| s.first().copied().unwrap_or(usize::MAX));
    sets
}

fn sysfs_levels(root: &Path, allowed: &[usize]) -> Result<CpuSetLevel, String> {
    let sys = root.join("sys/devices/system");
    let mut sockets: Vec<Vec<usize>> = Vec::new();
    let mut l3: Vec<Vec<usize>> = Vec::new();
    let mut cores: Vec<Vec<usize>> = Vec::new();

    let mut cpu_dirs: Vec<(usize, PathBuf)> = Vec::new();
    let cpu_root = sys.join("cpu");
    if let Ok(rd) = fs::read_dir(&cpu_root) {
        for ent in rd.flatten() {
            let name = ent.file_name();
            let name = name.to_string_lossy();
            if let Some(rest) = name.strip_prefix("cpu") {
                if let Ok(id) = rest.parse::<usize>() {
                    if allowed.contains(&id) {
                        cpu_dirs.push((id, ent.path()));
                    }
                }
            }
        }
    }
    cpu_dirs.sort_by_key(|(id, _)| *id);

    for (id, dir) in &cpu_dirs {
        let topo = dir.join("topology");
        let pkg = read(&topo.join("physical_package_id"))
            .and_then(|s| s.parse::<usize>().ok())
            .unwrap_or(0);
        let _ = pkg;
        // Group sockets by package id below using a map, then push sets.
        let siblings = read(&topo.join("thread_siblings_list"))
            .or_else(|| read(&topo.join("core_cpus_list")))
            .map(|s| parse_cpu_list(&s))
            .unwrap_or_else(|| vec![*id]);
        let sib = restrict(&siblings, allowed);
        if !sib.is_empty() {
            cores.push(sib);
        }
        let shared = read(&dir.join("cache/index3/shared_cpu_list")).map(|s| parse_cpu_list(&s));
        if let Some(set) = shared {
            let r = restrict(&set, allowed);
            if !r.is_empty() {
                l3.push(r);
            }
        }
    }
    // Sockets by physical_package_id.
    let mut by_pkg: BTreeMap<usize, Vec<usize>> = BTreeMap::new();
    for (id, dir) in &cpu_dirs {
        let pkg = read(&dir.join("topology/physical_package_id"))
            .and_then(|s| s.parse::<usize>().ok())
            .unwrap_or(0);
        by_pkg.entry(pkg).or_default().push(*id);
    }
    sockets = by_pkg.into_values().map(|mut v| { v.sort_unstable(); v.dedup(); v }).collect();

    // NUMA nodes.
    let mut nodes: Vec<NodeSet> = Vec::new();
    let node_root = sys.join("node");
    if let Ok(rd) = fs::read_dir(&node_root) {
        for ent in rd.flatten() {
            let name = ent.file_name();
            let name = name.to_string_lossy();
            if let Some(rest) = name.strip_prefix("node") {
                if let Ok(node) = rest.parse::<usize>() {
                    if let Some(text) = read(&ent.path().join("cpulist")) {
                        let cpus = restrict(&parse_cpu_list(&text), allowed);
                        if !cpus.is_empty() {
                            nodes.push(NodeSet { node, cpus });
                        }
                    }
                }
            }
        }
    }
    nodes.sort_by_key(|n| n.node);

    // Collapse missing levels.
    if sockets.is_empty() {
        sockets = vec![allowed.to_vec()];
    }
    sockets = dedup_sets(sockets);
    if nodes.is_empty() {
        // One node per socket when sysfs exposes none.
        nodes = sockets
            .iter()
            .enumerate()
            .map(|(i, cpus)| NodeSet { node: i, cpus: cpus.clone() })
            .collect();
    }
    let node_sets: Vec<Vec<usize>> = nodes.iter().map(|n| n.cpus.clone()).collect();
    if l3.is_empty() {
        l3 = node_sets.clone();
    }
    l3 = dedup_sets(l3);
    if cores.is_empty() {
        cores = allowed.iter().map(|c| vec![*c]).collect();
    }
    cores = dedup_sets(cores);

    // Make sure each level partitions `allowed`. A CPU missing from a level is a singleton set.
    let fill = |sets: Vec<Vec<usize>>| -> Vec<Vec<usize>> {
        let mut out = dedup_sets(sets);
        let mut covered: Vec<usize> = out.iter().flatten().copied().collect();
        covered.sort_unstable();
        covered.dedup();
        for c in allowed {
            if !covered.contains(c) {
                out.push(vec![*c]);
            }
        }
        dedup_sets(out)
    };
    let sockets = fill(sockets);
    let l3 = fill(l3);
    let cores = fill(cores);
    let mut nodes = nodes;
    for c in allowed {
        if !nodes.iter().any(|n| n.cpus.contains(c)) {
            let idx = nodes.len();
            nodes.push(NodeSet { node: idx, cpus: vec![*c] });
        }
    }
    nodes.sort_by_key(|n| n.node);

    Ok(CpuSetLevel {
        sockets,
        nodes,
        l3_domains: l3,
        cores,
        allowed_cpus: allowed.to_vec(),
    })
}

fn parse_override(path: &Path) -> Result<CpuSetLevel, String> {
    let text = fs::read_to_string(path).map_err(|e| format!("cannot read topology override: {e}"))?;
    let v: Value = serde_json::from_str(&text).map_err(|e| format!("invalid topology override JSON: {e}"))?;
    let allowed = match v.get("allowed_cpus") {
        Some(Value::String(s)) => parse_cpu_list(s),
        Some(Value::Array(a)) => a
            .iter()
            .filter_map(|x| x.as_u64().map(|n| n as usize))
            .collect::<Vec<_>>(),
        _ => {
            let mut all: Vec<usize> = Vec::new();
            for key in ["sockets", "l3_domains", "cores"] {
                if let Some(arr) = v.get(key).and_then(|x| x.as_array()) {
                    for set in arr {
                        all.extend(cpus_from_value(set)?);
                    }
                }
            }
            all.sort_unstable();
            all.dedup();
            all
        }
    };
    if allowed.is_empty() {
        return Err("topology override has no allowed_cpus".into());
    }
    let sets = |key: &str| -> Result<Vec<Vec<usize>>, String> {
        let arr = v
            .get(key)
            .and_then(|x| x.as_array())
            .ok_or_else(|| format!("topology override missing {key}"))?;
        let mut out = Vec::new();
        for set in arr {
            let mut cpus = cpus_from_value(set)?;
            cpus.retain(|c| allowed.contains(c));
            cpus.sort_unstable();
            cpus.dedup();
            if !cpus.is_empty() {
                out.push(cpus);
            }
        }
        Ok(dedup_sets(out))
    };
    let mut sockets = sets("sockets")?;
    let mut l3 = sets("l3_domains")?;
    let mut cores = sets("cores")?;
    let mut nodes: Vec<NodeSet> = Vec::new();
    if let Some(arr) = v.get("nodes").and_then(|x| x.as_array()) {
        for (i, item) in arr.iter().enumerate() {
            let (node, cpus) = if let Some(obj) = item.as_object() {
                let node = obj.get("node").and_then(|x| x.as_u64()).unwrap_or(i as u64) as usize;
                let cpus = cpus_from_value(obj.get("cpus").unwrap_or(&Value::Null))?;
                (node, cpus)
            } else {
                (i, cpus_from_value(item)?)
            };
            let cpus: Vec<usize> = cpus.into_iter().filter(|c| allowed.contains(c)).collect();
            if !cpus.is_empty() {
                nodes.push(NodeSet { node, cpus });
            }
        }
    }
    if sockets.is_empty() {
        sockets = vec![allowed.clone()];
    }
    if nodes.is_empty() {
        nodes = sockets.iter().enumerate().map(|(i, c)| NodeSet { node: i, cpus: c.clone() }).collect();
    }
    if l3.is_empty() {
        l3 = nodes.iter().map(|n| n.cpus.clone()).collect();
    }
    if cores.is_empty() {
        cores = allowed.iter().map(|c| vec![*c]).collect();
    }
    nodes.sort_by_key(|n| n.node);
    Ok(CpuSetLevel {
        sockets,
        nodes,
        l3_domains: l3,
        cores,
        allowed_cpus: allowed,
    })
}

fn cpus_from_value(v: &Value) -> Result<Vec<usize>, String> {
    match v {
        Value::String(s) => Ok(parse_cpu_list(s)),
        Value::Array(a) => {
            let mut out = Vec::new();
            for x in a {
                match x {
                    Value::Number(n) => {
                        if let Some(u) = n.as_u64() {
                            out.push(u as usize);
                        }
                    }
                    Value::String(s) => out.extend(parse_cpu_list(s)),
                    _ => return Err("cpu set entries must be integers or CPU-list strings".into()),
                }
            }
            Ok(out)
        }
        Value::Object(o) => cpus_from_value(o.get("cpus").unwrap_or(&Value::Null)),
        _ => Err("invalid CPU set value".into()),
    }
}

fn build_topology(levels: &CpuSetLevel) -> Result<Topology, String> {
    let conv = |sets: &[Vec<usize>]| -> Vec<Vec<CoreId>> {
        sets.iter().map(|s| s.iter().map(|&c| CoreId::new(c)).collect()).collect()
    };
    let sockets = conv(&levels.sockets);
    let nodes = conv(&levels.nodes.iter().map(|n| n.cpus.clone()).collect::<Vec<_>>());
    let caches = conv(&levels.l3_domains);
    let cores = conv(&levels.cores);
    let socket_refs: Vec<&[CoreId]> = sockets.iter().map(Vec::as_slice).collect();
    let node_refs: Vec<&[CoreId]> = nodes.iter().map(Vec::as_slice).collect();
    let cache_refs: Vec<&[CoreId]> = caches.iter().map(Vec::as_slice).collect();
    let core_refs: Vec<&[CoreId]> = cores.iter().map(Vec::as_slice).collect();
    let cache_bytes: Vec<(CoreId, usize)> = Vec::new();
    Topology::from_cpu_sets(&socket_refs, &node_refs, &cache_refs, &core_refs, &cache_bytes)
        .map_err(|e| e.to_string())
}

fn detect_isa() -> String {
    #[allow(unused_mut)]
    let mut parts: Vec<&str> = vec![std::env::consts::ARCH];
    #[cfg(target_arch = "x86_64")]
    {
        for (name, present) in [
            ("avx512f", std::arch::is_x86_feature_detected!("avx512f")),
            ("avx512dq", std::arch::is_x86_feature_detected!("avx512dq")),
            ("avx512bw", std::arch::is_x86_feature_detected!("avx512bw")),
            ("avx512vl", std::arch::is_x86_feature_detected!("avx512vl")),
            ("avx2", std::arch::is_x86_feature_detected!("avx2")),
            ("fma", std::arch::is_x86_feature_detected!("fma")),
        ] {
            if present {
                parts.push(name);
            }
        }
    }
    #[cfg(target_arch = "aarch64")]
    {
        parts.push("neon");
    }
    parts.join("+")
}

fn isa_level(isa: &str) -> String {
    let parts: Vec<String> = isa.split('+').map(|s| s.trim().to_ascii_lowercase()).collect();
    let arch = parts.first().map(String::as_str).unwrap_or("unknown");
    let feats: Vec<&str> = parts.iter().skip(1).map(String::as_str).collect();
    match arch {
        "x86_64" | "amd64" => {
            if feats.iter().any(|f| f.starts_with("avx512")) {
                "x86_64-avx512".into()
            } else if feats.contains(&"avx2") {
                "x86_64-avx2".into()
            } else {
                "x86_64-scalar".into()
            }
        }
        "aarch64" | "arm64" => "aarch64".into(),
        other => other.into(),
    }
}

fn slugify(s: &str) -> String {
    let mut out = String::new();
    let mut last_dash = false;
    for ch in s.trim().to_ascii_lowercase().chars() {
        if ch.is_ascii_alphanumeric() {
            out.push(ch);
            last_dash = false;
        } else if !last_dash && !out.is_empty() {
            out.push('-');
            last_dash = true;
        }
    }
    while out.ends_with('-') {
        out.pop();
    }
    out
}

fn cpu_model() -> String {
    if let Ok(text) = fs::read_to_string("/proc/cpuinfo") {
        for line in text.lines() {
            if let Some((key, val)) = line.split_once(':') {
                if key.trim() == "model name" || key.trim() == "Hardware" || key.trim() == "Processor" {
                    let v = val.trim();
                    if !v.is_empty() {
                        return v.to_owned();
                    }
                }
            }
        }
    }
    std::env::consts::ARCH.to_owned()
}

fn os_name() -> String {
    if let Ok(text) = fs::read_to_string("/etc/os-release") {
        for line in text.lines() {
            if let Some(v) = line.strip_prefix("PRETTY_NAME=") {
                return v.trim().trim_matches('"').to_owned();
            }
        }
    }
    "Linux".into()
}

fn kernel() -> String {
    read(Path::new("/proc/sys/kernel/osrelease")).unwrap_or_else(|| "unknown".into())
}

fn rustc_version() -> String {
    let out = std::process::Command::new("rustc").arg("-V").output();
    if let Ok(o) = out {
        let s = String::from_utf8_lossy(&o.stdout).trim().to_owned();
        if !s.is_empty() {
            return s;
        }
    }
    let built = env!("COLMAT_PROBE_RUSTC");
    if !built.is_empty() {
        return built.to_owned();
    }
    "unknown".into()
}

fn target_cpu() -> String {
    for key in ["RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS"] {
        if let Ok(val) = std::env::var(key) {
            let val = val.replace('\u{1f}', " ");
            if val.to_ascii_lowercase().contains("target-cpu=native") || val.to_ascii_lowercase().contains("target-cpu native") {
                return "native".into();
            }
        }
    }
    "default".into()
}

fn cache_sizes(root: &Path, allowed: &[usize]) -> (BTreeMap<String, u64>, u64, u64) {
    let mut map = BTreeMap::new();
    let mut l3_bytes = 0u64;
    let mut l2_bytes = 0u64;
    if let Some(&cpu) = allowed.first() {
        let base = root.join(format!("sys/devices/system/cpu/cpu{cpu}/cache"));
        if let Ok(rd) = fs::read_dir(&base) {
            for ent in rd.flatten() {
                let p = ent.path();
                let level = read(&p.join("level")).and_then(|s| s.parse::<u32>().ok());
                let typ = read(&p.join("type")).unwrap_or_default().to_ascii_lowercase();
                let size = read(&p.join("size")).and_then(|s| parse_size_bytes(&s));
                if let (Some(level), Some(size)) = (level, size) {
                    let key = match (level, typ.as_str()) {
                        (1, "instruction") => "l1i".to_owned(),
                        (1, _) => "l1d".to_owned(),
                        (2, _) => "l2".to_owned(),
                        (3, _) => "l3".to_owned(),
                        (n, t) => format!("l{n}{}", if t.is_empty() { String::new() } else { format!("-{t}") }),
                    };
                    map.insert(key, size);
                    if level == 3 {
                        l3_bytes = l3_bytes.max(size);
                    }
                    if level == 2 {
                        l2_bytes = l2_bytes.max(size);
                    }
                }
            }
        }
    }
    (map, l3_bytes, l2_bytes)
}

impl HostInfo {
    pub fn detect(topology_override: Option<&Path>) -> Result<HostInfo, String> {
        #[cfg(not(target_os = "linux"))]
        {
            return Err("collect is Linux only".into());
        }
        #[cfg(target_os = "linux")]
        {
            let (levels, source) = match topology_override {
                Some(p) => (parse_override(p)?, "override".to_owned()),
                None => (sysfs_levels(Path::new("/"), &allowed_cpus())?, "detect".to_owned()),
            };
            let topology = build_topology(&levels)?;
            let (caches, l3_bytes, l2_bytes) = cache_sizes(Path::new("/"), &levels.allowed_cpus);
            let cpu_model = cpu_model();
            let isa = detect_isa();
            let model_slug = slugify(&cpu_model);
            let host_class = if model_slug.is_empty() {
                isa_level(&isa)
            } else {
                format!("{}-{}", isa_level(&isa), model_slug)
            };
            Ok(HostInfo {
                cpu_model,
                isa,
                arch: std::env::consts::ARCH.to_owned(),
                os_name: os_name(),
                kernel: kernel(),
                rustc: rustc_version(),
                target_cpu: target_cpu(),
                caches,
                levels,
                topology,
                topology_source: source,
                host_class,
                l3_bytes,
                l2_bytes,
            })
        }
    }

    pub fn json(&self) -> Value {
        let levels = &self.levels;
        json!({
            "cpu_model": self.cpu_model,
            "isa": self.isa,
            "arch": self.arch,
            "os": {"name": self.os_name, "kernel": self.kernel},
            "caches": self.caches,
            "topology": {
                "source": self.topology_source,
                "allowed_cpus": format_cpu_list(&levels.allowed_cpus),
                "sockets": levels.sockets.iter().map(|s| format_cpu_list(s)).collect::<Vec<_>>(),
                "nodes": levels.nodes.iter().map(|n| json!({"node": n.node, "cpus": format_cpu_list(&n.cpus)})).collect::<Vec<_>>(),
                "l3_domains": levels.l3_domains.iter().map(|s| format_cpu_list(s)).collect::<Vec<_>>(),
                "cores": levels.cores.iter().map(|s| format_cpu_list(s)).collect::<Vec<_>>(),
                "socket_count": self.topology.socket_count(),
                "node_count": self.topology.node_count(),
                "l3_domain_count": self.topology.domain_count(),
                "threadteam_topology": true,
            },
            "toolchain": {"rustc": self.rustc, "target_cpu": self.target_cpu},
            "host_class": self.host_class,
        })
    }

    pub fn all_cpus(&self) -> &[usize] {
        &self.levels.allowed_cpus
    }

    pub fn first_l3_domain(&self) -> &[usize] {
        self.levels.l3_domains.first().map(Vec::as_slice).unwrap_or(&[])
    }

    pub fn l3_domain_of(&self, cpu: usize) -> usize {
        self.levels
            .l3_domains
            .iter()
            .position(|s| s.contains(&cpu))
            .unwrap_or(0)
    }

    pub fn node_of(&self, cpu: usize) -> usize {
        self.levels
            .nodes
            .iter()
            .position(|n| n.cpus.contains(&cpu))
            .unwrap_or(0)
    }

    pub fn socket_of(&self, cpu: usize) -> usize {
        self.levels.sockets.iter().position(|s| s.contains(&cpu)).unwrap_or(0)
    }
}
