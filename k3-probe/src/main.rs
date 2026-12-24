//! Probe class K3: the copy kernels of colmat-next-rs on one thread (#340).
//!
//! Each kernel is the library's own, called through its public entry: `copy_across_layouts`
//! (layout copy), `MatMut::copy_from_triangular_lower` (triangular copy, which picks tiles by
//! `tile_copy_pays`) and, for RHS staging, the `MatMut::copy_from` round trip `trsm` runs into
//! and out of its staged buffer. B packing is `t4a-private-gemm-x86`'s own `pack_rhs`, reached
//! through its `bench-probe` hook (x86_64 only).

use colmat_core::layout::{copy_across_layouts, tile_copy_pays};
use colmat_core::{Mat, MatMut, Par};
use next_probes::{
    detect_isa, json_str, measure_samples, parse_candidates, parse_cells_file, parse_timing_args,
    truncate_out, write_affinity_file, write_row,
};
use std::hint::black_box;
use std::path::Path;
use std::process::ExitCode;
use std::time::{Duration, Instant};

/// Elements copied per sample: a small copy is repeated so that one sample is far above the
/// clock's resolution. The recorded sample is the time of one copy.
const ELEMS_PER_SAMPLE: usize = 1 << 16;

fn value(i: usize, j: usize) -> f64 {
    (i * 4096 + j + 1) as f64
}

/// The column stride of `trsm`'s staged buffer. colmat-next-rs keeps this private
/// (`trsm::stage::staged_stride`), so it is restated here: a layout parameter, not a kernel.
fn staged_stride(rows: usize) -> usize {
    if (rows * size_of::<f64>()).is_multiple_of(1024) {
        rows + 64 / size_of::<f64>()
    } else {
        rows
    }
}

struct Measured {
    samples: Vec<u64>,
    passed: bool,
    kernel: &'static str,
    strides: (usize, usize),
}

/// The strip width gemm packs B with for an f64 product of `rows` rows, on the x86 kernel
/// colmat-next-rs picks on this host. gemm keeps this private (`kernel_geometry`), so it is
/// restated here: a layout parameter, not a kernel.
#[cfg(target_arch = "x86_64")]
fn pack_b_width(rows: usize) -> Result<(usize, &'static str), String> {
    use colmat_base::host::X86Kernel;
    match colmat_base::host::info().x86_kernel() {
        X86Kernel::Avx512 if rows <= 48 => Ok((8, "pack_rhs_nr8")),
        X86Kernel::Avx512 | X86Kernel::Avx2 => Ok((4, "pack_rhs_nr4")),
        X86Kernel::None => Err("pack_b needs an AVX2 or AVX-512 host".to_owned()),
    }
}

/// Pack the `k x n` matrix `src` (element strides `rs`, `cs`) into `dst` in strips of `nr`
/// columns and return the time the hook reports for the packing alone.
#[cfg(target_arch = "x86_64")]
fn pack_b(src: &[f64], dst: &mut [f64], k: usize, n: usize, nr: usize, rs: usize, cs: usize) -> Duration {
    assert!(src.len() >= k * n && dst.len() >= k * n);
    assert!((rs == 1 && cs == k) || (rs == n && cs == 1));
    // SAFETY: the asserts above keep every element `(i, j)`, `i < k`, `j < n`, inside `src`; `dst`
    // holds `k * n` elements and is a unique borrow, so it does not overlap `src`.
    let (elapsed, _) = unsafe {
        private_gemm_x86::bench_probe::pack_b(
            private_gemm_x86::DType::F64,
            k,
            n,
            nr,
            dst.as_mut_ptr().cast(),
            src.as_ptr().cast(),
            rs as isize,
            cs as isize,
        )
    };
    elapsed
}

/// B packing of an `m`-deep, `n`-column right-hand side (`m` also stands for the product's rows).
#[cfg(target_arch = "x86_64")]
fn measure_pack_b(
    m: usize,
    n: usize,
    order: &str,
    timing: (u64, usize, u64, usize),
) -> Result<Measured, String> {
    let (prime_ms, min_samples, min_sample_ms, max_samples) = timing;
    let reps = (ELEMS_PER_SAMPLE / (m * n)).max(1);
    let (nr, kernel) = pack_b_width(m)?;
    let (rs, cs) = match order {
        "f" => (1, m),
        "c" => (n, 1),
        other => return Err(format!("unsupported order {other:?}")),
    };
    let mut src = vec![0.0f64; m * n];
    for i in 0..m {
        for j in 0..n {
            src[i * rs + j * cs] = value(i, j);
        }
    }
    let mut dst = vec![-1.0f64; m * n];
    let samples = measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
        let mut total = Duration::ZERO;
        for _ in 0..reps {
            total += pack_b(black_box(&src), &mut dst, m, n, nr, rs, cs);
        }
        total / reps as u32
    });
    // Verified outside the timed loop, from a sentinel, so a no-op pack cannot pass. Strip `s`
    // holds its `width` columns row by row.
    dst.fill(-1.0);
    pack_b(&src, &mut dst, m, n, nr, rs, cs);
    let passed = (0..n).all(|j| {
        let first = j - j % nr;
        let width = (n - first).min(nr);
        (0..m).all(|i| dst[first * m + i * width + (j - first)] == value(i, j))
    });
    Ok(Measured { samples, passed, kernel, strides: (rs, cs) })
}

#[cfg(not(target_arch = "x86_64"))]
fn measure_pack_b(
    _m: usize,
    _n: usize,
    _order: &str,
    _timing: (u64, usize, u64, usize),
) -> Result<Measured, String> {
    Err("pack_b is t4a-private-gemm-x86's packing: x86_64 only".to_owned())
}

fn measure(
    target: &str,
    m: usize,
    n: usize,
    order: &str,
    ld: usize,
    timing: (u64, usize, u64, usize),
) -> Result<Measured, String> {
    let (prime_ms, min_samples, min_sample_ms, max_samples) = timing;
    let reps = (ELEMS_PER_SAMPLE / (m * n)).max(1);
    let sample = |copy: &mut dyn FnMut()| {
        measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
            let t0 = Instant::now();
            for _ in 0..reps {
                copy();
            }
            t0.elapsed() / reps as u32
        })
    };
    // The source in the cell's order: column-major (`f`) or row-major (`c`).
    let col_major = Mat::<f64>::from_fn(m, n, value);
    let row_major = Mat::<f64>::from_fn(n, m, |j, i| value(i, j));
    let (src, strides) = match order {
        "f" => (col_major.as_ref(), (1, m)),
        "c" => (row_major.as_ref().transpose(), (n, 1)),
        other => return Err(format!("unsupported order {other:?}")),
    };
    match target {
        "pack_b" => measure_pack_b(m, n, order, timing),
        // Into the other layout.
        "layout_copy" => {
            let mut other = match order {
                "f" => Mat::<f64>::zeros(n, m),
                _ => Mat::<f64>::zeros(m, n),
            };
            let mut dst = match order {
                "f" => other.as_mut().transpose_mut(),
                _ => other.as_mut(),
            };
            let samples = sample(&mut || {
                copy_across_layouts(dst.as_mut(), black_box(src), Par::Seq);
                black_box(dst.as_mut());
            });
            let passed = (0..n).all(|j| (0..m).all(|i| dst[(i, j)] == value(i, j)));
            Ok(Measured { samples, passed, kernel: "tiled", strides })
        }
        // The lower triangle into a column-major destination.
        "tri_copy" => {
            let mut dst = Mat::<f64>::from_fn(m, n, |_, _| -1.0);
            let samples = sample(&mut || {
                dst.as_mut().copy_from_triangular_lower(black_box(src));
                black_box(dst.as_mut());
            });
            let passed = (0..n).all(|j| {
                (0..m).all(|i| dst[(i, j)] == if i >= j { value(i, j) } else { -1.0 })
            });
            // The library's own predicate, under the conditions its triangular copy checks.
            let tiled = order == "c" && tile_copy_pays::<f64>(m, n, m as isize, n as isize);
            let kernel = if tiled { "tiled" } else { "elementwise" };
            Ok(Measured { samples, passed, kernel, strides })
        }
        // Right-hand sides of stride `ld` into the staged buffer and back.
        "stage_rhs" => {
            if order != "f" || ld <= m {
                return Err(format!("stage_rhs needs a column-major source with ld > m, got {order} ld={ld}"));
            }
            let mut owner = vec![0.0f64; ld * n];
            let stride = staged_stride(m);
            let mut buf = vec![0.0f64; stride * n];
            let samples = {
                let mut rhs = MatMut::from_column_major_slice_with_stride_mut(&mut owner, m, n, ld);
                rhs.copy_from(col_major.as_ref());
                let mut staged =
                    MatMut::from_column_major_slice_with_stride_mut(&mut buf, m, n, stride);
                sample(&mut || {
                    staged.copy_from(black_box(rhs.as_ref()));
                    rhs.copy_from(black_box(staged.as_ref()));
                })
            };
            // Verify each leg outside the timed loop with its destination reset to a sentinel,
            // so a no-op copy in either direction cannot pass.
            buf.fill(-1.0);
            let mut staged =
                MatMut::from_column_major_slice_with_stride_mut(&mut buf, m, n, stride);
            let staged_ok = {
                let rhs = MatMut::from_column_major_slice_with_stride_mut(&mut owner, m, n, ld);
                staged.copy_from(rhs.as_ref());
                (0..n).all(|j| (0..m).all(|i| staged[(i, j)] == value(i, j)))
            };
            owner.fill(-1.0);
            let mut rhs = MatMut::from_column_major_slice_with_stride_mut(&mut owner, m, n, ld);
            rhs.copy_from(staged.as_ref());
            let restored_ok = (0..n).all(|j| (0..m).all(|i| rhs[(i, j)] == value(i, j)));
            let passed = staged_ok && restored_ok;
            Ok(Measured { samples, passed, kernel: "copy_from_round_trip", strides: (1, ld) })
        }
        other => Err(format!("unsupported K3 primitive {other:?}")),
    }
}

fn run() -> Result<(), String> {
    let cfg = parse_timing_args()?;
    truncate_out(cfg.out.as_deref())?;
    if let Some(p) = cfg.affinity_out.as_deref() {
        write_affinity_file(Path::new(p))?;
    }
    if cfg.width_requested != 1 {
        return Err(format!("copy probes run on one thread, got width={}", cfg.width_requested));
    }
    // Columns: target, dtype, m, n, k (the source column stride of `stage_rhs`, else null),
    // order, group.
    let cells = parse_cells_file(Path::new(&cfg.cells_file), true)?;
    let cands = parse_candidates(&cfg.candidates)?;
    let isa = detect_isa();
    for cell in &cells {
        if cell.dtype != "f64" {
            return Err(format!("unsupported dtype {:?}", cell.dtype));
        }
        let (m, n) = (cell.m, cell.n);
        for (cand, knob_value) in &cands {
            if knob_value != "default" {
                return Err(format!("unknown K3 candidate knob_value {knob_value:?}"));
            }
            let timing = (cfg.prime_ms, cfg.samples, cfg.min_sample_ms, cfg.max_samples);
            let r = measure(&cell.target, m, n, &cell.order, cell.k.unwrap_or(0), timing)?;
            let (rs, cs) = r.strides;
            let ld_pad = if cell.target == "stage_rhs" { cs - m } else { 0 };
            let layout = match (cell.order.as_str(), ld_pad) {
                ("c", _) => "row-major",
                (_, 0) => "col-major",
                _ => "col-major-padded",
            };
            let samples = r.samples.iter().map(u64::to_string).collect::<Vec<_>>().join(",");
            let residual = if r.passed { "0.0" } else { "null" };
            let row = format!(
                "{{\"primitive\":{},\"dtype\":\"f64\",\"m\":{m},\"n\":{n},\"k\":null,\"order\":{},\"group\":{},\"candidate\":{},\"knob_value\":{},\"kernel\":{},\"width_requested\":1,\"width_effective\":1,\"layout_class\":\"{layout}\",\"ld_pad\":{ld_pad},\"strides\":{{\"a\":[{rs},{cs}]}},\"row_stride\":{rs},\"col_stride\":{cs},\"isa\":{},\"rep\":{},\"residual\":{residual},\"passed\":{},\"samples_ns\":[{samples}]}}",
                json_str(&cell.target),
                json_str(&cell.order),
                json_str(&cell.group),
                json_str(cand),
                json_str(knob_value),
                json_str(r.kernel),
                json_str(&isa),
                cfg.rep,
                r.passed,
            );
            write_row(cfg.out.as_deref(), &row)?;
        }
    }
    Ok(())
}

fn main() -> ExitCode {
    match run() {
        Ok(()) => ExitCode::SUCCESS,
        Err(e) => {
            eprintln!("probe_k3: {e}");
            ExitCode::FAILURE
        }
    }
}
