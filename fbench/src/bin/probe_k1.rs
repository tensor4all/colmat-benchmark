//! K1 register-tile microkernel probe (colmat-benchmark#268).
//!
//! Adapted from `faer/examples/gemm_microkernel.rs` in tensor4all/colmat-rs
//! (`a8d9f10b`, PR #278, MIT License):
//!
//! MIT License
//!
//! Copyright (c) 2026 sarah quiñones el kazdadi
//!
//! Permission is hereby granted, free of charge, to any person obtaining a copy
//! of this software and associated documentation files (the "Software"), to deal
//! in the Software without restriction, including without limitation the rights
//! to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
//! copies of the Software, and to permit persons to whom the Software is
//! furnished to do so, subject to the following conditions:
//!
//! The above copyright notice and this permission notice shall be included in all
//! copies or substantial portions of the Software.
//!
//! THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
//! IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
//! FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
//! AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
//! LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
//! OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
//! SOFTWARE.
//!
//! One timed call is a single microkernel invocation on pre-packed A and B:
//! `C[0..m, 0..n] += A[0..m, 0..kc] * B[0..kc, 0..n]`.
//! Kernels come from `t4a-private-gemm-x86`'s exported tables and are chosen
//! from the running CPU's feature bits (AVX-512F or AVX2+FMA), never from a
//! compile-time target-cpu.  The four cache residencies are the ones in
//! colmat-rs#278: `l1`, `l2`, `cstream` and `ccold`.
//!
//! This binary measures one case for one outer set and prints one JSON object
//! on stdout. `scripts/probe_k1.py` expands the declared grid, orders sets and
//! candidates, and turns these measurements into `colmat-probe/1` records.

#[cfg(all(target_arch = "x86_64", target_os = "linux"))]
mod imp {
    use private_gemm_x86::{
        call_microkernel, C64_SIMD512x4, C64_SIMD512x8, F32_SIMD512x4, F32_SIMD512x8,
        F64_SIMD512x4, F64_SIMD512x8, MicrokernelInfo, Position, C64_SIMD256, F32_SIMD256,
        F64_SIMD256,
    };
    use std::alloc::{alloc_zeroed, dealloc, Layout};
    use std::fs::File;
    use std::hint::black_box;
    use std::io::Read;
    use std::os::fd::FromRawFd;
    use std::ptr::null;
    use std::time::{Duration, Instant};

    const PAGE_STEP: usize = 4096;
    const FLAGS_ACCUM: usize = 1 << 0;
    const FLAGS_CPLX: usize = 1 << 62;
    const GEMM_KC: usize = 512;
    const PERF_ATTR_SIZE_VER7: usize = 128;

    type Kernel = unsafe extern "C" fn();

    #[derive(Copy, Clone, Debug, PartialEq, Eq)]
    enum Dtype {
        F64,
        F32,
        C64,
    }

    impl Dtype {
        fn parse(s: &str) -> Result<Self, String> {
            match s {
                "f64" => Ok(Dtype::F64),
                "f32" => Ok(Dtype::F32),
                "c64" => Ok(Dtype::C64),
                _ => Err(format!("unsupported dtype {s:?}; expected f64, f32 or c64")),
            }
        }

        fn name(self) -> &'static str {
            match self {
                Dtype::F64 => "f64",
                Dtype::F32 => "f32",
                Dtype::C64 => "c64",
            }
        }

        fn sizeof(self) -> usize {
            match self {
                Dtype::F64 => 8,
                Dtype::F32 => 4,
                Dtype::C64 => 16,
            }
        }

        fn flops_per_mac(self) -> f64 {
            match self {
                Dtype::C64 => 8.0,
                _ => 2.0,
            }
        }

        fn eps(self) -> f64 {
            match self {
                Dtype::F32 => f32::EPSILON as f64,
                _ => f64::EPSILON,
            }
        }
    }

    #[derive(Copy, Clone, Debug, PartialEq, Eq)]
    enum Isa {
        Avx512,
        Avx2,
    }

    impl Isa {
        fn name(self) -> &'static str {
            match self {
                Isa::Avx512 => "avx512",
                Isa::Avx2 => "avx2",
            }
        }

        fn available(self) -> bool {
            match self {
                Isa::Avx512 => is_x86_feature_detected!("avx512f"),
                Isa::Avx2 => is_x86_feature_detected!("avx2") && is_x86_feature_detected!("fma"),
            }
        }

        fn select(requested: Option<&str>) -> Result<Self, String> {
            match requested {
                Some("avx512") => Ok(Isa::Avx512),
                Some("avx2") => Ok(Isa::Avx2),
                Some("auto") | None => {
                    if Isa::Avx512.available() {
                        Ok(Isa::Avx512)
                    } else if Isa::Avx2.available() {
                        Ok(Isa::Avx2)
                    } else {
                        Err("this x86_64 CPU has neither AVX-512F nor AVX2+FMA".into())
                    }
                }
                Some(other) => Err(format!(
                    "unsupported isa {other:?}; expected auto, avx512 or avx2"
                )),
            }
        }
    }

    #[derive(Copy, Clone, Debug, PartialEq, Eq)]
    enum Residency {
        L1,
        L2,
        CStream,
        CCold,
    }

    impl Residency {
        fn parse(s: &str) -> Result<Self, String> {
            match s {
                "l1" => Ok(Residency::L1),
                "l2" => Ok(Residency::L2),
                "cstream" => Ok(Residency::CStream),
                "ccold" => Ok(Residency::CCold),
                _ => Err(format!(
                    "unsupported residency {s:?}; expected l1, l2, cstream or ccold"
                )),
            }
        }

        fn name(self) -> &'static str {
            match self {
                Residency::L1 => "l1",
                Residency::L2 => "l2",
                Residency::CStream => "cstream",
                Residency::CCold => "ccold",
            }
        }
    }

    #[derive(Copy, Clone)]
    struct Tile {
        isa: Isa,
        dtype: Dtype,
        table: &'static str,
        kernel: Kernel,
        mr: usize,
        n: usize,
    }

    impl Tile {
        fn label(&self) -> String {
            format!(
                "{}-{}-{}-{}x{}",
                self.isa.name(),
                self.dtype.name(),
                self.table,
                self.mr,
                self.n
            )
        }
    }

    fn lanes_per_row(isa: Isa, dtype: Dtype) -> usize {
        match (isa, dtype) {
            (Isa::Avx512, Dtype::F64) => 8,
            (Isa::Avx512, Dtype::F32) => 16,
            (Isa::Avx512, Dtype::C64) => 4,
            (Isa::Avx2, Dtype::F64) => 4,
            (Isa::Avx2, Dtype::F32) => 8,
            (Isa::Avx2, Dtype::C64) => 2,
        }
    }

    fn tables(dtype: Dtype) -> (&'static [Kernel], &'static [Kernel], &'static [Kernel]) {
        match dtype {
            Dtype::F64 => (&F64_SIMD512x4, &F64_SIMD512x8, &F64_SIMD256),
            Dtype::F32 => (&F32_SIMD512x4, &F32_SIMD512x8, &F32_SIMD256),
            Dtype::C64 => (&C64_SIMD512x4, &C64_SIMD512x8, &C64_SIMD256),
        }
    }

    /// Find the exported kernel whose register tile is exactly `mr x n`.
    /// The table generation order is the one in `t4a-private-gemm-x86/build.rs`.
    fn find_tile(isa: Isa, dtype: Dtype, mr: usize, n: usize) -> Result<Tile, String> {
        let (x4, x8, x256) = tables(dtype);
        let lanes = lanes_per_row(isa, dtype);

        let mut i = 0usize;
        for m in (1..=6usize).rev() {
            let last = if m == 1 { 8 } else { 4 };
            for col in 1..=last {
                if isa == Isa::Avx512 && lanes * m == mr && col == n {
                    return Ok(Tile {
                        isa,
                        dtype,
                        table: "512x4",
                        kernel: x4[i],
                        mr,
                        n,
                    });
                }
                i += 1;
            }
        }
        if isa == Isa::Avx512 {
            assert_eq!(i, x4.len(), "512x4 table length changed");
            let mut i = 0usize;
            for m in (1..=3usize).rev() {
                for col in 1..=8 {
                    if m > 1 && col > 4 && lanes * m == mr && col == n {
                        return Ok(Tile {
                            isa,
                            dtype,
                            table: "512x8",
                            kernel: x8[i],
                            mr,
                            n,
                        });
                    }
                    i += 1;
                }
            }
            assert_eq!(i, x8.len(), "512x8 table length changed");
        }

        let mut i = 0usize;
        for m in (1..=3usize).rev() {
            let last = if m == 1 { 8 } else { 4 };
            for col in 1..=last {
                if lanes * m == mr && col == n {
                    return Ok(Tile {
                        isa,
                        dtype,
                        table: "256",
                        kernel: x256[i],
                        mr,
                        n,
                    });
                }
                i += 1;
            }
        }
        assert_eq!(i, x256.len(), "256 table length changed");
        Err(format!(
            "no {} {} kernel with a {}x{} register tile",
            isa.name(),
            dtype.name(),
            mr,
            n
        ))
    }

    struct Buf {
        ptr: *mut u8,
        layout: Layout,
        elems: usize,
        elem_size: usize,
    }

    impl Buf {
        fn new(elems: usize, elem_size: usize) -> Result<Self, String> {
            let bytes = elems
                .checked_mul(elem_size)
                .and_then(|b| b.checked_add(PAGE_STEP))
                .ok_or_else(|| "buffer size overflow".to_string())?;
            let bytes = bytes.next_multiple_of(PAGE_STEP);
            let layout = Layout::from_size_align(bytes, PAGE_STEP)
                .map_err(|e| format!("invalid buffer layout: {e}"))?;
            let ptr = unsafe { alloc_zeroed(layout) };
            if ptr.is_null() {
                return Err(format!("allocation of {bytes} bytes failed"));
            }
            Ok(Buf {
                ptr,
                layout,
                elems,
                elem_size,
            })
        }

        fn prefault_zeroed(&mut self) {
            for offset in (0..self.elems * self.elem_size).step_by(PAGE_STEP) {
                // A store backs the page with writable memory; a read could use the shared zero page.
                unsafe { self.ptr.add(offset).write_volatile(0) };
            }
        }

        fn seed(&mut self, dtype: Dtype, offset: usize) {
            for i in 0..self.elems {
                let val = seed(offset + i);
                unsafe {
                    let p = self.ptr.add(i * self.elem_size);
                    match dtype {
                        Dtype::F64 => (p as *mut f64).write_unaligned(val),
                        Dtype::F32 => (p as *mut f32).write_unaligned(val as f32),
                        Dtype::C64 => {
                            let q = p as *mut f64;
                            q.write_unaligned(val);
                            q.add(1).write_unaligned(seed(offset + i + 1_000_003));
                        }
                    }
                }
            }
        }

        fn read(&self, dtype: Dtype, index: usize) -> [f64; 2] {
            unsafe {
                let p = self.ptr.add(index * self.elem_size);
                match dtype {
                    Dtype::F64 => [(p as *const f64).read_unaligned(), 0.0],
                    Dtype::F32 => [(p as *const f32).read_unaligned() as f64, 0.0],
                    Dtype::C64 => {
                        let q = p as *const f64;
                        [q.read_unaligned(), q.add(1).read_unaligned()]
                    }
                }
            }
        }
    }

    impl Drop for Buf {
        fn drop(&mut self) {
            unsafe { dealloc(self.ptr, self.layout) }
        }
    }

    fn seed(i: usize) -> f64 {
        let x = (i as u64).wrapping_mul(0x9E37_79B9_7F4A_7C15) >> 11;
        (x as f64) / ((1u64 << 53) as f64) * 2.0 - 1.0
    }

    struct Caches {
        l1d: usize,
        l2: usize,
        l3: usize,
    }

    fn sysfs(path: &str) -> Option<String> {
        std::fs::read_to_string(path)
            .ok()
            .map(|s| s.trim().to_string())
    }

    fn cache_bytes(cpu: usize, level: u32) -> Option<usize> {
        for index in 0..8 {
            let dir = format!("/sys/devices/system/cpu/cpu{cpu}/cache/index{index}");
            let Some(lv) = sysfs(&format!("{dir}/level")) else {
                break;
            };
            let ty = sysfs(&format!("{dir}/type")).unwrap_or_default();
            if lv == level.to_string() && ty != "Instruction" {
                let size = sysfs(&format!("{dir}/size"))?;
                let (num, mul) = match size.strip_suffix('K') {
                    Some(n) => (n, 1024),
                    None => match size.strip_suffix('M') {
                        Some(n) => (n, 1024 * 1024),
                        None => (size.as_str(), 1),
                    },
                };
                return num.parse::<usize>().ok().map(|n| n * mul);
            }
        }
        None
    }

    // --- cycle counters -----------------------------------------------------

    #[derive(Clone, Copy, Debug, PartialEq)]
    struct PerfSample {
        count: u64,
        enabled_ns: u64,
        running_ns: u64,
    }

    impl PerfSample {
        fn from_bytes(b: &[u8; 24]) -> Self {
            let w = |i: usize| u64::from_ne_bytes(b[8 * i..8 * i + 8].try_into().unwrap());
            PerfSample {
                count: w(0),
                enabled_ns: w(1),
                running_ns: w(2),
            }
        }
    }

    #[derive(Clone, Copy, Debug, PartialEq)]
    enum CounterReject {
        Multiplexed { multiplier: f64 },
        ZeroCount,
        NotMonotonic,
    }

    fn cycles_between(s0: PerfSample, s1: PerfSample) -> Result<u64, CounterReject> {
        let (Some(count), Some(enabled), Some(running)) = (
            s1.count.checked_sub(s0.count),
            s1.enabled_ns.checked_sub(s0.enabled_ns),
            s1.running_ns.checked_sub(s0.running_ns),
        ) else {
            return Err(CounterReject::NotMonotonic);
        };
        if running > enabled {
            return Err(CounterReject::NotMonotonic);
        }
        if enabled == 0 || running < enabled {
            let multiplier = if running == 0 {
                f64::INFINITY
            } else {
                enabled as f64 / running as f64
            };
            return Err(CounterReject::Multiplexed { multiplier });
        }
        if count == 0 {
            return Err(CounterReject::ZeroCount);
        }
        Ok(count)
    }

    fn perf_cycles_counter() -> Result<File, String> {
        let mut attr = [0u64; 16];
        attr[0] = (PERF_ATTR_SIZE_VER7 as u64) << 32;
        attr[1] = 0; // PERF_COUNT_HW_CPU_CYCLES
        attr[4] = 1 | 2; // TOTAL_TIME_ENABLED | TOTAL_TIME_RUNNING
        attr[5] = (1 << 5) | (1 << 6); // exclude_kernel | exclude_hv
        let fd = unsafe {
            libc::syscall(
                libc::SYS_perf_event_open,
                attr.as_ptr(),
                0 as libc::pid_t,
                -1 as libc::c_int,
                -1 as libc::c_int,
                0 as libc::c_ulong,
            )
        };
        if fd < 0 {
            return Err(std::io::Error::last_os_error().to_string());
        }
        Ok(unsafe { File::from_raw_fd(fd as i32) })
    }

    fn read_counter(f: &mut File) -> PerfSample {
        let mut b = [0u8; 24];
        f.read_exact(&mut b).expect("read perf counter");
        PerfSample::from_bytes(&b)
    }

    #[derive(Clone, Copy, Debug, PartialEq)]
    enum CycleRead {
        Counted(u64),
        Rejected(CounterReject),
        Unavailable,
    }

    trait Counter {
        fn name(&self) -> String;
        fn read(&mut self, run: &mut dyn FnMut()) -> (CycleRead, f64);
        fn ghz_before(&mut self) -> Option<f64> {
            None
        }
        fn ghz_after(&mut self) -> Option<f64> {
            None
        }
    }

    struct PerfCounter {
        file: File,
    }

    impl Counter for PerfCounter {
        fn name(&self) -> String {
            "perf:cpu-cycles(user)".into()
        }

        fn read(&mut self, run: &mut dyn FnMut()) -> (CycleRead, f64) {
            let s0 = read_counter(&mut self.file);
            let t = Instant::now();
            run();
            let ns = t.elapsed().as_nanos() as f64;
            let s1 = read_counter(&mut self.file);
            let cy = match cycles_between(s0, s1) {
                Ok(c) => CycleRead::Counted(c),
                Err(r) => CycleRead::Rejected(r),
            };
            (cy, ns)
        }
    }

    #[inline(never)]
    fn add_chain(iters: u64) -> u64 {
        let mut x: u64 = 1;
        let y: u64 = black_box(3);
        let mut n = iters;
        unsafe {
            core::arch::asm!(
                "2:",
                ".rept 64",
                "add {x}, {y}",
                ".endr",
                "dec {n}",
                "jnz 2b",
                x = inout(reg) x,
                y = in(reg) y,
                n = inout(reg) n,
                options(nomem, nostack),
            );
        }
        black_box(n);
        x
    }

    fn core_ghz() -> f64 {
        let iters = 150_000u64;
        add_chain(iters / 10);
        let t = Instant::now();
        black_box(add_chain(iters));
        let ns = t.elapsed().as_nanos() as f64;
        (iters * 64) as f64 / ns
    }

    struct CalibratedCounter;

    impl Counter for CalibratedCounter {
        fn name(&self) -> String {
            "wall*add-chain-clock".into()
        }

        fn read(&mut self, run: &mut dyn FnMut()) -> (CycleRead, f64) {
            let t = Instant::now();
            run();
            let ns = t.elapsed().as_nanos() as f64;
            (CycleRead::Unavailable, ns)
        }

        fn ghz_before(&mut self) -> Option<f64> {
            Some(core_ghz())
        }

        fn ghz_after(&mut self) -> Option<f64> {
            Some(core_ghz())
        }
    }

    // --- statistics ---------------------------------------------------------

    fn quartiles(xs: &[f64]) -> Option<(f64, f64, f64)> {
        if xs.is_empty() || xs.iter().any(|x| !x.is_finite()) {
            return None;
        }
        let mut v = xs.to_vec();
        v.sort_by(|a, b| a.partial_cmp(b).unwrap());
        let q = |p: f64| {
            let h = p * (v.len() - 1) as f64;
            let lo = h.floor() as usize;
            let hi = h.ceil() as usize;
            v[lo] + (h - lo as f64) * (v[hi] - v[lo])
        };
        Some((q(0.25), q(0.5), q(0.75)))
    }

    fn reject_summary(rejects: &[CounterReject], samples: usize) -> Option<String> {
        if rejects.is_empty() {
            return None;
        }
        let mut worst: Option<f64> = None;
        let (mut zero, mut nonmono) = (false, false);
        for r in rejects {
            match *r {
                CounterReject::Multiplexed { multiplier } => {
                    worst = Some(worst.map_or(multiplier, |w| w.max(multiplier)))
                }
                CounterReject::ZeroCount => zero = true,
                CounterReject::NotMonotonic => nonmono = true,
            }
        }
        let mut s = format!("perf_reject:{}/{samples}", rejects.len());
        if let Some(w) = worst {
            s += &format!(":x{w:.3}");
        }
        if zero {
            s += ":zero";
        }
        if nonmono {
            s += ":nonmonotonic";
        }
        Some(s)
    }

    fn calibration_unstable(pre: f64, post: f64) -> bool {
        !(pre.is_finite() && post.is_finite() && pre > 0.0 && post > 0.0)
            || (pre - post).abs() > 0.01 * pre.abs()
    }

    struct Measurement {
        reps: usize,
        ns_per_call: Vec<f64>,
        fpc_samples: Option<Vec<f64>>,
        perf_reject: Option<String>,
        ns_q: Option<(f64, f64, f64)>,
        fpc_q: Option<(f64, f64, f64)>,
        ghz_pre: Option<f64>,
        ghz_post: Option<f64>,
    }

    /// Measure with an already-calibrated batch size. Separated from the batch
    /// calibration so unit tests can drive it with a stub cycle counter.
    fn measure_with_counter(
        counter: &mut dyn Counter,
        flops_per_call: f64,
        reps: usize,
        samples: usize,
        prime_ms: u64,
        mut batch: impl FnMut(usize),
    ) -> Measurement {
        if prime_ms > 0 {
            let start = Instant::now();
            loop {
                batch(reps);
                if start.elapsed() >= Duration::from_millis(prime_ms) {
                    break;
                }
            }
        }
        if samples == 0 {
            panic!("samples must be > 0");
        }
        let ghz_pre = counter.ghz_before();
        let mut ns_total = Vec::with_capacity(samples);
        let mut cycle_outcomes = Vec::with_capacity(samples);
        for _ in 0..samples {
            let (cy, ns) = counter.read(&mut || batch(reps));
            cycle_outcomes.push(cy);
            ns_total.push(ns);
        }
        let ghz_post = counter.ghz_after();
        let rejects: Vec<CounterReject> = cycle_outcomes
            .iter()
            .filter_map(|c| match c {
                CycleRead::Rejected(r) => Some(*r),
                _ => None,
            })
            .collect();
        let mut perf_reject = reject_summary(&rejects, samples);
        let ns_per_call: Vec<f64> = ns_total.iter().map(|ns| ns / reps as f64).collect();
        let cal_ghz = match (ghz_pre, ghz_post) {
            (Some(a), Some(b)) => Some(0.5 * (a + b)),
            _ => None,
        };
        let cal_unstable =
            matches!((ghz_pre, ghz_post), (Some(a), Some(b)) if calibration_unstable(a, b));
        if cal_unstable {
            perf_reject = Some(match perf_reject {
                Some(r) => format!("{r}:clock_unstable"),
                None => "clock_unstable".into(),
            });
        }
        let fpc_samples = if perf_reject.is_some() {
            None
        } else {
            let mut vals = Vec::with_capacity(samples);
            let mut ok = true;
            for (cy, ns) in cycle_outcomes.iter().zip(&ns_total) {
                let cycles = match cy {
                    CycleRead::Counted(c) => *c as f64,
                    CycleRead::Unavailable => match cal_ghz {
                        Some(ghz) if ns.is_finite() && ns.is_finite() => ns * ghz,
                        _ => {
                            ok = false;
                            break;
                        }
                    },
                    CycleRead::Rejected(_) => unreachable!(),
                };
                if !(cycles.is_finite() && cycles > 0.0) {
                    ok = false;
                    break;
                }
                vals.push(flops_per_call * reps as f64 / cycles);
            }
            ok.then_some(vals)
        };
        let fpc_q = fpc_samples.as_deref().and_then(quartiles);
        Measurement {
            reps,
            ns_per_call,
            fpc_samples,
            perf_reject,
            ns_q: None,
            fpc_q,
            ghz_pre,
            ghz_post,
        }
    }

    /// Size the batch to about `sample_ms` before timing the samples.
    fn measure_case(
        counter: &mut dyn Counter,
        flops_per_call: f64,
        prime_ms: u64,
        sample_ms: u64,
        samples: usize,
        mut batch: impl FnMut(usize),
    ) -> Measurement {
        let mut reps = 1usize;
        loop {
            let t = Instant::now();
            batch(reps);
            let ms = t.elapsed().as_secs_f64() * 1e3;
            if ms >= sample_ms as f64 / 4.0 || reps >= 1 << 30 {
                reps = ((reps as f64) * sample_ms as f64 / ms.max(1e-3))
                    .ceil()
                    .max(1.0) as usize;
                break;
            }
            reps *= 4;
        }
        let mut m = measure_with_counter(counter, flops_per_call, reps, samples, prime_ms, batch);
        m.ns_q = quartiles(&m.ns_per_call);
        m
    }

    // --- preparation and one kernel call -----------------------------------

    struct Prepared {
        a: Buf,
        a_panels: usize,
        b: Buf,
        c: Buf,
        tiles: Vec<usize>,
        ldc: usize,
        kc: usize,
        panel: usize,
    }

    fn gcd(a: usize, b: usize) -> usize {
        if b == 0 {
            a
        } else {
            gcd(b, a % b)
        }
    }

    fn prepare(
        tile: &Tile,
        res: Residency,
        kc_override: Option<usize>,
        ldc_opt: usize,
        caches: &Caches,
    ) -> Result<Prepared, String> {
        let (mr, n) = (tile.mr, tile.n);
        let elem = tile.dtype.sizeof();
        let kc = kc_override.unwrap_or(match res {
            Residency::L1 => {
                (((caches.l1d / 2) / (mr + n).saturating_mul(elem).max(1)) / 4 * 4).max(4)
            }
            _ => GEMM_KC,
        });
        if kc == 0 {
            return Err("kc must be > 0".into());
        }
        let panel = mr
            .checked_mul(kc)
            .ok_or_else(|| "mr * kc overflow".to_string())?;
        let a_panels = match res {
            Residency::L1 => 1,
            _ => ((caches.l2 / 2) / panel.saturating_mul(elem).max(1)).max(2),
        };
        let a_elems = panel
            .checked_mul(a_panels)
            .ok_or_else(|| "A panel count overflow".to_string())?;
        let mut a = Buf::new(a_elems, elem)?;
        a.seed(tile.dtype, 0);
        let b_elems = kc
            .checked_mul(n)
            .ok_or_else(|| "B size overflow".to_string())?;
        let mut b = Buf::new(b_elems, elem)?;
        b.seed(tile.dtype, 1_000_003);

        let (c_elems, tiles, ldc) = match res {
            Residency::L1 | Residency::L2 => {
                let e = mr
                    .checked_mul(n)
                    .ok_or_else(|| "C tile overflow".to_string())?;
                (e, vec![0usize], mr)
            }
            Residency::CStream | Residency::CCold => {
                let ldc = ldc_opt.max(mr);
                let l3_bytes = caches.l3.max(1);
                let denom = ldc
                    .checked_mul(elem)
                    .ok_or_else(|| "ldc * sizeof overflow".to_string())?;
                let mut cols = (4 * l3_bytes).div_ceil(denom);
                cols = ((cols + n - 1) / n) * n;
                let per_col = ldc / mr;
                let blocks = cols / n;
                let count = per_col
                    .checked_mul(blocks)
                    .ok_or_else(|| "C tile count overflow".to_string())?;
                if count == 0 {
                    return Err("C stream has zero tiles".into());
                }
                let mut tiles = Vec::with_capacity(count);
                for cb in 0..blocks {
                    for r in 0..per_col {
                        tiles.push(r * mr + cb * n * ldc);
                    }
                }
                if res == Residency::CCold {
                    let mut s = ((count as f64) * 0.618) as usize | 1;
                    while gcd(s, count) != 1 {
                        s += 2;
                    }
                    let seq = tiles.clone();
                    for (j, t) in tiles.iter_mut().enumerate() {
                        *t = seq[(j * s) % count];
                    }
                }
                let c_elems = ldc
                    .checked_mul(cols)
                    .ok_or_else(|| "C size overflow".to_string())?;
                (c_elems, tiles, ldc)
            }
        };
        let mut c = Buf::new(c_elems, elem)?;
        c.prefault_zeroed();
        Ok(Prepared {
            a,
            a_panels,
            b,
            c,
            tiles,
            ldc,
            kc,
            panel,
        })
    }

    fn info(
        tile: &Tile,
        kc: usize,
        c_ptr: *mut u8,
        ldc: usize,
        alpha: *const (),
    ) -> MicrokernelInfo {
        let elem = tile.dtype.sizeof();
        let mut flags = FLAGS_ACCUM;
        if tile.dtype == Dtype::C64 {
            flags |= FLAGS_CPLX;
        }
        MicrokernelInfo {
            flags,
            depth: kc,
            lhs_rs: elem as isize,
            lhs_cs: (tile.mr * elem) as isize,
            rhs_rs: 0,
            rhs_cs: 0,
            alpha,
            ptr: c_ptr as *mut (),
            rs: elem as isize,
            cs: (ldc * elem) as isize,
            row_idx: null(),
            col_idx: null(),
            diag_ptr: null(),
            diag_stride: 0,
        }
    }

    #[inline(always)]
    unsafe fn call(tile: &Tile, a: *const u8, b: *const u8, info: &MicrokernelInfo) {
        let mut pos = Position { row: 0, col: 0 };
        unsafe {
            call_microkernel(
                tile.kernel,
                null(),
                a as *mut (),
                null(),
                b as *mut (),
                tile.mr,
                tile.n,
                info,
                &mut pos,
            );
        }
    }

    fn check_correctness(tile: &Tile, p: &Prepared) -> Result<(), String> {
        let (mr, n, kc) = (tile.mr, tile.n, p.kc);
        let elem = tile.dtype.sizeof();
        let c = Buf::new(mr * n, elem)?;
        let alpha_f64 = 1.0f64;
        let alpha_f32 = 1.0f32;
        let alpha_c64 = [1.0f64, 0.0f64];
        let alpha_ptr: *const () = match tile.dtype {
            Dtype::F64 => &alpha_f64 as *const f64 as *const (),
            Dtype::F32 => &alpha_f32 as *const f32 as *const (),
            Dtype::C64 => &alpha_c64 as *const [f64; 2] as *const (),
        };
        let inf = info(tile, kc, c.ptr, mr, alpha_ptr);
        unsafe { call(tile, p.a.ptr, p.b.ptr, &inf) };
        for j in 0..n {
            for i in 0..mr {
                let got = c.read(tile.dtype, i + j * mr);
                let mut want = [0.0f64; 2];
                let mut mag = 0.0f64;
                for k in 0..kc {
                    let av = p.a.read(tile.dtype, k * mr + i);
                    let bv = p.b.read(tile.dtype, k * n + j);
                    let (pr, pi) = match tile.dtype {
                        Dtype::C64 => {
                            (av[0] * bv[0] - av[1] * bv[1], av[0] * bv[1] + av[1] * bv[0])
                        }
                        _ => (av[0] * bv[0], 0.0),
                    };
                    want[0] += pr;
                    want[1] += pi;
                    mag += pr.abs() + pi.abs();
                }
                let tol = 8.0 * kc as f64 * tile.dtype.eps() * mag;
                let dr = (got[0] - want[0]).abs();
                let di = (got[1] - want[1]).abs();
                if dr > tol || di > tol || !dr.is_finite() || !di.is_finite() {
                    return Err(format!(
                        "correctness smoke failed at C[{i},{j}]: got {:?}, want {:?}, tol {tol:e}",
                        got, want
                    ));
                }
            }
        }
        Ok(())
    }

    // --- CLI ---------------------------------------------------------------

    struct Opts {
        dtype: Dtype,
        m: usize,
        n: usize,
        kc: Option<usize>,
        residency: Residency,
        cpu: Option<usize>,
        samples: usize,
        sample_ms: u64,
        prime_ms: u64,
        ldc: usize,
        isa: String,
    }

    const USAGE: &str = "usage: probe_k1 --dtype f64|f32|c64 --m M --n N \
        --residency l1|l2|cstream|ccold [--kc K] [--cpu N] [--samples S] \
        [--sample-ms MS] [--prime-ms MS] [--ldc LDC] [--isa auto|avx512|avx2]";

    fn parse_args(args: &[String]) -> Result<Opts, String> {
        let mut dtype = None;
        let mut m = None;
        let mut n = None;
        let mut kc = None;
        let mut residency = None;
        let mut cpu = None;
        let mut samples = 31usize;
        let mut sample_ms = 10u64;
        let mut prime_ms = 200u64;
        let mut ldc = 4000usize;
        let mut isa = "auto".to_string();
        let mut i = 0;
        while i < args.len() {
            let flag = args[i].as_str();
            let val = args.get(i + 1).ok_or_else(|| USAGE.to_string())?;
            let num = |v: &str| -> Result<usize, String> {
                v.parse().map_err(|_| format!("{flag}: not a number: {v}"))
            };
            match flag {
                "--dtype" => dtype = Some(Dtype::parse(val)?),
                "--m" => m = Some(num(val)?),
                "--n" => n = Some(num(val)?),
                "--kc" => kc = Some(num(val)?),
                "--residency" => residency = Some(Residency::parse(val)?),
                "--cpu" => cpu = Some(num(val)?),
                "--samples" => samples = num(val)?,
                "--sample-ms" => sample_ms = num(val)? as u64,
                "--prime-ms" => prime_ms = num(val)? as u64,
                "--ldc" => ldc = num(val)?,
                "--isa" => isa = val.clone(),
                _ => return Err(USAGE.to_string()),
            }
            i += 2;
        }
        if samples < 4 || sample_ms == 0 || kc == Some(0) {
            return Err("--samples must be >= 4, --sample-ms >= 1 and --kc >= 1".into());
        }
        let m = m.ok_or_else(|| USAGE.to_string())?;
        let n = n.ok_or_else(|| USAGE.to_string())?;
        if m == 0 || n == 0 {
            return Err("--m and --n must be positive".into());
        }
        Ok(Opts {
            dtype: dtype.ok_or_else(|| USAGE.to_string())?,
            m,
            n,
            kc,
            residency: residency.ok_or_else(|| USAGE.to_string())?,
            cpu,
            samples,
            sample_ms,
            prime_ms,
            ldc,
            isa,
        })
    }

    fn pin(cpu: usize) -> Result<(), String> {
        unsafe {
            let mut set: libc::cpu_set_t = std::mem::zeroed();
            libc::CPU_SET(cpu, &mut set);
            if libc::sched_setaffinity(0, size_of::<libc::cpu_set_t>(), &set) != 0 {
                return Err(format!(
                    "sched_setaffinity({cpu}): {}",
                    std::io::Error::last_os_error()
                ));
            }
            let now = libc::sched_getcpu();
            if now != cpu as i32 {
                return Err(format!("pinned to {cpu} but running on {now}"));
            }
        }
        Ok(())
    }

    fn current_cpu() -> usize {
        let c = unsafe { libc::sched_getcpu() };
        if c < 0 {
            0
        } else {
            c as usize
        }
    }

    fn json_str(s: &str) -> String {
        let mut out = String::from("\"");
        for ch in s.chars() {
            match ch {
                '"' => out.push_str("\\\""),
                '\\' => out.push_str("\\\\"),
                '\n' => out.push_str("\\n"),
                _ => out.push(ch),
            }
        }
        out.push('"');
        out
    }

    fn jnum(x: Option<f64>, digits: usize) -> String {
        match x {
            Some(v) if v.is_finite() => format!("{v:.digits$}"),
            _ => "null".into(),
        }
    }

    fn print_result(opts: &Opts, tile: &Tile, p: &Prepared, m: &Measurement, counter_name: &str) {
        let trial = m.ns_q.unwrap_or((f64::NAN, f64::NAN, f64::NAN));
        let fq = m.fpc_q.unwrap_or((f64::NAN, f64::NAN, f64::NAN));
        let ns_min = m.ns_per_call.iter().copied().fold(f64::INFINITY, f64::min);
        let flops = opts.m as f64 * tile.n as f64 * p.kc as f64 * tile.dtype.flops_per_mac();
        let ns_arr = m
            .ns_per_call
            .iter()
            .map(|x| format!("{x:.3}"))
            .collect::<Vec<_>>()
            .join(",");
        let fpc_arr = match &m.fpc_samples {
            Some(v) => v
                .iter()
                .map(|x| format!("{x:.6}"))
                .collect::<Vec<_>>()
                .join(","),
            None => String::new(),
        };
        let fpc_arr_json = if fpc_arr.is_empty() {
            "null".to_string()
        } else {
            format!("[{fpc_arr}]")
        };
        println!(
            "{{\
\"status\":\"ok\",\
\"dtype\":{dtype},\
\"m\":{m},\
\"n\":{n},\
\"kc\":{kc},\
\"residency\":{res},\
\"isa\":{isa},\
\"table\":{table},\
\"kernel\":{kernel},\
\"mr\":{mr},\
\"rows\":{rows},\
\"a_panels\":{a_panels},\
\"c_tiles\":{c_tiles},\
\"ldc\":{ldc},\
\"reps\":{reps},\
\"samples\":{samples},\
\"cycles_source\":{csrc},\
\"perf_reject\":{prej},\
\"ghz_pre\":{ghz_pre},\
\"ghz_post\":{ghz_post},\
\"flops_per_call\":{flops},\
\"ns_samples\":[{ns_arr}],\
\"fpc_samples\":{fpc_arr_json},\
\"ns_min\":{ns_min},\
\"ns_q1\":{ns_q1},\
\"ns_median\":{ns_med},\
\"ns_q3\":{ns_q3},\
\"fpc_q1\":{fpc_q1},\
\"fpc_median\":{fpc_med},\
\"fpc_q3\":{fpc_q3},\
\"correctness\":\"ok\"\
}}",
            dtype = json_str(opts.dtype.name()),
            m = opts.m,
            n = opts.n,
            kc = p.kc,
            res = json_str(opts.residency.name()),
            isa = json_str(tile.isa.name()),
            table = json_str(tile.table),
            kernel = json_str(&tile.label()),
            mr = tile.mr,
            rows = tile.mr,
            a_panels = p.a_panels,
            c_tiles = p.tiles.len(),
            ldc = p.ldc,
            reps = m.reps,
            samples = opts.samples,
            csrc = json_str(counter_name),
            prej = m
                .perf_reject
                .as_deref()
                .map(json_str)
                .unwrap_or_else(|| "null".into()),
            ghz_pre = jnum(m.ghz_pre, 4),
            ghz_post = jnum(m.ghz_post, 4),
            flops = format!("{flops:.1}"),
            ns_arr = ns_arr,
            fpc_arr_json = fpc_arr_json,
            ns_min = jnum(Some(ns_min), 3),
            ns_q1 = jnum(Some(trial.0), 3),
            ns_med = jnum(Some(trial.1), 3),
            ns_q3 = jnum(Some(trial.2), 3),
            fpc_q1 = jnum(Some(fq.0), 6),
            fpc_med = jnum(Some(fq.1), 6),
            fpc_q3 = jnum(Some(fq.2), 6),
        );
    }

    pub fn main() {
        let args: Vec<String> = std::env::args().skip(1).collect();
        let opts = parse_args(&args).unwrap_or_else(|e| {
            eprintln!("{e}");
            std::process::exit(2);
        });
        if let Some(cpu) = opts.cpu {
            if let Err(e) = pin(cpu) {
                eprintln!("probe_k1: {e}");
                std::process::exit(2);
            }
        }
        let cpu = opts.cpu.unwrap_or_else(current_cpu);
        let tile = if opts.isa == "auto" {
            // Pick the widest available kernel table that has this register tile.
            let mut found = None;
            for isa in [Isa::Avx512, Isa::Avx2] {
                if isa.available() {
                    if let Ok(t) = find_tile(isa, opts.dtype, opts.m, opts.n) {
                        found = Some(t);
                        break;
                    }
                }
            }
            match found {
                Some(t) => t,
                None => {
                    eprintln!(
                        "probe_k1: no available {} kernel with a {}x{} register tile",
                        opts.dtype.name(),
                        opts.m,
                        opts.n
                    );
                    std::process::exit(3);
                }
            }
        } else {
            let isa = Isa::select(Some(&opts.isa)).unwrap_or_else(|e| {
                eprintln!("probe_k1: {e}");
                std::process::exit(2);
            });
            if !isa.available() {
                eprintln!(
                    "probe_k1: requested ISA {} is not available on this CPU",
                    isa.name()
                );
                std::process::exit(3);
            }
            match find_tile(isa, opts.dtype, opts.m, opts.n) {
                Ok(t) => t,
                Err(e) => {
                    eprintln!("probe_k1: {e}");
                    std::process::exit(3);
                }
            }
        };
        let caches = Caches {
            l1d: cache_bytes(cpu, 1).unwrap_or(48 << 10),
            l2: cache_bytes(cpu, 2).unwrap_or(1 << 20),
            l3: cache_bytes(cpu, 3).unwrap_or(32 << 20),
        };
        let p = match prepare(&tile, opts.residency, opts.kc, opts.ldc, &caches) {
            Ok(p) => p,
            Err(e) => {
                eprintln!("probe_k1: prepare failed: {e}");
                std::process::exit(2);
            }
        };
        if let Err(e) = check_correctness(&tile, &p) {
            eprintln!("probe_k1: {e}");
            std::process::exit(1);
        }
        let mut counter: Box<dyn Counter> = match perf_cycles_counter() {
            Ok(f) => Box::new(PerfCounter { file: f }),
            Err(_) => Box::new(CalibratedCounter),
        };
        let alpha_f64 = 1.0f64;
        let alpha_f32 = 1.0f32;
        let alpha_c64 = [1.0f64, 0.0f64];
        let alpha_ptr: *const () = match opts.dtype {
            Dtype::F64 => &alpha_f64 as *const f64 as *const (),
            Dtype::F32 => &alpha_f32 as *const f32 as *const (),
            Dtype::C64 => &alpha_c64 as *const [f64; 2] as *const (),
        };
        let mut inf = info(&tile, p.kc, p.c.ptr, p.ldc, alpha_ptr);
        let flops_per_call =
            opts.m as f64 * tile.n as f64 * p.kc as f64 * tile.dtype.flops_per_mac();
        let panel = p.panel;
        let mut next_a = 0usize;
        let mut next_c = 0usize;
        let a_ptr = p.a.ptr;
        let b_ptr = p.b.ptr;
        let c_ptr = p.c.ptr;
        let tiles_len = p.tiles.len();
        let a_panels = p.a_panels;
        let tiles = &p.tiles;
        let measurement = measure_case(
            counter.as_mut(),
            flops_per_call,
            opts.prime_ms,
            opts.sample_ms,
            opts.samples,
            |reps| {
                for _ in 0..reps {
                    let c_off = unsafe { c_ptr.add(tiles[next_c] * tile.dtype.sizeof()) };
                    inf.ptr = c_off as *mut ();
                    let a_off = unsafe { a_ptr.add(next_a * panel * tile.dtype.sizeof()) };
                    unsafe { call(&tile, a_off, b_ptr, &inf) };
                    next_a += 1;
                    if next_a == a_panels {
                        next_a = 0;
                    }
                    next_c += 1;
                    if next_c == tiles_len {
                        next_c = 0;
                    }
                }
            },
        );
        let cname = counter.name();
        print_result(&opts, &tile, &p, &measurement, &cname);
        if measurement.perf_reject.is_some() {
            eprintln!("probe_k1: cycle-counter or clock calibration rejected; FLOP/cycle withheld");
            std::process::exit(4);
        }
    }

    #[cfg(test)]
    mod tests {
        use super::*;

        #[test]
        fn perf_sample_parses_value_enabled_running_in_order() {
            let mut b = [0u8; 24];
            b[..8].copy_from_slice(&7u64.to_ne_bytes());
            b[8..16].copy_from_slice(&11u64.to_ne_bytes());
            b[16..].copy_from_slice(&13u64.to_ne_bytes());
            assert_eq!(
                PerfSample::from_bytes(&b),
                PerfSample {
                    count: 7,
                    enabled_ns: 11,
                    running_ns: 13
                }
            );
        }

        #[test]
        fn cycle_interval_rejects_partial_and_zero_counts() {
            let s = |count, enabled_ns, running_ns| PerfSample {
                count,
                enabled_ns,
                running_ns,
            };
            assert_eq!(
                cycles_between(s(1000, 5000, 5000), s(41000, 15000, 15000)),
                Ok(40000)
            );
            assert_eq!(
                cycles_between(s(0, 0, 0), s(20000, 10000, 5000)),
                Err(CounterReject::Multiplexed { multiplier: 2.0 })
            );
            assert_eq!(
                cycles_between(s(5, 100, 100), s(5, 900, 100)),
                Err(CounterReject::Multiplexed {
                    multiplier: f64::INFINITY
                })
            );
            assert_eq!(
                cycles_between(s(5, 100, 100), s(5, 900, 900)),
                Err(CounterReject::ZeroCount)
            );
            assert_eq!(
                cycles_between(s(5, 100, 100), s(4, 900, 900)),
                Err(CounterReject::NotMonotonic)
            );
        }

        struct StubCounter {
            samples: Vec<(u64, f64)>,
            next: usize,
        }

        impl Counter for StubCounter {
            fn name(&self) -> String {
                "stub:fixed-cycles".into()
            }

            fn read(&mut self, run: &mut dyn FnMut()) -> (CycleRead, f64) {
                run();
                let (cy, ns) = self.samples[self.next];
                self.next += 1;
                (CycleRead::Counted(cy), ns)
            }
        }

        #[test]
        fn stub_cycle_counter_gives_deterministic_flops_per_cycle() {
            // 48*4*16*2 = 6144 flops per call; two calls per sample.
            let flops_per_call = 2.0 * 48.0 * 4.0 * 16.0;
            let mut stub = StubCounter {
                samples: vec![(1200, 600.0), (2400, 1200.0), (1800, 900.0), (2100, 1050.0)],
                next: 0,
            };
            let m = measure_with_counter(&mut stub, flops_per_call, 2, 4, 0, |_| {});
            assert_eq!(m.reps, 2);
            let fpc = m
                .fpc_samples
                .expect("counted samples must yield FLOP/cycle");
            // cycles are per two calls, so every sample is exactly 6144*2/cycles.
            let want = vec![
                12288.0 / 1200.0,
                12288.0 / 2400.0,
                12288.0 / 1800.0,
                12288.0 / 2100.0,
            ];
            assert_eq!(fpc, want);
            let (q1, med, q3) = m.fpc_q.unwrap();
            assert!(q1 <= med && med <= q3);
            assert_eq!(m.perf_reject, None);
        }

        #[test]
        fn prime_runs_case_batches_outside_the_recorded_samples() {
            for prime_ms in [0, 1] {
                let mut stub = StubCounter {
                    samples: vec![(1200, 600.0); 4],
                    next: 0,
                };
                let mut calls = 0;
                let measurement = measure_with_counter(&mut stub, 1000.0, 2, 4, prime_ms, |reps| {
                    assert_eq!(reps, 2);
                    calls += 1;
                });
                assert_eq!(stub.next, 4);
                assert_eq!(measurement.ns_per_call, vec![300.0; 4]);
                assert_eq!(calls > 4, prime_ms > 0);
                if prime_ms == 0 {
                    assert_eq!(calls, 4);
                }
            }
        }

        #[test]
        fn clock_calibration_drift_over_one_percent_is_refused() {
            assert!(!calibration_unstable(2.0, 2.019));
            assert!(calibration_unstable(2.0, 2.021));
            assert!(calibration_unstable(2.0, 1.979));
            assert!(calibration_unstable(0.0, 2.0));
        }

        #[test]
        fn rejected_counter_sample_withholds_the_rate() {
            struct RejectingCounter;
            impl Counter for RejectingCounter {
                fn name(&self) -> String {
                    "stub:multiplexed".into()
                }
                fn read(&mut self, run: &mut dyn FnMut()) -> (CycleRead, f64) {
                    run();
                    (
                        CycleRead::Rejected(CounterReject::Multiplexed { multiplier: 2.0 }),
                        100.0,
                    )
                }
            }
            let mut c = RejectingCounter;
            let m = measure_with_counter(&mut c, 1000.0, 1, 4, 0, |_| {});
            assert!(m.fpc_samples.is_none());
            assert!(m.fpc_q.is_none());
            assert_eq!(m.perf_reject.as_deref(), Some("perf_reject:4/4:x2.000"));
        }

        #[test]
        fn tile_lookup_follows_crate_tables_for_all_dtypes() {
            let t = find_tile(Isa::Avx512, Dtype::F64, 48, 4).unwrap();
            assert_eq!(t.table, "512x4");
            assert_eq!(t.label(), "avx512-f64-512x4-48x4");
            let t = find_tile(Isa::Avx512, Dtype::F64, 24, 8).unwrap();
            assert_eq!(t.table, "512x8");
            let t = find_tile(Isa::Avx2, Dtype::F64, 12, 4).unwrap();
            assert_eq!(t.table, "256");
            assert_eq!(
                find_tile(Isa::Avx512, Dtype::F32, 96, 4).unwrap().table,
                "512x4"
            );
            assert_eq!(
                find_tile(Isa::Avx2, Dtype::F32, 24, 4).unwrap().table,
                "256"
            );
            assert_eq!(
                find_tile(Isa::Avx512, Dtype::C64, 24, 4).unwrap().table,
                "512x4"
            );
            assert_eq!(find_tile(Isa::Avx2, Dtype::C64, 6, 4).unwrap().table, "256");
            assert!(find_tile(Isa::Avx2, Dtype::F64, 24, 8).is_err());
        }
    }
}

fn main() {
    #[cfg(all(target_arch = "x86_64", target_os = "linux"))]
    imp::main();
    #[cfg(not(all(target_arch = "x86_64", target_os = "linux")))]
    {
        eprintln!("probe_k1: x86_64 Linux only (aarch64 is a later item)");
        std::process::exit(2);
    }
}
