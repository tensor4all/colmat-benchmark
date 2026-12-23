// Names what `driver-bench/common.rs` stamps on the rows of `probe_v`.
fn main() {
    let lock = std::fs::read_to_string("Cargo.lock").expect("Cargo.lock");
    let revision = lock
        .split("[[package]]")
        .find(|p| p.contains("\nname = \"colmat-core\"\n"))
        .and_then(|p| p.lines().find(|l| l.starts_with("source = \"git+")))
        .and_then(|l| l.trim_end_matches('"').rsplit('#').next())
        .expect("colmat-core is a git dependency");
    let rustc = std::env::var("RUSTC").unwrap_or_else(|_| "rustc".into());
    let version = std::process::Command::new(rustc).arg("-V").output().expect("rustc -V");
    println!("cargo:rustc-env=DRIVER_BENCH_CANDIDATE=colmat-next");
    println!("cargo:rustc-env=DRIVER_BENCH_REVISION={revision}");
    println!("cargo:rustc-env=DRIVER_BENCH_RUSTC={}", String::from_utf8_lossy(&version.stdout).trim());
    println!("cargo:rerun-if-changed=Cargo.lock");
}
