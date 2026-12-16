//! Probe class D: driver constants sweep (`D-driver-constants`, #281).
//!
//! Single-constant driver block/panel sweep for `f64` `llt` (`LltParams::block_size`) and `lu`
//! (`PartialPivLuParams::recursion_threshold` / `block_size`) on one thread (`Par::Seq`),
//! restoring input outside the timed region and checking `driver_residual_check <= tol` before
//! priming or timing.

#![allow(clippy::needless_range_loop)]

#[path = "../probe_common.rs"]
mod probe_common;

use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::cholesky::llt::factor as llt_factor;
use colmat::linalg::lu::partial_pivoting::factor as lu_factor;
use colmat::{Auto, MatMut, Par, ParShape, Spec};
use probe_common::{
    build_spd_f64, detect_isa, fill_f64, js, llt_residual, lu_residual, measure_samples,
    write_affinity_file, MatrixLayout, Order,
};
use std::fs::{File, OpenOptions};
use std::hint::black_box;
use std::io::{self, BufRead, BufReader, Write};
use std::path::PathBuf;
use std::process::ExitCode;
use std::time::Instant;

#[derive(Clone, Debug)]
struct CellSpec {
    driver: String, // "llt" or "lu"
    m: usize,
    n: usize,
    group: String,
}

#[derive(Clone, Debug)]
struct CandSpec {
    name: String,
    block_size: usize,
}

fn run_llt_candidate(
    cell: &CellSpec,
    cand: &CandSpec,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
    tol: f64,
) -> (bool, f64, usize, Vec<u64>, String) {
    let n = cell.m;
    let layout = MatrixLayout::new(n, n, Order::F, 0);
    let a_orig = build_spd_f64(layout);
    let mut a = a_orig.clone();

    let mut params = <llt_factor::LltParams as Auto<f64>>::auto();
    // One constant (#284): only `block_size` moves; `recursion_threshold` stays at its default.
    params.block_size = cand.block_size;
    let spec = Spec::new(params);
    let req = llt_factor::cholesky_in_place_scratch::<f64>(n, ParShape::Seq, spec);
    let scratch_bytes = req.size_bytes();
    let mut mem = MemBuffer::new(req);

    let ok_call = {
        let a_mut = unsafe {
            MatMut::from_raw_parts_mut(a.as_mut_ptr(), n, n, layout.row_stride, layout.col_stride)
        };
        llt_factor::cholesky_in_place(
            a_mut,
            Default::default(),
            Par::Seq,
            MemStack::new(&mut mem),
            spec,
        )
        .is_ok()
    };
    let strides_json = format!("{{\"a\":[{},{}]}}", layout.row_stride, layout.col_stride);
    if !ok_call {
        return (false, f64::INFINITY, scratch_bytes, Vec::new(), strides_json);
    }

    let residual = llt_residual(
        n,
        &|i, j| (a_orig[layout.offset(i, j)], 0.0),
        &|i, j| (a[layout.offset(i, j)], 0.0),
        false,
    );
    let passed = residual.is_finite() && residual <= tol;
    if !passed {
        return (false, residual, scratch_bytes, Vec::new(), strides_json);
    }

    let samples = measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
        a.copy_from_slice(&a_orig);
        let a_mut = unsafe {
            MatMut::from_raw_parts_mut(a.as_mut_ptr(), n, n, layout.row_stride, layout.col_stride)
        };
        let t0 = Instant::now();
        let _ = llt_factor::cholesky_in_place(
            a_mut,
            Default::default(),
            Par::Seq,
            MemStack::new(&mut mem),
            spec,
        );
        let d = t0.elapsed();
        black_box(a[0]);
        d
    });
    (true, residual, scratch_bytes, samples, strides_json)
}

fn run_lu_candidate(
    cell: &CellSpec,
    cand: &CandSpec,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
    tol: f64,
) -> (bool, f64, usize, Vec<u64>, String) {
    let n = cell.m;
    let layout = MatrixLayout::new(n, n, Order::F, 0);
    let a_orig = fill_f64(layout, 1);
    let mut a = a_orig.clone();
    let mut perm = vec![0usize; n];
    let mut perm_inv = vec![0usize; n];

    let mut params = <lu_factor::PartialPivLuParams as Auto<f64>>::auto();
    // One constant (#284): colmat's partial-pivoting LU blocks by `recursion_threshold` (its
    // `block_size` field is not read by `lu_in_place`), so that is the only field swept here.
    params.recursion_threshold = cand.block_size;
    let spec = Spec::new(params);
    let req = lu_factor::lu_in_place_scratch::<usize, f64>(n, n, ParShape::Seq, spec);
    let scratch_bytes = req.size_bytes();
    let mut mem = MemBuffer::new(req);

    {
        let a_mut = unsafe {
            MatMut::from_raw_parts_mut(a.as_mut_ptr(), n, n, layout.row_stride, layout.col_stride)
        };
        let _ = lu_factor::lu_in_place(
            a_mut,
            &mut perm,
            &mut perm_inv,
            Par::Seq,
            MemStack::new(&mut mem),
            spec,
        );
    }

    let strides_json = format!("{{\"a\":[{},{}]}}", layout.row_stride, layout.col_stride);
    let residual = lu_residual(
        n,
        &|i, j| (a_orig[layout.offset(i, j)], 0.0),
        &|i, j| (a[layout.offset(i, j)], 0.0),
        &perm,
        false,
    );
    let passed = residual.is_finite() && residual <= tol;
    if !passed {
        return (false, residual, scratch_bytes, Vec::new(), strides_json);
    }

    let samples = measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
        a.copy_from_slice(&a_orig);
        let a_mut = unsafe {
            MatMut::from_raw_parts_mut(a.as_mut_ptr(), n, n, layout.row_stride, layout.col_stride)
        };
        let t0 = Instant::now();
        let _ = lu_factor::lu_in_place(
            a_mut,
            &mut perm,
            &mut perm_inv,
            Par::Seq,
            MemStack::new(&mut mem),
            spec,
        );
        let d = t0.elapsed();
        black_box(a[0]);
        d
    });
    (true, residual, scratch_bytes, samples, strides_json)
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
        if cols.len() != 4 {
            return Err(format!(
                "{}:{}: expected 4 columns (driver, m, n, group)",
                path.display(),
                lineno + 1
            ));
        }
        let cell = CellSpec {
            driver: cols[0].to_owned(),
            m: cols[1].parse().map_err(|e| format!("bad m: {e}"))?,
            n: cols[2].parse().map_err(|e| format!("bad n: {e}"))?,
            group: cols[3].to_owned(),
        };
        // The drivers factor an n x n matrix built from `m`; a non-square cell would be
        // recorded with an `n` that was never measured, so refuse it instead.
        if cell.m != cell.n {
            return Err(format!(
                "{}:{}: probe_d drivers are square; got m={} n={}",
                path.display(),
                lineno + 1,
                cell.m,
                cell.n
            ));
        }
        out.push(cell);
    }
    Ok(out)
}

fn parse_candidates(spec: &str) -> Result<Vec<CandSpec>, String> {
    let mut out = Vec::new();
    for part in spec.split(',').filter(|p| !p.trim().is_empty()) {
        let items: Vec<&str> = part.split(':').collect();
        if items.len() != 2 {
            return Err(format!("invalid candidate {part:?}; expected name:block_size"));
        }
        out.push(CandSpec {
            name: items[0].trim().to_owned(),
            block_size: items[1]
                .trim()
                .parse()
                .map_err(|e| format!("bad block_size: {e}"))?,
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
    let mut tol: f64 = 100.0;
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
            "--tol" => tol = args.next().and_then(|s| s.parse().ok()).unwrap_or(100.0),
            "--out" => out_path = args.next().map(PathBuf::from),
            "--affinity-out" => affinity_out = args.next().map(PathBuf::from),
            "--help" | "-h" => {
                eprintln!(
                    "usage: probe_d --cells-file <tsv> --candidates <name:block_size,...> [--rep R] [--prime-ms MS] [--samples N] [--min-sample-ms MS] [--max-samples N] [--tol TOL] [--out JSONL] [--affinity-out FILE]"
                );
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("probe_d: unknown option {other}");
                return ExitCode::from(2);
            }
        }
    }

    if let Some(ref aff) = affinity_out {
        if let Err(e) = write_affinity_file(aff) {
            eprintln!("probe_d: {e}");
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
            eprintln!("probe_d: {e}");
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
            eprintln!("probe_d: {e}");
            return ExitCode::from(2);
        }
    };

    let isa = detect_isa();
    let mut writer: Box<dyn Write> = match out_path {
        Some(p) => match OpenOptions::new().create(true).write(true).truncate(true).open(&p) {
            Ok(f) => Box::new(io::BufWriter::new(f)),
            Err(e) => {
                eprintln!("probe_d: cannot open {}: {e}", p.display());
                return ExitCode::from(1);
            }
        },
        None => Box::new(io::BufWriter::new(io::stdout().lock())),
    };

    for cell in &cells {
        for cand in &cands {
            let (passed, residual, scratch_bytes, samples, strides_json) =
                match cell.driver.as_str() {
                    "llt" => run_llt_candidate(
                        cell,
                        cand,
                        prime_ms,
                        min_samples,
                        min_sample_ms,
                        max_samples,
                        tol,
                    ),
                    "lu" => run_lu_candidate(
                        cell,
                        cand,
                        prime_ms,
                        min_samples,
                        min_sample_ms,
                        max_samples,
                        tol,
                    ),
                    other => {
                        eprintln!("probe_d: unsupported driver {other:?}");
                        return ExitCode::from(2);
                    }
                };
            let samples_json: Vec<String> = samples.iter().map(|v| v.to_string()).collect();
            let res_json = if residual.is_finite() {
                format!("{residual:e}")
            } else {
                "null".to_owned()
            };
            let line = format!(
                concat!(
                    "{{\"driver\":{},\"dtype\":\"f64\",\"m\":{},\"n\":{},\"k\":null,\"order\":\"f\",",
                    "\"group\":{},\"candidate\":{},\"knob_value\":{},\"layout_class\":\"col-major\",",
                    "\"width_requested\":1,\"width_effective\":1,\"isa\":{},\"strides\":{},",
                    "\"row_stride\":1,\"col_stride\":{},\"scratch_bytes\":{},",
                    "\"rep\":{},\"passed\":{},\"residual\":{},\"samples_ns\":[{}]}}"
                ),
                js(&cell.driver),
                cell.m,
                cell.n,
                js(&cell.group),
                js(&cand.name),
                cand.block_size,
                js(&isa),
                strides_json,
                cell.m,
                scratch_bytes,
                rep,
                passed,
                res_json,
                samples_json.join(","),
            );
            if let Err(e) = writeln!(writer, "{line}") {
                eprintln!("probe_d: write failed: {e}");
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
    fn driver_block_sweep_passes_for_llt_and_lu() {
        for driver in ["llt", "lu"] {
            let cell = CellSpec {
                driver: driver.to_owned(),
                m: 64,
                n: 64,
                group: "test".to_owned(),
            };
            for bs in [16usize, 32, 64] {
                let cand = CandSpec {
                    name: format!("block-{bs}"),
                    block_size: bs,
                };
                let (ok, res, sb, samples, _) = if driver == "llt" {
                    run_llt_candidate(&cell, &cand, 0, 3, 0, 5, 100.0)
                } else {
                    run_lu_candidate(&cell, &cand, 0, 3, 0, 5, 100.0)
                };
                assert!(ok, "{driver} bs={bs} failed: residual={res}");
                assert!(sb > 0);
                assert_eq!(samples.len(), 3);
            }
        }
    }
}
