use std::path::{Path, PathBuf};
use std::process::Command;

fn git_rev(root: &PathBuf) -> Option<String> {
    let out = Command::new("git")
        .arg("-C")
        .arg(root)
        .args(["rev-parse", "HEAD"])
        .output()
        .ok()?;
    if !out.status.success() {
        return None;
    }
    let s = String::from_utf8_lossy(&out.stdout).trim().to_owned();
    if s.len() == 40 && s.chars().all(|c| c.is_ascii_hexdigit()) {
        Some(s.to_ascii_lowercase())
    } else {
        None
    }
}

/// The git revision `package` is locked to in `lock`.
fn locked_rev(lock: &Path, package: &str) -> String {
    let text = std::fs::read_to_string(lock).unwrap_or_else(|e| panic!("{}: {e}", lock.display()));
    text.split("[[package]]")
        .find(|p| p.contains(&format!("\nname = \"{package}\"\n")))
        .and_then(|p| p.lines().find(|l| l.starts_with("source = \"git+")))
        .and_then(|l| l.trim_end_matches('"').rsplit('#').next())
        .unwrap_or_else(|| panic!("{}: {package} is not a git dependency", lock.display()))
        .to_string()
}

fn main() {
    let manifest = PathBuf::from(std::env::var("CARGO_MANIFEST_DIR").unwrap());
    let root = manifest.parent().unwrap_or(&manifest).to_path_buf();
    println!("cargo:rerun-if-changed=../pins/colmat.rev");
    // The harness revision follows HEAD: its reflog changes on every commit, checkout and pull.
    if let Ok(out) = Command::new("git").arg("-C").arg(&root).args(["rev-parse", "--git-path", "logs/HEAD"]).output() {
        let log = root.join(String::from_utf8_lossy(&out.stdout).trim());
        if log.is_file() {
            println!("cargo:rerun-if-changed={}", log.display());
        }
    }
    let harness = git_rev(&root).unwrap_or_else(|| "0".repeat(40));
    let colmat = std::fs::read_to_string(root.join("pins/colmat.rev"))
        .ok()
        .and_then(|t| {
            t.lines()
                .map(|l| l.trim())
                .find(|l| !l.is_empty() && !l.starts_with('#'))
                .map(|l| l.to_owned())
        })
        .filter(|s| s.len() == 40 && s.chars().all(|c| c.is_ascii_hexdigit()))
        .map(|s| s.to_ascii_lowercase())
        .unwrap_or_else(|| "0".repeat(40));
    let rustc = std::env::var("RUSTC").ok().and_then(|exe| {
        Command::new(exe).arg("-V").output().ok()
    }).or_else(|| Command::new("rustc").arg("-V").output().ok())
    .map(|o| String::from_utf8_lossy(&o.stdout).trim().to_owned())
    .filter(|s| !s.is_empty())
    .unwrap_or_else(|| "unknown".to_owned());
    for path in ["../pins/colmat-next.rev", "../next-probes/Cargo.lock", "../b1-probe/Cargo.lock"] {
        println!("cargo:rerun-if-changed={path}");
    }
    let next = locked_rev(&root.join("next-probes/Cargo.lock"), "colmat-core");
    let next_pin = std::fs::read_to_string(root.join("pins/colmat-next.rev")).expect("pins/colmat-next.rev");
    assert_eq!(next, next_pin.trim(), "pins/colmat-next.rev disagrees with next-probes/Cargo.lock");
    let b1 = locked_rev(&root.join("b1-probe/Cargo.lock"), "t4a-private-gemm-x86");
    println!("cargo:rustc-env=COLMAT_PROBE_NEXT_REV={next}");
    println!("cargo:rustc-env=COLMAT_PROBE_B1_REV={b1}");
    // Read by `driver-bench/common.rs`, which the colmat-rs driver rows share.
    println!("cargo:rustc-env=DRIVER_BENCH_CANDIDATE=colmat-rs");
    println!("cargo:rustc-env=DRIVER_BENCH_REVISION={colmat}");
    println!("cargo:rustc-env=DRIVER_BENCH_RUSTC={rustc}");
    println!("cargo:rustc-env=COLMAT_PROBE_HARNESS_REV={harness}");
    println!("cargo:rustc-env=COLMAT_PROBE_COLMAT_REV={colmat}");
    println!("cargo:rustc-env=COLMAT_PROBE_RUSTC={rustc}");
}
