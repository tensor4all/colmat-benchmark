//! Probe class T4p: team placement policy (`T4p-placement-policy`, #269/#281).
//!
//! Runs `colmat` `f64` GEMM on the same held `threadteam::Team` width under explicit
//! `ProcBind::Close` (`close`), `ProcBind::Spread` (`spread`), and `Pool::builder()`'s
//! default `[Auto, Close]` (`auto`), verifying naive `f64` GEMM correctness before priming or timing.

#![allow(clippy::needless_range_loop)]

#[path = "../probe_common.rs"]
mod probe_common;

use colmat::linalg::matmul::matmul;
use colmat::{Accum, MatMut, MatRef, Par};
use probe_common::{
    check_gemm_f64, detect_isa, fill_f64, js, measure_samples, reference_gemm_f64,
    write_affinity_file, MatrixLayout, Order,
};
use std::fs::{File, OpenOptions};
use std::hint::black_box;
use std::io::{self, BufRead, BufReader, Write};
use std::path::PathBuf;
use std::process::ExitCode;
use std::time::{Duration, Instant};

#[derive(Clone, Debug)]
struct CellSpec {
    m: usize,
    n: usize,
    k: usize,
    order: Order,
    group: String,
}

#[derive(Clone, Debug)]
struct CandSpec {
    name: String,
    policy: String, // "close", "spread", or "auto"
}

fn parse_cells_file(path: &PathBuf) -> Result<Vec<CellSpec>, String> {
    let fh = File::open(path).map_err(|e| format!("open {}: {e}", path.display()))?;
    let mut out = Vec::new();
    for (lineno, line) in BufReader::new(fh).lines().enumerate() {
        let line = line.map_err(|e| format!("read {}: {e}", path.display()))?;
        let trimmed = line.trim();
        if trimmed.is_empty() || trimmed.starts_with('#') {
            continue;
        }
        let cols: Vec<&str> = trimmed.split('\t').collect();
        if cols.len() != 5 {
            return Err(format!(
                "{}:{}: expected 5 columns (m, n, k, order, group)",
                path.display(),
                lineno + 1
            ));
        }
        out.push(CellSpec {
            m: cols[0].parse().map_err(|e| format!("bad m: {e}"))?,
            n: cols[1].parse().map_err(|e| format!("bad n: {e}"))?,
            k: cols[2].parse().map_err(|e| format!("bad k: {e}"))?,
            order: Order::parse(cols[3])?,
            group: cols[4].to_owned(),
        });
    }
    Ok(out)
}

fn parse_candidates(spec: &str) -> Result<Vec<CandSpec>, String> {
    let mut out = Vec::new();
    for part in spec.split(',').filter(|p| !p.trim().is_empty()) {
        let items: Vec<&str> = part.split(':').collect();
        if items.len() != 2 {
            return Err(format!("invalid candidate {part:?}; expected name:policy"));
        }
        out.push(CandSpec {
            name: items[0].trim().to_owned(),
            policy: items[1].trim().to_owned(),
        });
    }
    if out.is_empty() {
        return Err("candidates list cannot be empty".to_owned());
    }
    Ok(out)
}

#[cfg(feature = "fork-team")]
fn run_policy_gemm(
    cell: &CellSpec,
    width: usize,
    policy: &str,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
    tol: f64,
) -> Result<(bool, f64, String, Vec<u64>, String), String> {
    let la = MatrixLayout::new(cell.m, cell.k, cell.order, 0);
    let lb = MatrixLayout::new(cell.k, cell.n, cell.order, 0);
    let lc = MatrixLayout::new(cell.m, cell.n, cell.order, 0);
    let a = fill_f64(la, 211);
    let b = fill_f64(lb, 223);
    let c_ref = reference_gemm_f64(cell.m, cell.n, cell.k, &a, la, &b, lb, lc);
    let mut c = vec![0.0_f64; lc.len];
    let strides_json = format!(
        "{{\"a\":[{},{}],\"b\":[{},{}],\"c\":[{},{}]}}",
        la.row_stride, la.col_stride, lb.row_stride, lb.col_stride, lc.row_stride, lc.col_stride
    );

    let mut builder = threadteam::Pool::builder()
        .threads(width)
        .acquire_timeout(Duration::from_secs(30));
    builder = match policy {
        "close" => builder.proc_bind(&[threadteam::ProcBind::Close]),
        "spread" => builder.proc_bind(&[threadteam::ProcBind::Spread]),
        "auto" => builder, // Pool::builder() default [Auto, Close] placement policy
        other => return Err(format!("unsupported placement_policy {other:?}")),
    };
    let pool = builder
        .build()
        .map_err(|e| format!("pool build failed: {e}"))?;
    let actual_strategy = format!("{:?}", pool.proc_bind());
    let team = pool
        .into_team(width)
        .map_err(|_| "into_team failed".to_owned())?;
    let mut exec = team.exec(width);
    let (passed, residual, samples) = exec
        .team(|mut t| {
            let a_ref = unsafe {
                MatRef::from_raw_parts(a.as_ptr(), cell.m, cell.k, la.row_stride, la.col_stride)
            };
            let b_ref = unsafe {
                MatRef::from_raw_parts(b.as_ptr(), cell.k, cell.n, lb.row_stride, lb.col_stride)
            };
            {
                let c_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        c.as_mut_ptr(),
                        cell.m,
                        cell.n,
                        lc.row_stride,
                        lc.col_stride,
                    )
                };
                matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, Par::Team(t.reborrow()));
            }
            let (ok, res) = check_gemm_f64(cell.m, cell.n, cell.k, &c, &c_ref, lc, tol);
            if !ok {
                return (false, res, Vec::new());
            }
            let samples =
                measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
                    c.fill(0.0);
                    let c_mut = unsafe {
                        MatMut::from_raw_parts_mut(
                            c.as_mut_ptr(),
                            cell.m,
                            cell.n,
                            lc.row_stride,
                            lc.col_stride,
                        )
                    };
                    let t0 = Instant::now();
                    matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, Par::Team(t.reborrow()));
                    let d = t0.elapsed();
                    black_box(c[0]);
                    d
                });
            (true, res, samples)
        })
        .map_err(|_| "exec.team failed".to_owned())?;
    Ok((passed, residual, actual_strategy, samples, strides_json))
}

#[cfg(not(feature = "fork-team"))]
fn run_policy_gemm(
    _cell: &CellSpec,
    _width: usize,
    _policy: &str,
    _prime_ms: u64,
    _min_samples: usize,
    _min_sample_ms: u64,
    _max_samples: usize,
    _tol: f64,
) -> Result<(bool, f64, String, Vec<u64>, String), String> {
    Err("probe_t4p requires feature 'fork-team'".to_owned())
}

fn main() -> ExitCode {
    let mut args = std::env::args().skip(1);
    let mut width: usize = 2;
    let mut cells_file: Option<PathBuf> = None;
    let mut candidates_arg: Option<String> = None;
    let mut rep: usize = 0;
    let mut prime_ms: u64 = 250;
    let mut min_samples: usize = 11;
    let mut min_sample_ms: u64 = 50;
    let mut max_samples: usize = 201;
    let mut tol: f64 = 1.0e-10;
    let mut out_path: Option<PathBuf> = None;
    let mut affinity_out: Option<PathBuf> = None;

    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--width-requested" => width = args.next().and_then(|s| s.parse().ok()).unwrap_or(2),
            "--cells-file" => cells_file = args.next().map(PathBuf::from),
            "--candidates" => candidates_arg = args.next(),
            "--rep" => rep = args.next().and_then(|s| s.parse().ok()).unwrap_or(0),
            "--prime-ms" => prime_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(250),
            "--samples" => min_samples = args.next().and_then(|s| s.parse().ok()).unwrap_or(11),
            "--min-sample-ms" => {
                min_sample_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(50)
            }
            "--max-samples" => {
                max_samples = args.next().and_then(|s| s.parse().ok()).unwrap_or(201)
            }
            "--tol" => tol = args.next().and_then(|s| s.parse().ok()).unwrap_or(1.0e-10),
            "--out" => out_path = args.next().map(PathBuf::from),
            "--affinity-out" => affinity_out = args.next().map(PathBuf::from),
            "--help" | "-h" => {
                eprintln!(
                    "usage: probe_t4p --width-requested W --cells-file <tsv> --candidates <name:policy,...> [--rep R] [--prime-ms MS] [--samples N] [--min-sample-ms MS] [--max-samples N] [--tol TOL] [--out JSONL] [--affinity-out FILE]"
                );
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("probe_t4p: unknown option {other}");
                return ExitCode::from(2);
            }
        }
    }

    if let Some(ref aff) = affinity_out {
        if let Err(e) = write_affinity_file(aff) {
            eprintln!("probe_t4p: {e}");
            return ExitCode::from(1);
        }
    }

    let cells = match cells_file
        .as_ref()
        .ok_or_else(|| "missing --cells-file".to_owned())
        .and_then(parse_cells_file)
    {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_t4p: {e}");
            return ExitCode::from(2);
        }
    };
    let cands = match candidates_arg
        .as_deref()
        .ok_or_else(|| "missing --candidates".to_owned())
        .and_then(parse_candidates)
    {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_t4p: {e}");
            return ExitCode::from(2);
        }
    };

    let isa = detect_isa();
    let mut writer: Box<dyn Write> = match out_path {
        Some(p) => match OpenOptions::new().create(true).write(true).truncate(true).open(&p) {
            Ok(f) => Box::new(io::BufWriter::new(f)),
            Err(e) => {
                eprintln!("probe_t4p: cannot open {}: {e}", p.display());
                return ExitCode::from(1);
            }
        },
        None => Box::new(io::BufWriter::new(io::stdout().lock())),
    };

    for cell in &cells {
        for cand in &cands {
            let (passed, residual, actual_strategy, samples, strides_json) = match run_policy_gemm(
                cell,
                width,
                &cand.policy,
                prime_ms,
                min_samples,
                min_sample_ms,
                max_samples,
                tol,
            ) {
                Ok(r) => r,
                Err(e) => {
                    eprintln!("probe_t4p: {e}");
                    return ExitCode::from(1);
                }
            };
            let out_layout = MatrixLayout::new(cell.m, cell.n, cell.order, 0);
            let samples_json: Vec<String> = samples.iter().map(|v| v.to_string()).collect();
            let res_json = if residual.is_finite() {
                format!("{residual:e}")
            } else {
                "null".to_owned()
            };
            let line = format!(
                concat!(
                    "{{\"primitive\":\"gemm\",\"dtype\":\"f64\",\"m\":{},\"n\":{},\"k\":{},",
                    "\"order\":{},\"group\":{},\"candidate\":{},\"knob_value\":{},",
                    "\"placement_policy\":{},\"actual_pin_strategy\":{},",
                    "\"width_requested\":{},\"width_effective\":{},\"isa\":{},\"strides\":{},",
                    "\"row_stride\":{},\"col_stride\":{},\"rep\":{},\"passed\":{},",
                    "\"residual\":{},\"samples_ns\":[{}]}}"
                ),
                cell.m,
                cell.n,
                cell.k,
                js(cell.order.label()),
                js(&cell.group),
                js(&cand.name),
                js(&cand.policy),
                js(&cand.policy),
                js(&actual_strategy),
                width,
                width,
                js(&isa),
                strides_json,
                out_layout.row_stride,
                out_layout.col_stride,
                rep,
                passed,
                res_json,
                samples_json.join(","),
            );
            if let Err(e) = writeln!(writer, "{line}") {
                eprintln!("probe_t4p: write failed: {e}");
                return ExitCode::from(1);
            }
        }
    }
    let _ = writer.flush();
    ExitCode::SUCCESS
}

#[cfg(all(test, feature = "fork-team"))]
mod tests {
    use super::*;

    #[test]
    fn t4p_close_spread_auto_all_pass_gemm_check() {
        let cell = CellSpec {
            m: 32,
            n: 32,
            k: 32,
            order: Order::F,
            group: "test".to_owned(),
        };
        for policy in ["close", "spread", "auto"] {
            let (ok, res, strat, samples, _) =
                run_policy_gemm(&cell, 2, policy, 0, 3, 0, 5, 1.0e-10).expect("t4p");
            assert!(ok, "policy {policy} failed: residual={res}");
            assert!(!strat.is_empty());
            assert_eq!(samples.len(), 3);
        }
    }
}
