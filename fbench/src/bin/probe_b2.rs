//! Probe class B2: stride aliasing probe (`B2-stride-sensitivity`, #270/#281).
//!
//! Compares power-of-two leading dimensions (`ld_pad = 0`, `col-major-pow2`) against padded
//! leading dimensions (`ld_pad = 8`, `col-major-padded`) for `f64` `gemm` and `trsm` on one
//! thread (`Par::Seq`), checking naive reference correctness before priming or timing.

#![allow(clippy::needless_range_loop)]

#[path = "../probe_common.rs"]
mod probe_common;

use colmat::linalg::matmul::matmul;
use colmat::linalg::triangular_solve::solve_lower_triangular_in_place;
use colmat::{Accum, MatMut, MatRef, Par};
use probe_common::{
    build_lower_tri_f64, check_gemm_f64, check_trsm_f64, detect_isa, fill_f64, js,
    measure_samples, reference_gemm_f64, write_affinity_file, MatrixLayout, Order,
};
use std::fs::{File, OpenOptions};
use std::hint::black_box;
use std::io::{self, BufRead, BufReader, Write};
use std::path::PathBuf;
use std::process::ExitCode;
use std::time::Instant;

#[derive(Clone, Debug)]
struct CellSpec {
    primitive: String, // "gemm" or "trsm"
    m: usize,
    n: usize,
    k: usize,
    order: Order,
    group: String,
}

#[derive(Clone, Debug)]
struct CandSpec {
    name: String,
    ld_pad: usize,
    layout_class: String,
}

fn run_gemm_candidate(
    cell: &CellSpec,
    cand: &CandSpec,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
    tol: f64,
) -> (bool, f64, Vec<u64>, String) {
    let la = MatrixLayout::new(cell.m, cell.k, cell.order, cand.ld_pad);
    let lb = MatrixLayout::new(cell.k, cell.n, cell.order, cand.ld_pad);
    let lc = MatrixLayout::new(cell.m, cell.n, cell.order, cand.ld_pad);
    let a = fill_f64(la, 101);
    let b = fill_f64(lb, 103);
    let c_ref = reference_gemm_f64(cell.m, cell.n, cell.k, &a, la, &b, lb, lc);
    let mut c = vec![0.0_f64; lc.len];

    {
        let a_ref =
            unsafe { MatRef::from_raw_parts(a.as_ptr(), cell.m, cell.k, la.row_stride, la.col_stride) };
        let b_ref =
            unsafe { MatRef::from_raw_parts(b.as_ptr(), cell.k, cell.n, lb.row_stride, lb.col_stride) };
        let c_mut = unsafe {
            MatMut::from_raw_parts_mut(c.as_mut_ptr(), cell.m, cell.n, lc.row_stride, lc.col_stride)
        };
        matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, Par::Seq);
    }

    let (passed, residual) = check_gemm_f64(cell.m, cell.n, cell.k, &c, &c_ref, lc, tol);
    let strides_json = format!(
        "{{\"a\":[{},{}],\"b\":[{},{}],\"c\":[{},{}]}}",
        la.row_stride, la.col_stride, lb.row_stride, lb.col_stride, lc.row_stride, lc.col_stride
    );
    if !passed {
        return (false, residual, Vec::new(), strides_json);
    }

    let samples = measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
        c.fill(0.0);
        let a_ref =
            unsafe { MatRef::from_raw_parts(a.as_ptr(), cell.m, cell.k, la.row_stride, la.col_stride) };
        let b_ref =
            unsafe { MatRef::from_raw_parts(b.as_ptr(), cell.k, cell.n, lb.row_stride, lb.col_stride) };
        let c_mut = unsafe {
            MatMut::from_raw_parts_mut(c.as_mut_ptr(), cell.m, cell.n, lc.row_stride, lc.col_stride)
        };
        let t0 = Instant::now();
        matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, Par::Seq);
        let d = t0.elapsed();
        black_box(c[0]);
        d
    });
    (true, residual, samples, strides_json)
}

fn run_trsm_candidate(
    cell: &CellSpec,
    cand: &CandSpec,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
    tol: f64,
) -> (bool, f64, Vec<u64>, String) {
    let ll = MatrixLayout::new(cell.m, cell.m, cell.order, cand.ld_pad);
    let lx = MatrixLayout::new(cell.m, cell.n, cell.order, cand.ld_pad);
    let l = build_lower_tri_f64(ll);
    let b_orig = fill_f64(lx, 107);
    let mut x = b_orig.clone();

    {
        let l_ref =
            unsafe { MatRef::from_raw_parts(l.as_ptr(), cell.m, cell.m, ll.row_stride, ll.col_stride) };
        let x_mut = unsafe {
            MatMut::from_raw_parts_mut(x.as_mut_ptr(), cell.m, cell.n, lx.row_stride, lx.col_stride)
        };
        solve_lower_triangular_in_place(l_ref, x_mut, Par::Seq);
    }

    let (passed, residual) = check_trsm_f64(cell.m, cell.n, &l, ll, &x, &b_orig, lx, tol);
    let strides_json = format!(
        "{{\"l\":[{},{}],\"c\":[{},{}]}}",
        ll.row_stride, ll.col_stride, lx.row_stride, lx.col_stride
    );
    if !passed {
        return (false, residual, Vec::new(), strides_json);
    }

    let samples = measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
        x.copy_from_slice(&b_orig);
        let l_ref =
            unsafe { MatRef::from_raw_parts(l.as_ptr(), cell.m, cell.m, ll.row_stride, ll.col_stride) };
        let x_mut = unsafe {
            MatMut::from_raw_parts_mut(x.as_mut_ptr(), cell.m, cell.n, lx.row_stride, lx.col_stride)
        };
        let t0 = Instant::now();
        solve_lower_triangular_in_place(l_ref, x_mut, Par::Seq);
        let d = t0.elapsed();
        black_box(x[0]);
        d
    });
    (true, residual, samples, strides_json)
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
        if cols.len() != 6 {
            return Err(format!(
                "{}:{}: expected 6 columns (primitive, m, n, k, order, group)",
                path.display(),
                lineno + 1
            ));
        }
        out.push(CellSpec {
            primitive: cols[0].to_owned(),
            m: cols[1].parse().map_err(|e| format!("bad m: {e}"))?,
            n: cols[2].parse().map_err(|e| format!("bad n: {e}"))?,
            k: cols[3].parse().map_err(|e| format!("bad k: {e}"))?,
            order: Order::parse(cols[4])?,
            group: cols[5].to_owned(),
        });
    }
    Ok(out)
}

fn parse_candidates(spec: &str) -> Result<Vec<CandSpec>, String> {
    let mut out = Vec::new();
    for part in spec.split(',').filter(|p| !p.trim().is_empty()) {
        let items: Vec<&str> = part.split(':').collect();
        if items.len() != 3 {
            return Err(format!(
                "invalid candidate {part:?}; expected name:ld_pad:layout_class"
            ));
        }
        out.push(CandSpec {
            name: items[0].trim().to_owned(),
            ld_pad: items[1]
                .trim()
                .parse()
                .map_err(|e| format!("bad ld_pad: {e}"))?,
            layout_class: items[2].trim().to_owned(),
        });
    }
    if out.is_empty() {
        return Err("candidates list cannot be empty".to_owned());
    }
    Ok(out)
}

fn main() -> ExitCode {
    let mut args = std::env::args().skip(1);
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
                    "usage: probe_b2 --cells-file <tsv> --candidates <name:ld_pad:layout,...> [--rep R] [--prime-ms MS] [--samples N] [--min-sample-ms MS] [--max-samples N] [--tol TOL] [--out JSONL] [--affinity-out FILE]"
                );
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("probe_b2: unknown option {other}");
                return ExitCode::from(2);
            }
        }
    }

    if let Some(ref aff) = affinity_out {
        if let Err(e) = write_affinity_file(aff) {
            eprintln!("probe_b2: {e}");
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
            eprintln!("probe_b2: {e}");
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
            eprintln!("probe_b2: {e}");
            return ExitCode::from(2);
        }
    };

    let isa = detect_isa();
    let mut writer: Box<dyn Write> = match out_path {
        Some(p) => match OpenOptions::new().create(true).write(true).truncate(true).open(&p) {
            Ok(f) => Box::new(io::BufWriter::new(f)),
            Err(e) => {
                eprintln!("probe_b2: cannot open {}: {e}", p.display());
                return ExitCode::from(1);
            }
        },
        None => Box::new(io::BufWriter::new(io::stdout().lock())),
    };

    for cell in &cells {
        for cand in &cands {
            let (passed, residual, samples, strides_json) = match cell.primitive.as_str() {
                "gemm" => run_gemm_candidate(
                    cell,
                    cand,
                    prime_ms,
                    min_samples,
                    min_sample_ms,
                    max_samples,
                    tol,
                ),
                "trsm" => run_trsm_candidate(
                    cell,
                    cand,
                    prime_ms,
                    min_samples,
                    min_sample_ms,
                    max_samples,
                    tol,
                ),
                other => {
                    eprintln!("probe_b2: unsupported primitive {other:?}");
                    return ExitCode::from(2);
                }
            };
            // The output operand (C for gemm, X for trsm) is m x n with the candidate's padding.
            let out_layout = MatrixLayout::new(cell.m, cell.n, cell.order, cand.ld_pad);
            let samples_json: Vec<String> = samples.iter().map(|v| v.to_string()).collect();
            let res_json = if residual.is_finite() {
                format!("{residual:e}")
            } else {
                "null".to_owned()
            };
            let line = format!(
                concat!(
                    "{{\"primitive\":{},\"dtype\":\"f64\",\"m\":{},\"n\":{},\"k\":{},",
                    "\"order\":{},\"group\":{},\"candidate\":{},\"knob_value\":{},",
                    "\"layout_class\":{},\"width_requested\":1,\"width_effective\":1,",
                    "\"isa\":{},\"strides\":{},\"row_stride\":{},\"col_stride\":{},",
                    "\"rep\":{},\"passed\":{},\"residual\":{},\"samples_ns\":[{}]}}"
                ),
                js(&cell.primitive),
                cell.m,
                cell.n,
                cell.k,
                js(cell.order.label()),
                js(&cell.group),
                js(&cand.name),
                cand.ld_pad,
                js(&cand.layout_class),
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
                eprintln!("probe_b2: write failed: {e}");
                return ExitCode::from(1);
            }
        }
    }
    let _ = writer.flush();
    ExitCode::SUCCESS
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn b2_gemm_and_trsm_pass_for_pad0_and_pad8() {
        for primitive in ["gemm", "trsm"] {
            let cell = CellSpec {
                primitive: primitive.to_owned(),
                m: 32,
                n: 16,
                k: 32,
                order: Order::F,
                group: "test".to_owned(),
            };
            for (name, ld_pad, lc) in [
                ("pad-0", 0usize, "col-major-pow2"),
                ("pad-8", 8usize, "col-major-padded"),
            ] {
                let cand = CandSpec {
                    name: name.to_owned(),
                    ld_pad,
                    layout_class: lc.to_owned(),
                };
                let (ok, _res, samples, _strides) = if primitive == "gemm" {
                    run_gemm_candidate(&cell, &cand, 0, 3, 0, 5, 1.0e-10)
                } else {
                    run_trsm_candidate(&cell, &cand, 0, 3, 0, 5, 1.0e-10)
                };
                assert!(ok, "{primitive} {name} failed");
                assert_eq!(samples.len(), 3);
                assert!(samples.iter().all(|&ns| ns > 0));
            }
        }
    }
}
