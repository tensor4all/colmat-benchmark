//! Probe class B2 (#270): extended stride sensitivity probe for `gemm`, `trsm`,
//! `trsm_unit_lower` (`colmat-rs#234` U-panel reproduction), `gemmt`, and `syrk`.
//!
//! Covers both column-major (F) and row-major (C) storage orders across power-of-two
//! leading dimensions (`ld = 512`, `1024`), padded strides (`ld = 520`, `1032`), and
//! cliff neighbors (`1023`, `1025`) on one thread (`Par::Seq`).

#![allow(clippy::needless_range_loop)]

use colmat::linalg::matmul::matmul;
use colmat::linalg::matmul::triangular::{matmul as tri_matmul, BlockStructure};
use colmat::linalg::triangular_solve::{
    solve_lower_triangular_in_place, solve_unit_lower_triangular_in_place,
};
use colmat::{Accum, MatMut, MatRef, Par};
use std::fs::{File, OpenOptions};
use std::hint::black_box;
use std::io::{self, BufRead, BufReader, Write};
use std::path::{Path, PathBuf};
use std::process::ExitCode;
use std::time::{Duration, Instant};

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
enum Order {
    F,
    C,
}

impl Order {
    fn parse(raw: &str) -> Result<Self, String> {
        match raw.trim().to_ascii_lowercase().as_str() {
            "f" | "col" | "col-major" => Ok(Self::F),
            "c" | "row" | "row-major" => Ok(Self::C),
            other => Err(format!("unsupported order {other:?}; expected 'f' or 'c'")),
        }
    }

    fn as_str(self) -> &'static str {
        match self {
            Self::F => "f",
            Self::C => "c",
        }
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
struct MatrixLayout {
    rows: usize,
    cols: usize,
    row_stride: isize,
    col_stride: isize,
    ld: usize,
    ld_pad: usize,
    order: Order,
    len: usize,
}

impl MatrixLayout {
    fn new(rows: usize, cols: usize, order: Order, ld_pad: usize) -> Self {
        match order {
            Order::F => {
                let ld = rows + ld_pad;
                Self {
                    rows,
                    cols,
                    row_stride: 1,
                    col_stride: ld as isize,
                    ld,
                    ld_pad,
                    order,
                    len: ld.saturating_mul(cols).max(1),
                }
            }
            Order::C => {
                let ld = cols + ld_pad;
                Self {
                    rows,
                    cols,
                    row_stride: ld as isize,
                    col_stride: 1,
                    ld,
                    ld_pad,
                    order,
                    len: ld.saturating_mul(rows).max(1),
                }
            }
        }
    }

    #[inline]
    fn idx(self, i: usize, j: usize) -> usize {
        (i as isize * self.row_stride + j as isize * self.col_stride) as usize
    }
}

#[derive(Clone, Debug)]
struct CellSpec {
    primitive: String,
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
}

fn is_power_of_two(v: usize) -> bool {
    v > 0 && (v & (v - 1)) == 0
}

fn classify_layout(order: Order, ld_pad: usize, ld: usize) -> &'static str {
    match (order, ld_pad > 0, ld >= 128 && is_power_of_two(ld)) {
        (Order::F, true, _) => "col-major-padded",
        (Order::F, false, true) => "col-major-pow2",
        (Order::F, false, false) => "col-major",
        (Order::C, true, _) => "row-major-padded",
        (Order::C, false, true) => "row-major-pow2",
        (Order::C, false, false) => "row-major",
    }
}

fn detect_isa() -> String {
    #[cfg(target_arch = "x86_64")]
    {
        let mut feats = vec!["x86_64"];
        if std::is_x86_feature_detected!("avx512f") {
            feats.push("avx512f");
        }
        if std::is_x86_feature_detected!("avx512dq") {
            feats.push("avx512dq");
        }
        if std::is_x86_feature_detected!("avx512bw") {
            feats.push("avx512bw");
        }
        if std::is_x86_feature_detected!("avx512vl") {
            feats.push("avx512vl");
        }
        if std::is_x86_feature_detected!("avx2") {
            feats.push("avx2");
        }
        if std::is_x86_feature_detected!("fma") {
            feats.push("fma");
        }
        feats.join("+")
    }
    #[cfg(target_arch = "aarch64")]
    {
        "aarch64+neon".to_owned()
    }
    #[cfg(not(any(target_arch = "x86_64", target_arch = "aarch64")))]
    {
        std::env::consts::ARCH.to_owned()
    }
}

fn json_escape(s: &str) -> String {
    let mut out = String::with_capacity(s.len() + 2);
    out.push('"');
    for ch in s.chars() {
        match ch {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
            c => out.push(c),
        }
    }
    out.push('"');
    out
}

fn read_cpus_allowed_list() -> String {
    if let Ok(text) = std::fs::read_to_string("/proc/self/status") {
        for line in text.lines() {
            if let Some(rest) = line.strip_prefix("Cpus_allowed_list:") {
                return rest.trim().to_owned();
            }
        }
    }
    String::new()
}

fn write_affinity_file(path: &Path) -> io::Result<()> {
    let cpus = read_cpus_allowed_list();
    let placement = std::env::var("FBENCH_PLACEMENT").unwrap_or_else(|_| "unknown".to_owned());
    let mut fh = File::create(path)?;
    writeln!(
        fh,
        "{{\"Cpus_allowed_list\":{},\"placement\":{}}}",
        json_escape(&cpus),
        json_escape(&placement)
    )
}

fn splitmix64(state: &mut u64) -> u64 {
    *state = state.wrapping_add(0x9e37_79b9_7f4a_7c15);
    let mut z = *state;
    z = (z ^ (z >> 30)).wrapping_mul(0xbf58_476d_1ce4_e5b9);
    z = (z ^ (z >> 27)).wrapping_mul(0x94d0_49bb_1331_11eb);
    z ^ (z >> 31)
}

fn next_f64(state: &mut u64) -> f64 {
    let bits = splitmix64(state) >> 11;
    let unit = (bits as f64) * (1.0 / ((1u64 << 53) as f64));
    unit * 2.0 - 1.0
}

fn fill_f64(layout: MatrixLayout, seed: u64) -> Vec<f64> {
    let mut state = seed ^ ((layout.rows as u64) << 20) ^ (layout.cols as u64);
    let mut buf = vec![0.0_f64; layout.len];
    for j in 0..layout.cols {
        for i in 0..layout.rows {
            buf[layout.idx(i, j)] = next_f64(&mut state);
        }
    }
    buf
}

fn build_lower_tri_f64(layout: MatrixLayout, unit_diag: bool, seed: u64) -> Vec<f64> {
    assert_eq!(layout.rows, layout.cols);
    let m = layout.rows;
    let mut state = seed ^ (m as u64);
    let mut buf = vec![0.0_f64; layout.len];
    let scale = 0.25 / (m.max(1) as f64);
    for j in 0..m {
        for i in j..m {
            let v = if i == j {
                if unit_diag {
                    1.0
                } else {
                    4.0 + 0.5 * next_f64(&mut state).abs()
                }
            } else {
                scale * next_f64(&mut state)
            };
            buf[layout.idx(i, j)] = v;
        }
    }
    buf
}

fn copy_active(src: &[f64], dst: &mut [f64], layout: MatrixLayout) {
    match layout.order {
        Order::F => {
            for j in 0..layout.cols {
                let off = j * layout.ld;
                dst[off..off + layout.rows].copy_from_slice(&src[off..off + layout.rows]);
            }
        }
        Order::C => {
            for i in 0..layout.rows {
                let off = i * layout.ld;
                dst[off..off + layout.cols].copy_from_slice(&src[off..off + layout.cols]);
            }
        }
    }
}

fn zero_active(dst: &mut [f64], layout: MatrixLayout) {
    match layout.order {
        Order::F => {
            for j in 0..layout.cols {
                let off = j * layout.ld;
                dst[off..off + layout.rows].fill(0.0);
            }
        }
        Order::C => {
            for i in 0..layout.rows {
                let off = i * layout.ld;
                dst[off..off + layout.cols].fill(0.0);
            }
        }
    }
}

/// Deterministic spot-check + full verification for GEMM/GEMMT/SYRK:
/// computes exact reference using cache-friendly loop order.
fn check_gemm_f64(
    m: usize,
    n: usize,
    k: usize,
    a: &[f64],
    la: MatrixLayout,
    b: &[f64],
    lb: MatrixLayout,
    c: &[f64],
    lc: MatrixLayout,
    lower_only: bool,
    b_is_a_trans: bool,
    tol: f64,
) -> (bool, f64) {
    let mut ref_buf = vec![0.0_f64; m * n];
    // Row-major dense ref_buf[i * n + j].
    if b_is_a_trans {
        // C = A * A^T, A is m x k
        for i in 0..m {
            let j_end = if lower_only { i + 1 } else { n };
            for j in 0..j_end {
                let mut sum = 0.0_f64;
                for p in 0..k {
                    sum += a[la.idx(i, p)] * a[la.idx(j, p)];
                }
                ref_buf[i * n + j] = sum;
            }
        }
    } else {
        for p in 0..k {
            for i in 0..m {
                let a_ip = a[la.idx(i, p)];
                let j_end = if lower_only { (i + 1).min(n) } else { n };
                let row_off = i * n;
                for j in 0..j_end {
                    ref_buf[row_off + j] += a_ip * b[lb.idx(p, j)];
                }
            }
        }
    }

    let mut diff_sq = 0.0_f64;
    let mut ref_sq = 0.0_f64;
    for i in 0..m {
        let j_end = if lower_only { (i + 1).min(n) } else { n };
        for j in 0..j_end {
            let r = ref_buf[i * n + j];
            let v = c[lc.idx(i, j)];
            if !v.is_finite() {
                return (false, f64::INFINITY);
            }
            let d = v - r;
            diff_sq += d * d;
            ref_sq += r * r;
        }
    }
    let scale = (m.max(n).max(k) as f64) * ref_sq.sqrt().max(1.0);
    let residual = diff_sq.sqrt() / scale;
    (residual.is_finite() && residual <= tol, residual)
}

fn check_trsm_f64(
    m: usize,
    n: usize,
    l: &[f64],
    ll: MatrixLayout,
    x: &[f64],
    b_orig: &[f64],
    lx: MatrixLayout,
    unit_diag: bool,
    tol: f64,
) -> (bool, f64) {
    let mut diff_sq = 0.0_f64;
    let mut rhs_sq = 0.0_f64;
    for j in 0..n {
        for i in 0..m {
            let mut acc = 0.0_f64;
            for p in 0..i {
                acc += l[ll.idx(i, p)] * x[lx.idx(p, j)];
            }
            let diag = if unit_diag { 1.0 } else { l[ll.idx(i, i)] };
            let x_ij = x[lx.idx(i, j)];
            if !x_ij.is_finite() {
                return (false, f64::INFINITY);
            }
            acc += diag * x_ij;
            let b_ij = b_orig[lx.idx(i, j)];
            let d = acc - b_ij;
            diff_sq += d * d;
            rhs_sq += b_ij * b_ij;
        }
    }
    let scale = (m.max(n) as f64) * rhs_sq.sqrt().max(1.0);
    let residual = diff_sq.sqrt() / scale;
    (residual.is_finite() && residual <= tol, residual)
}

fn measure_samples<F>(
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
    mut body: F,
) -> Vec<u64>
where
    F: FnMut() -> Duration,
{
    if prime_ms > 0 {
        let prime_deadline = Instant::now() + Duration::from_millis(prime_ms);
        while Instant::now() < prime_deadline {
            let _ = black_box(body());
        }
    }

    let min_window = Duration::from_millis(min_sample_ms);
    let cap = max_samples.max(min_samples).max(1);
    let mut samples = Vec::with_capacity(min_samples.max(16));
    let mut acc = Duration::ZERO;
    while samples.len() < cap {
        let d = body();
        let ns = d.as_nanos().min(u64::MAX as u128).max(1) as u64;
        samples.push(ns);
        acc += d;
        if samples.len() >= min_samples && acc >= min_window {
            break;
        }
    }
    samples
}

struct RunOutcome {
    passed: bool,
    residual: f64,
    samples_ns: Vec<u64>,
    strides_json: String,
    row_stride: isize,
    col_stride: isize,
    layout_class: &'static str,
    ld: usize,
}

fn run_cell_candidate(
    cell: &CellSpec,
    cand: &CandSpec,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
    tol: f64,
) -> Result<RunOutcome, String> {
    match cell.primitive.as_str() {
        "gemm" => {
            let la = MatrixLayout::new(cell.m, cell.k, cell.order, cand.ld_pad);
            let lb = MatrixLayout::new(cell.k, cell.n, cell.order, cand.ld_pad);
            let lc = MatrixLayout::new(cell.m, cell.n, cell.order, cand.ld_pad);
            let a = fill_f64(la, 101);
            let b = fill_f64(lb, 103);
            let mut c = vec![0.0_f64; lc.len];
            {
                let a_ref = unsafe {
                    MatRef::from_raw_parts(a.as_ptr(), cell.m, cell.k, la.row_stride, la.col_stride)
                };
                let b_ref = unsafe {
                    MatRef::from_raw_parts(b.as_ptr(), cell.k, cell.n, lb.row_stride, lb.col_stride)
                };
                let c_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        c.as_mut_ptr(),
                        cell.m,
                        cell.n,
                        lc.row_stride,
                        lc.col_stride,
                    )
                };
                matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, Par::Seq);
            }
            let (passed, residual) = check_gemm_f64(
                cell.m, cell.n, cell.k, &a, la, &b, lb, &c, lc, false, false, tol,
            );
            let strides_json = format!(
                "{{\"a\":[{},{}],\"b\":[{},{}],\"c\":[{},{}]}}",
                la.row_stride,
                la.col_stride,
                lb.row_stride,
                lb.col_stride,
                lc.row_stride,
                lc.col_stride
            );
            let samples_ns = if passed {
                measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
                    zero_active(&mut c, lc);
                    let a_ref = unsafe {
                        MatRef::from_raw_parts(
                            a.as_ptr(),
                            cell.m,
                            cell.k,
                            la.row_stride,
                            la.col_stride,
                        )
                    };
                    let b_ref = unsafe {
                        MatRef::from_raw_parts(
                            b.as_ptr(),
                            cell.k,
                            cell.n,
                            lb.row_stride,
                            lb.col_stride,
                        )
                    };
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
                    matmul(c_mut, Accum::Replace, a_ref, b_ref, 1.0_f64, Par::Seq);
                    let d = t0.elapsed();
                    black_box(c[0]);
                    d
                })
            } else {
                Vec::new()
            };
            Ok(RunOutcome {
                passed,
                residual,
                samples_ns,
                strides_json,
                row_stride: lc.row_stride,
                col_stride: lc.col_stride,
                layout_class: classify_layout(cell.order, cand.ld_pad, lc.ld),
                ld: lc.ld,
            })
        }
        "trsm" | "trsm_unit_lower" => {
            let unit_diag = cell.primitive == "trsm_unit_lower";
            let ll = MatrixLayout::new(cell.m, cell.m, cell.order, cand.ld_pad);
            let lx = MatrixLayout::new(cell.m, cell.n, cell.order, cand.ld_pad);
            let l = build_lower_tri_f64(ll, unit_diag, 107);
            let b_orig = fill_f64(lx, 109);
            let mut x = b_orig.clone();
            {
                let l_ref = unsafe {
                    MatRef::from_raw_parts(l.as_ptr(), cell.m, cell.m, ll.row_stride, ll.col_stride)
                };
                let x_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        x.as_mut_ptr(),
                        cell.m,
                        cell.n,
                        lx.row_stride,
                        lx.col_stride,
                    )
                };
                if unit_diag {
                    solve_unit_lower_triangular_in_place(l_ref, x_mut, Par::Seq);
                } else {
                    solve_lower_triangular_in_place(l_ref, x_mut, Par::Seq);
                }
            }
            let (passed, residual) =
                check_trsm_f64(cell.m, cell.n, &l, ll, &x, &b_orig, lx, unit_diag, tol);
            let strides_json = format!(
                "{{\"l\":[{},{}],\"c\":[{},{}]}}",
                ll.row_stride, ll.col_stride, lx.row_stride, lx.col_stride
            );
            let samples_ns = if passed {
                measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
                    copy_active(&b_orig, &mut x, lx);
                    let l_ref = unsafe {
                        MatRef::from_raw_parts(
                            l.as_ptr(),
                            cell.m,
                            cell.m,
                            ll.row_stride,
                            ll.col_stride,
                        )
                    };
                    let x_mut = unsafe {
                        MatMut::from_raw_parts_mut(
                            x.as_mut_ptr(),
                            cell.m,
                            cell.n,
                            lx.row_stride,
                            lx.col_stride,
                        )
                    };
                    let t0 = Instant::now();
                    if unit_diag {
                        solve_unit_lower_triangular_in_place(l_ref, x_mut, Par::Seq);
                    } else {
                        solve_lower_triangular_in_place(l_ref, x_mut, Par::Seq);
                    }
                    let d = t0.elapsed();
                    black_box(x[0]);
                    d
                })
            } else {
                Vec::new()
            };
            Ok(RunOutcome {
                passed,
                residual,
                samples_ns,
                strides_json,
                row_stride: lx.row_stride,
                col_stride: lx.col_stride,
                layout_class: classify_layout(cell.order, cand.ld_pad, lx.ld),
                ld: lx.ld,
            })
        }
        "gemmt" => {
            if cell.m != cell.n {
                return Err(format!(
                    "gemmt requires square destination m == n, got {}x{}",
                    cell.m, cell.n
                ));
            }
            let la = MatrixLayout::new(cell.m, cell.k, cell.order, cand.ld_pad);
            let lb = MatrixLayout::new(cell.k, cell.n, cell.order, cand.ld_pad);
            let lc = MatrixLayout::new(cell.m, cell.n, cell.order, cand.ld_pad);
            let a = fill_f64(la, 113);
            let b = fill_f64(lb, 127);
            let mut c = vec![0.0_f64; lc.len];
            {
                let a_ref = unsafe {
                    MatRef::from_raw_parts(a.as_ptr(), cell.m, cell.k, la.row_stride, la.col_stride)
                };
                let b_ref = unsafe {
                    MatRef::from_raw_parts(b.as_ptr(), cell.k, cell.n, lb.row_stride, lb.col_stride)
                };
                let c_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        c.as_mut_ptr(),
                        cell.m,
                        cell.n,
                        lc.row_stride,
                        lc.col_stride,
                    )
                };
                tri_matmul(
                    c_mut,
                    BlockStructure::TriangularLower,
                    Accum::Replace,
                    a_ref,
                    BlockStructure::Rectangular,
                    b_ref,
                    BlockStructure::Rectangular,
                    1.0_f64,
                    Par::Seq,
                );
            }
            let (passed, residual) = check_gemm_f64(
                cell.m, cell.n, cell.k, &a, la, &b, lb, &c, lc, true, false, tol,
            );
            let strides_json = format!(
                "{{\"a\":[{},{}],\"b\":[{},{}],\"c\":[{},{}]}}",
                la.row_stride,
                la.col_stride,
                lb.row_stride,
                lb.col_stride,
                lc.row_stride,
                lc.col_stride
            );
            let samples_ns = if passed {
                measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
                    zero_active(&mut c, lc);
                    let a_ref = unsafe {
                        MatRef::from_raw_parts(
                            a.as_ptr(),
                            cell.m,
                            cell.k,
                            la.row_stride,
                            la.col_stride,
                        )
                    };
                    let b_ref = unsafe {
                        MatRef::from_raw_parts(
                            b.as_ptr(),
                            cell.k,
                            cell.n,
                            lb.row_stride,
                            lb.col_stride,
                        )
                    };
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
                    tri_matmul(
                        c_mut,
                        BlockStructure::TriangularLower,
                        Accum::Replace,
                        a_ref,
                        BlockStructure::Rectangular,
                        b_ref,
                        BlockStructure::Rectangular,
                        1.0_f64,
                        Par::Seq,
                    );
                    let d = t0.elapsed();
                    black_box(c[0]);
                    d
                })
            } else {
                Vec::new()
            };
            Ok(RunOutcome {
                passed,
                residual,
                samples_ns,
                strides_json,
                row_stride: lc.row_stride,
                col_stride: lc.col_stride,
                layout_class: classify_layout(cell.order, cand.ld_pad, lc.ld),
                ld: lc.ld,
            })
        }
        "syrk" => {
            if cell.m != cell.n {
                return Err(format!(
                    "syrk requires square destination m == n, got {}x{}",
                    cell.m, cell.n
                ));
            }
            let la = MatrixLayout::new(cell.m, cell.k, cell.order, cand.ld_pad);
            let lc = MatrixLayout::new(cell.m, cell.n, cell.order, cand.ld_pad);
            let a = fill_f64(la, 131);
            let mut c = vec![0.0_f64; lc.len];
            {
                let a_ref = unsafe {
                    MatRef::from_raw_parts(a.as_ptr(), cell.m, cell.k, la.row_stride, la.col_stride)
                };
                let c_mut = unsafe {
                    MatMut::from_raw_parts_mut(
                        c.as_mut_ptr(),
                        cell.m,
                        cell.n,
                        lc.row_stride,
                        lc.col_stride,
                    )
                };
                tri_matmul(
                    c_mut,
                    BlockStructure::TriangularLower,
                    Accum::Replace,
                    a_ref,
                    BlockStructure::Rectangular,
                    a_ref.transpose(),
                    BlockStructure::Rectangular,
                    1.0_f64,
                    Par::Seq,
                );
            }
            let (passed, residual) = check_gemm_f64(
                cell.m, cell.n, cell.k, &a, la, &a, la, &c, lc, true, true, tol,
            );
            let strides_json = format!(
                "{{\"a\":[{},{}],\"c\":[{},{}]}}",
                la.row_stride, la.col_stride, lc.row_stride, lc.col_stride
            );
            let samples_ns = if passed {
                measure_samples(prime_ms, min_samples, min_sample_ms, max_samples, || {
                    zero_active(&mut c, lc);
                    let a_ref = unsafe {
                        MatRef::from_raw_parts(
                            a.as_ptr(),
                            cell.m,
                            cell.k,
                            la.row_stride,
                            la.col_stride,
                        )
                    };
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
                    tri_matmul(
                        c_mut,
                        BlockStructure::TriangularLower,
                        Accum::Replace,
                        a_ref,
                        BlockStructure::Rectangular,
                        a_ref.transpose(),
                        BlockStructure::Rectangular,
                        1.0_f64,
                        Par::Seq,
                    );
                    let d = t0.elapsed();
                    black_box(c[0]);
                    d
                })
            } else {
                Vec::new()
            };
            Ok(RunOutcome {
                passed,
                residual,
                samples_ns,
                strides_json,
                row_stride: lc.row_stride,
                col_stride: lc.col_stride,
                layout_class: classify_layout(cell.order, cand.ld_pad, lc.ld),
                ld: lc.ld,
            })
        }
        other => Err(format!(
            "unsupported primitive {other:?}; expected gemm, trsm, trsm_unit_lower, gemmt, or syrk"
        )),
    }
}

fn parse_cells_file(path: &Path) -> Result<Vec<CellSpec>, String> {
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
            primitive: cols[0].trim().to_owned(),
            m: cols[1].parse().map_err(|e| format!("bad m: {e}"))?,
            n: cols[2].parse().map_err(|e| format!("bad n: {e}"))?,
            k: cols[3].parse().map_err(|e| format!("bad k: {e}"))?,
            order: Order::parse(cols[4])?,
            group: cols[5].trim().to_owned(),
        });
    }
    Ok(out)
}

fn parse_candidates(spec: &str) -> Result<Vec<CandSpec>, String> {
    let mut out = Vec::new();
    for part in spec.split(',').filter(|p| !p.trim().is_empty()) {
        let items: Vec<&str> = part.split(':').collect();
        if items.len() != 2 {
            return Err(format!("invalid candidate {part:?}; expected name:ld_pad"));
        }
        out.push(CandSpec {
            name: items[0].trim().to_owned(),
            ld_pad: items[1]
                .trim()
                .parse()
                .map_err(|e| format!("bad ld_pad: {e}"))?,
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
                min_sample_ms = args.next().and_then(|s| s.parse().ok()).unwrap_or(50);
            }
            "--max-samples" => {
                max_samples = args.next().and_then(|s| s.parse().ok()).unwrap_or(201);
            }
            "--tol" => tol = args.next().and_then(|s| s.parse().ok()).unwrap_or(1.0e-10),
            "--out" => out_path = args.next().map(PathBuf::from),
            "--affinity-out" => affinity_out = args.next().map(PathBuf::from),
            other => {
                eprintln!("probe_b2_stride: unknown argument {other:?}");
                return ExitCode::from(2);
            }
        }
    }

    let Some(cells_path) = cells_file else {
        eprintln!("probe_b2_stride: --cells-file is required");
        return ExitCode::from(2);
    };
    let Some(cands_raw) = candidates_arg else {
        eprintln!("probe_b2_stride: --candidates is required");
        return ExitCode::from(2);
    };
    let Some(out_file) = out_path else {
        eprintln!("probe_b2_stride: --out is required");
        return ExitCode::from(2);
    };

    if let Some(aff) = affinity_out.as_deref() {
        if let Err(e) = write_affinity_file(aff) {
            eprintln!("probe_b2_stride: failed to write {}: {e}", aff.display());
            return ExitCode::from(2);
        }
    }

    let cells = match parse_cells_file(&cells_path) {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_b2_stride: {e}");
            return ExitCode::from(2);
        }
    };
    let candidates = match parse_candidates(&cands_raw) {
        Ok(c) => c,
        Err(e) => {
            eprintln!("probe_b2_stride: {e}");
            return ExitCode::from(2);
        }
    };

    let mut fh = match OpenOptions::new()
        .create(true)
        .write(true)
        .truncate(true)
        .open(&out_file)
    {
        Ok(f) => f,
        Err(e) => {
            eprintln!("probe_b2_stride: open {}: {e}", out_file.display());
            return ExitCode::from(2);
        }
    };

    let isa = detect_isa();
    for cell in &cells {
        for cand in &candidates {
            let outcome = match run_cell_candidate(
                cell,
                cand,
                prime_ms,
                min_samples,
                min_sample_ms,
                max_samples,
                tol,
            ) {
                Ok(o) => o,
                Err(e) => {
                    eprintln!("probe_b2_stride: {e}");
                    return ExitCode::from(2);
                }
            };
            let samples_str = outcome
                .samples_ns
                .iter()
                .map(|v| v.to_string())
                .collect::<Vec<_>>()
                .join(",");
            let res_str = if outcome.residual.is_finite() {
                format!("{:.6e}", outcome.residual)
            } else {
                "null".to_owned()
            };
            if let Err(e) = writeln!(
                fh,
                "{{\"primitive\":{},\"dtype\":\"f64\",\"m\":{},\"n\":{},\"k\":{},\"order\":{},\"shape_group\":{},\"width_requested\":1,\"width_effective\":1,\"candidate\":{},\"knob_value\":{},\"layout_class\":{},\"ld\":{},\"row_stride\":{},\"col_stride\":{},\"strides\":{},\"isa\":{},\"rep\":{},\"passed\":{},\"residual\":{},\"samples_ns\":[{}]}}",
                json_escape(&cell.primitive),
                cell.m,
                cell.n,
                cell.k,
                json_escape(cell.order.as_str()),
                json_escape(&cell.group),
                json_escape(&cand.name),
                cand.ld_pad,
                json_escape(outcome.layout_class),
                outcome.ld,
                outcome.row_stride,
                outcome.col_stride,
                outcome.strides_json,
                json_escape(&isa),
                rep,
                outcome.passed,
                res_str,
                samples_str
            ) {
                eprintln!("probe_b2_stride: write error: {e}");
                return ExitCode::from(2);
            }
        }
    }
    ExitCode::SUCCESS
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn layout_classification_covers_f_and_c_orders() {
        assert_eq!(classify_layout(Order::F, 0, 512), "col-major-pow2");
        assert_eq!(classify_layout(Order::F, 8, 520), "col-major-padded");
        assert_eq!(classify_layout(Order::F, 0, 1023), "col-major");
        assert_eq!(classify_layout(Order::F, 0, 1024), "col-major-pow2");
        assert_eq!(classify_layout(Order::F, 0, 1025), "col-major");
        assert_eq!(classify_layout(Order::C, 0, 512), "row-major-pow2");
        assert_eq!(classify_layout(Order::C, 8, 520), "row-major-padded");
        assert_eq!(classify_layout(Order::C, 0, 1023), "row-major");
        assert_eq!(classify_layout(Order::C, 0, 1024), "row-major-pow2");
    }

    #[test]
    fn all_primitives_pass_correctness_f_and_c_padded_and_unpadded() {
        for &order in &[Order::F, Order::C] {
            for &prim in &["gemm", "trsm", "trsm_unit_lower", "gemmt", "syrk"] {
                let cell = CellSpec {
                    primitive: prim.to_owned(),
                    m: 16,
                    n: 16,
                    k: 16,
                    order,
                    group: "unit".to_owned(),
                };
                for &pad in &[0usize, 8usize, 496usize] {
                    let cand = CandSpec {
                        name: format!("pad-{pad}"),
                        ld_pad: pad,
                    };
                    let out = run_cell_candidate(&cell, &cand, 0, 2, 0, 2, 1.0e-10)
                        .expect("primitive should run");
                    assert!(
                        out.passed,
                        "failed prim={prim} order={order:?} pad={pad} res={}",
                        out.residual
                    );
                    assert_eq!(out.samples_ns.len(), 2);
                    assert_eq!(out.ld, 16 + pad);
                }
            }
        }
    }
}
