//! `probe_b2_stride --out` must replace an earlier attempt file: `pinned.sh` re-runs the same
//! command after rejecting a busy-after-run attempt, and an appended second row set would be
//! rejected by the producer's duplicate-row check.

use std::process::Command;

#[test]
fn second_execution_replaces_first_attempt_rows() {
    let dir = std::env::temp_dir().join(format!(
        "probe-b2-stride-truncate-{}",
        std::process::id()
    ));
    let _ = std::fs::remove_dir_all(&dir);
    std::fs::create_dir_all(&dir).unwrap();
    let cells = dir.join("cells.tsv");
    std::fs::write(&cells, "gemm\t16\t16\t16\tf\tunit\n").unwrap();
    let out = dir.join("attempt.jsonl");

    for rep in ["0", "1"] {
        let status = Command::new(env!("CARGO_BIN_EXE_probe_b2_stride"))
            .arg("--cells-file")
            .arg(&cells)
            .args(["--candidates", "pad-0:0", "--rep", rep])
            .args([
                "--prime-ms",
                "0",
                "--samples",
                "1",
                "--min-sample-ms",
                "0",
                "--max-samples",
                "1",
                "--tol",
                "1e-10",
            ])
            .arg("--out")
            .arg(&out)
            .stdout(std::process::Stdio::null())
            .stderr(std::process::Stdio::null())
            .status()
            .expect("run probe_b2_stride");
        assert!(status.success(), "probe_b2_stride failed for rep {rep}: {status}");
    }

    let text = std::fs::read_to_string(&out).unwrap();
    let lines: Vec<&str> = text.lines().filter(|line| !line.trim().is_empty()).collect();
    assert_eq!(
        lines.len(),
        1,
        "second execution must replace the first attempt, got:\n{text}"
    );
    assert!(lines[0].contains("\"rep\":1"), "row is not from second run: {}", lines[0]);
    assert!(!lines[0].contains("\"rep\":0"), "stale first-run row remains: {}", lines[0]);
    let _ = std::fs::remove_dir_all(&dir);
}
