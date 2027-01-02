// Shared benchmark harness for colmat-rs#530 (tridiag_in_place, eigh_vals, eigh_full)
// Included by harness/before/src/main.rs and harness/after/src/main.rs.

use colmat::diag::Diag;
use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::evd::{self, ComputeEigenvectors, tridiag};
use colmat::linalg::householder;
use colmat::linalg::matmul::matmul;
use colmat::linalg::qr::no_pivoting::factor::recommended_block_size;
use colmat::{Accum, Conj, Mat, Par, c64};
use std::time::{Duration, Instant};

const RESIDUAL_LIMIT: f64 = 100.0;
const PROBE_COLS: usize = 4;

fn hash_unit(i: usize, j: usize, salt: u64) -> f64 {
	let mut x = (i as u64).wrapping_mul(0x9e37_79b9_7f4a_7c15)
		^ (j as u64).wrapping_mul(0xc2b2_ae3d_27d4_eb4f)
		^ salt.wrapping_mul(0x1656_67b1_9e37_79f9);
	x ^= x >> 29;
	x = x.wrapping_mul(0xbf58_476d_1ce4_e5b9);
	x ^= x >> 32;
	((x % 2001) as f64 - 1000.0) / 1000.0
}

fn read_cpus_allowed() -> String {
	if let Ok(text) = std::fs::read_to_string("/proc/self/status") {
		for line in text.lines() {
			if let Some(rest) = line.strip_prefix("Cpus_allowed_list:") {
				return rest.trim().to_string();
			}
		}
	}
	"unknown".to_string()
}

trait ScalarBench: colmat::traits::ComplexField<Real = f64> + Copy {
	const DTYPE: &'static str;
	fn zero_val() -> Self;
	fn one_val() -> Self;
	fn from_re_im(re: f64, im: f64) -> Self;
	fn re_part(self) -> f64;
	fn im_part(self) -> f64;
	fn conj_val(self) -> Self;
	fn abs_val(self) -> f64;
	fn sub_val(self, rhs: Self) -> Self;
	fn add_val(self, rhs: Self) -> Self;
	fn mul_val(self, rhs: Self) -> Self;
}

impl ScalarBench for f64 {
	const DTYPE: &'static str = "f64";
	fn zero_val() -> Self {
		0.0
	}
	fn one_val() -> Self {
		1.0
	}
	fn from_re_im(re: f64, _im: f64) -> Self {
		re
	}
	fn re_part(self) -> f64 {
		self
	}
	fn im_part(self) -> f64 {
		0.0
	}
	fn conj_val(self) -> Self {
		self
	}
	fn abs_val(self) -> f64 {
		self.abs()
	}
	fn sub_val(self, rhs: Self) -> Self {
		self - rhs
	}
	fn add_val(self, rhs: Self) -> Self {
		self + rhs
	}
	fn mul_val(self, rhs: Self) -> Self {
		self * rhs
	}
}

impl ScalarBench for c64 {
	const DTYPE: &'static str = "c64";
	fn zero_val() -> Self {
		c64::new(0.0, 0.0)
	}
	fn one_val() -> Self {
		c64::new(1.0, 0.0)
	}
	fn from_re_im(re: f64, im: f64) -> Self {
		c64::new(re, im)
	}
	fn re_part(self) -> f64 {
		self.re
	}
	fn im_part(self) -> f64 {
		self.im
	}
	fn conj_val(self) -> Self {
		c64::new(self.re, -self.im)
	}
	fn abs_val(self) -> f64 {
		self.re.hypot(self.im)
	}
	fn sub_val(self, rhs: Self) -> Self {
		self - rhs
	}
	fn add_val(self, rhs: Self) -> Self {
		self + rhs
	}
	fn mul_val(self, rhs: Self) -> Self {
		self * rhs
	}
}

fn build_hermitian<T: ScalarBench>(n: usize) -> Mat<T> {
	Mat::from_fn(n, n, |i, j| {
		if i == j {
			T::from_re_im(2.0 * hash_unit(i, i, 11), 0.0)
		} else if i > j {
			let re = hash_unit(i, j, 11) + hash_unit(j, i, 11);
			let im = hash_unit(i, j, 12) - hash_unit(j, i, 12);
			T::from_re_im(re, im)
		} else {
			let re = hash_unit(j, i, 11) + hash_unit(i, j, 11);
			let im = -(hash_unit(j, i, 12) - hash_unit(i, j, 12));
			T::from_re_im(re, im)
		}
	})
}

fn build_probe_x<T: ScalarBench>(n: usize) -> Mat<T> {
	Mat::from_fn(n, PROBE_COLS, |i, j| {
		T::from_re_im(hash_unit(i, j, 31), hash_unit(i, j, 37))
	})
}

fn mat_inf_norm<T: ScalarBench>(m: &Mat<T>) -> f64 {
	let mut best = 0.0f64;
	for i in 0..m.nrows() {
		let mut row_sum = 0.0f64;
		for j in 0..m.ncols() {
			row_sum += m[(i, j)].abs_val();
		}
		if row_sum > best {
			best = row_sum;
		}
	}
	best
}

fn mat_max_diff_inf<T: ScalarBench>(a: &Mat<T>, b: &Mat<T>) -> f64 {
	let mut best = 0.0f64;
	for i in 0..a.nrows() {
		let mut row_sum = 0.0f64;
		for j in 0..a.ncols() {
			row_sum += a[(i, j)].sub_val(b[(i, j)]).abs_val();
		}
		if row_sum > best {
			best = row_sum;
		}
	}
	best
}

fn mat_trace_real<T: ScalarBench>(a: &Mat<T>) -> f64 {
	let mut tr = 0.0f64;
	for i in 0..a.nrows() {
		tr += a[(i, i)].re_part();
	}
	tr
}

struct Config {
	n: usize,
	dtype: String,
	threads: usize,
	min_prime_ms: u64,
	min_warmup: usize,
	min_measure_ms: u64,
	min_reps: usize,
	max_reps: usize,
	round: usize,
	slot: String,
}

fn parse_args() -> Config {
	let args: Vec<String> = std::env::args().collect();
	let mut cfg = Config {
		n: 256,
		dtype: "c64".to_string(),
		threads: 8,
		min_prime_ms: 150,
		min_warmup: 1,
		min_measure_ms: 250,
		min_reps: 3,
		max_reps: 25,
		round: 1,
		slot: "A1".to_string(),
	};
	let mut i = 1;
	while i < args.len() {
		match args[i].as_str() {
			"--n" => {
				i += 1;
				cfg.n = args[i].parse().expect("bad --n");
			},
			"--dtype" => {
				i += 1;
				cfg.dtype = args[i].clone();
			},
			"--threads" => {
				i += 1;
				cfg.threads = args[i].parse().expect("bad --threads");
			},
			"--min-prime-ms" => {
				i += 1;
				cfg.min_prime_ms = args[i].parse().expect("bad --min-prime-ms");
			},
			"--min-warmup" => {
				i += 1;
				cfg.min_warmup = args[i].parse().expect("bad --min-warmup");
			},
			"--min-measure-ms" => {
				i += 1;
				cfg.min_measure_ms = args[i].parse().expect("bad --min-measure-ms");
			},
			"--min-reps" => {
				i += 1;
				cfg.min_reps = args[i].parse().expect("bad --min-reps");
			},
			"--max-reps" => {
				i += 1;
				cfg.max_reps = args[i].parse().expect("bad --max-reps");
			},
			"--round" => {
				i += 1;
				cfg.round = args[i].parse().expect("bad --round");
			},
			"--slot" => {
				i += 1;
				cfg.slot = args[i].clone();
			},
			other => panic!("unknown arg: {other}"),
		}
		i += 1;
	}
	cfg
}

fn summarize(samples: &[f64]) -> (f64, f64, f64) {
	let mut sorted = samples.to_vec();
	sorted.sort_by(|a, b| a.total_cmp(b));
	let mid = sorted.len() / 2;
	let median = if sorted.len() % 2 == 1 {
		sorted[mid]
	} else {
		0.5 * (sorted[mid - 1] + sorted[mid])
	};
	(median, sorted[0], sorted[sorted.len() - 1])
}

#[allow(clippy::too_many_arguments)]
fn emit_record(
	cfg: &Config,
	op: &str,
	cpus_allowed: &str,
	scratch_bytes: usize,
	block_size: usize,
	warmup_count: usize,
	samples_us: &[f64],
	residual: f64,
	residual_kind: &str,
	residual_aux: f64,
	residual_aux_kind: &str,
) {
	let (median_us, min_us, max_us) = summarize(samples_us);
	let samples_str: Vec<String> = samples_us.iter().map(|v| format!("{v:.3}")).collect();
	println!(
		"{{\"rev\":\"{}\",\"sha\":\"{}\",\"op\":\"{}\",\"dtype\":\"{}\",\"n\":{},\"threads\":{},\"round\":{},\"slot\":\"{}\",\"cpus_allowed\":\"{}\",\"scratch_bytes\":{},\"block_size\":{},\"warmup_count\":{},\"rep_count\":{},\"median_us\":{:.3},\"min_us\":{:.3},\"max_us\":{:.3},\"residual\":{:.6e},\"residual_kind\":\"{}\",\"residual_aux\":{:.6e},\"residual_aux_kind\":\"{}\",\"samples_us\":[{}]}}",
		REV_LABEL,
		REV_SHA,
		op,
		cfg.dtype,
		cfg.n,
		cfg.threads,
		cfg.round,
		cfg.slot,
		cpus_allowed,
		scratch_bytes,
		block_size,
		warmup_count,
		samples_us.len(),
		median_us,
		min_us,
		max_us,
		residual,
		residual_kind,
		residual_aux,
		residual_aux_kind,
		samples_str.join(","),
	);
}

fn measure_loop<F: FnMut() -> Duration>(cfg: &Config, mut step: F) -> (usize, Vec<f64>) {
	let prime_target = Duration::from_millis(cfg.min_prime_ms);
	let measure_target = Duration::from_millis(cfg.min_measure_ms);
	let mut warmups = 0usize;
	let prime_start = Instant::now();
	loop {
		let _ = step();
		warmups += 1;
		if warmups >= cfg.min_warmup && prime_start.elapsed() >= prime_target {
			break;
		}
	}
	let mut samples = Vec::with_capacity(cfg.max_reps);
	let measure_start = Instant::now();
	while samples.len() < cfg.max_reps {
		let d = step();
		samples.push(d.as_secs_f64() * 1e6);
		if samples.len() >= cfg.min_reps && measure_start.elapsed() >= measure_target {
			break;
		}
	}
	(warmups, samples)
}

fn run_typed<T: ScalarBench>(cfg: &Config, mut par: Par<'_>, cpus_allowed: &str) {
	let n = cfg.n;
	let eps = f64::EPSILON;
	let a0 = build_hermitian::<T>(n);
	let x = build_probe_x::<T>(n);
	let norm_a = mat_inf_norm(&a0).max(1e-30);
	let norm_x = mat_inf_norm(&x).max(1e-30);
	let trace_a = mat_trace_real(&a0);

	// Precompute A * X for residual checks.
	let mut ax = Mat::<T>::zeros(n, PROBE_COLS);
	matmul(
		ax.as_mut(),
		Accum::Replace,
		a0.as_ref(),
		x.as_ref(),
		T::one_val(),
		par.reborrow(),
	);

	// 1. tridiag_in_place
	{
		let b = recommended_block_size::<T>(n, n);
		let req = tridiag::tridiag_in_place_scratch::<T>(n, par.shape(), Default::default());
		let scratch_bytes = req.size_bytes();
		let mut mem = MemBuffer::new(req);
		let mut work = Mat::<T>::zeros(n, n);
		let mut h = Mat::<T>::zeros(b, n - 1);

		let (warmups, samples) = measure_loop(cfg, || {
			work.copy_from(&a0);
			let t0 = Instant::now();
			tridiag::tridiag_in_place(
				work.as_mut(),
				h.as_mut(),
				par.reborrow(),
				MemStack::new(&mut mem),
				Default::default(),
			);
			t0.elapsed()
		});

		// Residual check on the final (work, h): ||A X - Q T Q^H X||_inf / (n ||A||_inf ||X||_inf eps)
		// and orthogonality check: ||Q (Q^H X) - X||_inf / (n ||X||_inf eps)
		let apply_req = householder::apply_block_householder_sequence_transpose_on_the_left_in_place_scratch::<T>(
			n - 1,
			b,
			PROBE_COLS,
		)
		.or(householder::apply_block_householder_sequence_on_the_left_in_place_scratch::<T>(
			n - 1,
			b,
			PROBE_COLS,
		));
		let mut apply_mem = MemBuffer::new(apply_req);

		// y = Q^H X
		let mut y = x.clone();
		householder::apply_block_householder_sequence_transpose_on_the_left_in_place_with_conj(
			work.as_ref().submatrix(1, 0, n - 1, n - 1),
			h.as_ref(),
			Conj::Yes,
			y.as_mut().subrows_mut(1, n - 1),
			par.reborrow(),
			MemStack::new(&mut apply_mem),
		);

		// ortho = Q * y = Q Q^H X
		let mut qqh_x = y.clone();
		householder::apply_block_householder_sequence_on_the_left_in_place_with_conj(
			work.as_ref().submatrix(1, 0, n - 1, n - 1),
			h.as_ref(),
			Conj::No,
			qqh_x.as_mut().subrows_mut(1, n - 1),
			par.reborrow(),
			MemStack::new(&mut apply_mem),
		);
		let res_ortho = mat_max_diff_inf(&qqh_x, &x) / (n as f64 * norm_x * eps);

		// z = T * y
		let mut z = Mat::<T>::zeros(n, PROBE_COLS);
		for col in 0..PROBE_COLS {
			for i in 0..n {
				let d = T::from_re_im(work[(i, i)].re_part(), 0.0);
				let mut acc = d.mul_val(y[(i, col)]);
				if i > 0 {
					let sub = work[(i, i - 1)];
					acc = acc.add_val(sub.mul_val(y[(i - 1, col)]));
				}
				if i + 1 < n {
					let sup = work[(i + 1, i)].conj_val();
					acc = acc.add_val(sup.mul_val(y[(i + 1, col)]));
				}
				z[(i, col)] = acc;
			}
		}

		// z = Q * (T Q^H X)
		householder::apply_block_householder_sequence_on_the_left_in_place_with_conj(
			work.as_ref().submatrix(1, 0, n - 1, n - 1),
			h.as_ref(),
			Conj::No,
			z.as_mut().subrows_mut(1, n - 1),
			par.reborrow(),
			MemStack::new(&mut apply_mem),
		);
		let res_tridiag = mat_max_diff_inf(&ax, &z) / (n as f64 * norm_a * norm_x * eps);
		assert!(
			res_tridiag.is_finite() && res_tridiag < RESIDUAL_LIMIT,
			"tridiag residual failed: n={n} dtype={} T={} res={res_tridiag:e}",
			T::DTYPE,
			cfg.threads
		);
		assert!(
			res_ortho.is_finite() && res_ortho < RESIDUAL_LIMIT,
			"tridiag ortho residual failed: n={n} dtype={} T={} res={res_ortho:e}",
			T::DTYPE,
			cfg.threads
		);
		emit_record(
			cfg,
			"tridiag",
			cpus_allowed,
			scratch_bytes,
			b,
			warmups,
			&samples,
			res_tridiag,
			"ax_minus_qtqhx_inf",
			res_ortho,
			"qqhx_minus_x_inf",
		);
	}

	// 2. eigh_full (self_adjoint_evd with ComputeEigenvectors::Yes)
	let mut s_full = Diag::<T>::zeros(n);
	{
		let b = recommended_block_size::<T>(n, n);
		let req = evd::self_adjoint_evd_scratch::<T>(
			n,
			ComputeEigenvectors::Yes,
			par.shape(),
			Default::default(),
		);
		let scratch_bytes = req.size_bytes();
		let mut mem = MemBuffer::new(req);
		let mut u = Mat::<T>::zeros(n, n);

		let (warmups, samples) = measure_loop(cfg, || {
			let t0 = Instant::now();
			evd::self_adjoint_evd(
				a0.as_ref(),
				s_full.as_mut(),
				Some(u.as_mut()),
				par.reborrow(),
				MemStack::new(&mut mem),
				Default::default(),
			)
			.expect("self_adjoint_evd full failed");
			t0.elapsed()
		});

		// Residual: ||A (U X) - U (S X)||_inf / (n ||A||_inf ||X||_inf eps)
		// Ortho: ||U^H (U X) - X||_inf / (n ||X||_inf eps)
		let mut ux = Mat::<T>::zeros(n, PROBE_COLS);
		matmul(
			ux.as_mut(),
			Accum::Replace,
			u.as_ref(),
			x.as_ref(),
			T::one_val(),
			par.reborrow(),
		);
		let mut aux = Mat::<T>::zeros(n, PROBE_COLS);
		matmul(
			aux.as_mut(),
			Accum::Replace,
			a0.as_ref(),
			ux.as_ref(),
			T::one_val(),
			par.reborrow(),
		);
		let mut sx = Mat::<T>::zeros(n, PROBE_COLS);
		for j in 0..PROBE_COLS {
			for i in 0..n {
				sx[(i, j)] = s_full[i].mul_val(x[(i, j)]);
			}
		}
		let mut usx = Mat::<T>::zeros(n, PROBE_COLS);
		matmul(
			usx.as_mut(),
			Accum::Replace,
			u.as_ref(),
			sx.as_ref(),
			T::one_val(),
			par.reborrow(),
		);
		let res_eigh = mat_max_diff_inf(&aux, &usx) / (n as f64 * norm_a * norm_x * eps);

		let mut uhux = Mat::<T>::zeros(n, PROBE_COLS);
		matmul(
			uhux.as_mut(),
			Accum::Replace,
			u.as_ref().adjoint(),
			ux.as_ref(),
			T::one_val(),
			par.reborrow(),
		);
		let res_ortho = mat_max_diff_inf(&uhux, &x) / (n as f64 * norm_x * eps);

		assert!(
			res_eigh.is_finite() && res_eigh < RESIDUAL_LIMIT,
			"eigh_full residual failed: n={n} dtype={} T={} res={res_eigh:e}",
			T::DTYPE,
			cfg.threads
		);
		assert!(
			res_ortho.is_finite() && res_ortho < RESIDUAL_LIMIT,
			"eigh_full ortho residual failed: n={n} dtype={} T={} res={res_ortho:e}",
			T::DTYPE,
			cfg.threads
		);
		emit_record(
			cfg,
			"eigh_full",
			cpus_allowed,
			scratch_bytes,
			b,
			warmups,
			&samples,
			res_eigh,
			"aux_minus_usx_inf",
			res_ortho,
			"uhux_minus_x_inf",
		);
	}

	// 3. eigh_vals (self_adjoint_evd with ComputeEigenvectors::No)
	{
		let b = recommended_block_size::<T>(n, n);
		let req = evd::self_adjoint_evd_scratch::<T>(
			n,
			ComputeEigenvectors::No,
			par.shape(),
			Default::default(),
		);
		let scratch_bytes = req.size_bytes();
		let mut mem = MemBuffer::new(req);
		let mut s_vals = Diag::<T>::zeros(n);

		let (warmups, samples) = measure_loop(cfg, || {
			let t0 = Instant::now();
			evd::self_adjoint_evd(
				a0.as_ref(),
				s_vals.as_mut(),
				None,
				par.reborrow(),
				MemStack::new(&mut mem),
				Default::default(),
			)
			.expect("self_adjoint_evd vals failed");
			t0.elapsed()
		});

		let mut max_diff = 0.0f64;
		let mut sum_vals = 0.0f64;
		for i in 0..n {
			let diff = s_vals[i].sub_val(s_full[i]).abs_val();
			if diff > max_diff {
				max_diff = diff;
			}
			assert!(
				s_vals[i].im_part().abs() <= 1e-12 * norm_a,
				"eigh_vals non-real eigenvalue: {:?}",
				s_vals[i].im_part()
			);
			sum_vals += s_vals[i].re_part();
		}
		let res_vals_vs_full = max_diff / (n as f64 * norm_a * eps);
		let res_trace = (sum_vals - trace_a).abs() / (n as f64 * norm_a * eps);
		assert!(
			res_vals_vs_full.is_finite() && res_vals_vs_full < RESIDUAL_LIMIT,
			"eigh_vals vs full failed: n={n} dtype={} T={} res={res_vals_vs_full:e}",
			T::DTYPE,
			cfg.threads
		);
		assert!(
			res_trace.is_finite() && res_trace < RESIDUAL_LIMIT,
			"eigh_vals trace residual failed: n={n} dtype={} T={} res={res_trace:e}",
			T::DTYPE,
			cfg.threads
		);
		emit_record(
			cfg,
			"eigh_vals",
			cpus_allowed,
			scratch_bytes,
			b,
			warmups,
			&samples,
			res_vals_vs_full,
			"vals_vs_full_max",
			res_trace,
			"trace_residual",
		);
	}
}

fn main() {
	let cfg = parse_args();
	let cpus_allowed = read_cpus_allowed();
	if cfg.threads == 1 {
		match cfg.dtype.as_str() {
			"f64" => run_typed::<f64>(&cfg, Par::Seq, &cpus_allowed),
			"c64" => run_typed::<c64>(&cfg, Par::Seq, &cpus_allowed),
			other => panic!("unsupported dtype {other}"),
		}
	} else {
		colmat::team::with_team(cfg.threads, |par| match cfg.dtype.as_str() {
			"f64" => run_typed::<f64>(&cfg, par, &cpus_allowed),
			"c64" => run_typed::<c64>(&cfg, par, &cpus_allowed),
			other => panic!("unsupported dtype {other}"),
		});
	}
}
