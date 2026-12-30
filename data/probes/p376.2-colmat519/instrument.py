#!/usr/bin/env python3
"""Add merge-loop stage timers to a scratch colmat-rs checkout for p376.2.

Usage: instrument.py <colmat-checkout-dir>

Adds `linalg::svd::__stage_timing` (three atomic nanosecond counters) and
wraps the three merge-loop calls in `compute_svd_of_m` (roots, weights,
vectors).  The counters are read/reset by probe/main.rs.
"""
import pathlib
import sys

TIMING_MODULE = '''
/// p376.2 scratch instrumentation: accumulated wall time of the three merge loops.
pub mod __stage_timing {
\tuse core::sync::atomic::{AtomicU64, Ordering};
\tpub static ROOTS_NS: AtomicU64 = AtomicU64::new(0);
\tpub static WEIGHTS_NS: AtomicU64 = AtomicU64::new(0);
\tpub static VECTORS_NS: AtomicU64 = AtomicU64::new(0);
\tpub fn reset() {
\t\tROOTS_NS.store(0, Ordering::Relaxed);
\t\tWEIGHTS_NS.store(0, Ordering::Relaxed);
\t\tVECTORS_NS.store(0, Ordering::Relaxed);
\t}
\tpub fn read() -> (u64, u64, u64) {
\t\t(
\t\t\tROOTS_NS.load(Ordering::Relaxed),
\t\t\tWEIGHTS_NS.load(Ordering::Relaxed),
\t\t\tVECTORS_NS.load(Ordering::Relaxed),
\t\t)
\t}
\tpub fn add_roots(ns: u64) {
\t\tROOTS_NS.fetch_add(ns, Ordering::Relaxed);
\t}
\tpub fn add_weights(ns: u64) {
\t\tWEIGHTS_NS.fetch_add(ns, Ordering::Relaxed);
\t}
\tpub fn add_vectors(ns: u64) {
\t\tVECTORS_NS.fetch_add(ns, Ordering::Relaxed);
\t}
}
'''

CALLS = {
    "before": [
        (
            """\tcompute_singular_values(
\t\tshifts.rb_mut().as_row_shape_mut(N),
\t\tmus.rb_mut().as_row_shape_mut(N),
\t\ts.rb_mut().as_row_shape_mut(N),
\t\tdiag.rb().as_row_shape(N),
\t\tdiag_perm.rb(),
\t\tcol0.as_row_shape(N),
\t\tcol0_perm.rb(),
\t);""",
            "roots",
        ),
        (
            """\tperturb_col0(
\t\tzhat.rb_mut().as_row_shape_mut(N),
\t\tcol0.as_row_shape(N),
\t\tdiag.rb().as_row_shape(N),
\t\tperm,
\t\ts.rb().as_row_shape(N),
\t\tshifts.rb().as_row_shape(N),
\t\tmus.rb().as_row_shape(N),
\t);""",
            "weights",
        ),
        (
            """\tcompute_singular_vectors(
\t\tum.rb_mut(),
\t\tvm.rb_mut().map(|v| v.as_shape_mut(N, N)),
\t\tzhat.rb().as_row_shape(N),
\t\tdiag.rb().as_row_shape(N),
\t\tperm,
\t\touter_perm,
\t\t&col_perm_inv,
\t\tactual_n,
\t\tshifts.rb().as_row_shape(N),
\t\tmus.rb().as_row_shape(N),
\t);""",
            "vectors",
        ),
    ],
    "after": [
        (
            """\tcompute_singular_values(
\t\tshifts.rb_mut().as_row_shape_mut(N),
\t\tmus.rb_mut().as_row_shape_mut(N),
\t\ts.rb_mut().as_row_shape_mut(N),
\t\tdiag.rb().as_row_shape(N),
\t\tdiag_perm.rb(),
\t\tcol0.as_row_shape(N),
\t\tcol0_perm.rb(),
\t\tpar.reborrow(),
\t);""",
            "roots",
        ),
        (
            """\tperturb_col0(
\t\tzhat.rb_mut().as_row_shape_mut(N),
\t\tcol0.as_row_shape(N),
\t\tdiag.rb().as_row_shape(N),
\t\tperm,
\t\ts.rb().as_row_shape(N),
\t\tshifts.rb().as_row_shape(N),
\t\tmus.rb().as_row_shape(N),
\t\tpar.reborrow(),
\t);""",
            "weights",
        ),
        (
            """\tcompute_singular_vectors(
\t\tum.rb_mut(),
\t\tvm.rb_mut().map(|v| v.as_shape_mut(N, N)),
\t\tzhat.rb().as_row_shape(N),
\t\tdiag.rb().as_row_shape(N),
\t\tperm,
\t\touter_perm,
\t\t&col_perm,
\t\tactual_n,
\t\tshifts.rb().as_row_shape(N),
\t\tmus.rb().as_row_shape(N),
\t\tpar,
\t);""",
            "vectors",
        ),
    ],
}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: instrument.py <colmat-checkout-dir>")
    root = pathlib.Path(sys.argv[1])
    mod = root / "faer/src/linalg/svd/mod.rs"
    bidiag = root / "faer/src/linalg/svd/bidiag_svd.rs"
    mod_text = mod.read_text()
    anchor = "use linalg::qr::no_pivoting::factor::QrParams;"
    if "__stage_timing" not in mod_text:
        if mod_text.count(anchor) != 1:
            raise SystemExit("mod.rs anchor not unique")
        mod_text = mod_text.replace(anchor, anchor + "\n" + TIMING_MODULE, 1)
        mod.write_text(mod_text)
    b_text = bidiag.read_text()
    if "__stage_timing" in b_text:
        raise SystemExit("bidiag_svd.rs already instrumented")
    variant = "after" if "\t\tpar.reborrow(),\n\t);\n\tlet perm = Idx::from_slice_ref_checked" in b_text else "before"
    for old, stage in CALLS[variant]:
        if b_text.count(old) != 1:
            raise SystemExit(f"call {stage} ({variant}) not unique: {b_text.count(old)}")
        new = (
            "\tlet __p376_t = std::time::Instant::now();\n"
            + old
            + f"\n\tcrate::linalg::svd::__stage_timing::add_{stage}(__p376_t.elapsed().as_nanos() as u64);"
        )
        b_text = b_text.replace(old, new, 1)
    bidiag.write_text(b_text)
    print(f"instrumented {root} variant={variant}")


if __name__ == "__main__":
    main()
