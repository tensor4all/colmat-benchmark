use std::path::PathBuf;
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

fn main() {
    let manifest = PathBuf::from(std::env::var("CARGO_MANIFEST_DIR").unwrap());
    let root = manifest.parent().unwrap_or(&manifest).to_path_buf();
    println!("cargo:rerun-if-changed=../pins/colmat.rev");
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
    println!("cargo:rustc-env=COLMAT_PROBE_HARNESS_REV={harness}");
    println!("cargo:rustc-env=COLMAT_PROBE_COLMAT_REV={colmat}");
    println!("cargo:rustc-env=COLMAT_PROBE_RUSTC={rustc}");
}
