//! Placement for the isolated vendor timing child, before any Rayon pool exists.
use std::process::Command;
use std::time::{Duration, Instant};

use crate::{run_record, vendor};

const MASK: &str = "FBENCH_VENDOR_CPUS";

fn places(cpus: &[usize]) -> String {
    cpus.iter()
        .map(|c| format!("{{{c}}}"))
        .collect::<Vec<_>>()
        .join(",")
}

fn validate_mask(cpus: &[usize], workers: usize) -> Result<(), String> {
    if !cpus.is_empty() && cpus.len() == workers && cpus.windows(2).all(|w| w[0] < w[1]) {
        Ok(())
    } else {
        Err(format!(
            "vendor placement needs {workers} distinct CPUs, got {cpus:?}"
        ))
    }
}

/// OpenMP can consume affinity variables in a loader constructor, before Rust main.
pub fn prepare(cmd: &mut Command, workers: usize) -> Result<(), String> {
    let status = std::fs::read_to_string("/proc/thread-self/status").map_err(|e| e.to_string())?;
    let cpus = run_record::allowed_cpus(&status).ok_or("cannot read process CPU mask")?;
    validate_mask(&cpus, workers)?;
    cmd.env(MASK, run_record::format_cpu_list(&cpus));
    if vendor::NAME == "openblas" {
        cmd.env("OPENBLAS_NUM_THREADS", workers.to_string())
            .env("OPENBLAS_MAIN_FREE", "1");
    } else {
        for key in [
            "KMP_AFFINITY",
            "KMP_HW_SUBSET",
            "KMP_PLACE_THREADS",
            "GOMP_CPU_AFFINITY",
        ] {
            cmd.env_remove(key);
        }
        cmd.env("OMP_PLACES", places(&cpus))
            .env("OMP_PROC_BIND", "close");
    }
    Ok(())
}

pub struct Placement {
    cpus: Vec<usize>,
    initial: Vec<(i32, Vec<usize>)>,
    restart_reported: std::cell::Cell<bool>,
}

impl Placement {
    pub fn start(threads: usize) -> Result<Self, String> {
        let cpus = std::env::var(MASK)
            .ok()
            .and_then(|s| run_record::parse_cpu_list(&s))
            .ok_or("vendor child has no launcher CPU mask")?;
        validate_mask(&cpus, threads)?;
        if vendor::NAME != "openblas"
            && (std::env::var("OMP_PLACES").ok().as_deref() != Some(&places(&cpus))
                || std::env::var("OMP_PROC_BIND").ok().as_deref() != Some("close"))
        {
            return Err("vendor child has incorrect OpenMP placement settings".into());
        }
        vendor::set_threads(threads)?;
        if vendor::NAME == "openblas" && vendor::identity().parallel.as_deref() != Some("pthread") {
            return Err("vendor placement requires pthread OpenBLAS".into());
        }
        // A small timed operation need not activate the entire team. Materialize the
        // pool with an untimed full-width BLAS call, with no other pools in this child.
        vendor::start_pool();
        let tasks = tasks()?;
        if vendor::NAME == "openblas" {
            if tasks.len() != threads {
                return Err(format!(
                    "OpenBLAS created {} threads, expected {threads}",
                    tasks.len()
                ));
            }
            for ((tid, _), cpu) in tasks.iter().zip(&cpus) {
                pin(*tid, *cpu)?;
            }
        }
        let initial = self::tasks()?;
        verify_start(&initial, &cpus)?;
        Ok(Self {
            cpus,
            initial,
            restart_reported: std::cell::Cell::new(false),
        })
    }

    /// Check the live vendor team and return how many vendor threads are alive.
    ///
    /// A kernel may retire workers or restart them with new TIDs; the budget is the value
    /// the library reports, so every live worker must stay on a distinct CPU of the mask.
    /// Fewer live workers than requested is a fact to record, not a failure; more than
    /// requested, a stacked CPU, or a CPU outside the mask is an error.
    pub fn require(&self) -> Result<usize, String> {
        vendor::require_threads(self.cpus.len())?;
        let actual = tasks()?;
        verify(&actual, &self.cpus)?;
        if actual != self.initial && !self.restart_reported.get() {
            eprintln!(
                "vendor workers changed: {:?} -> {:?}",
                self.initial, actual
            );
            self.restart_reported.set(true);
        }
        Ok(actual.len())
    }

    pub fn describe(&self) -> String {
        self.initial
            .iter()
            .map(|(tid, mask)| format!("{tid}:{}", mask[0]))
            .collect::<Vec<_>>()
            .join("|")
    }
}

/// The untimed materialization call must create the declared team before timing starts.
fn verify_start(tasks: &[(i32, Vec<usize>)], cpus: &[usize]) -> Result<(), String> {
    verify(tasks, cpus)?;
    if tasks.len() == cpus.len() {
        Ok(())
    } else {
        Err(format!(
            "vendor placement expected one thread per CPU {cpus:?}, found {tasks:?}"
        ))
    }
}

/// Every live vendor thread is bound to exactly one CPU, no two share a CPU, none is
/// outside the declared set, and there are no more threads than requested. Fewer live
/// threads than requested is valid: the vendor library chose a narrower live team.
fn verify(tasks: &[(i32, Vec<usize>)], cpus: &[usize]) -> Result<(), String> {
    if tasks.is_empty() {
        return Err(format!(
            "vendor placement expected live workers on CPUs {cpus:?}, found none"
        ));
    }
    let mut actual = Vec::with_capacity(tasks.len());
    for (_, mask) in tasks {
        match mask.as_slice() {
            [cpu] => actual.push(*cpu),
            _ => {
                return Err(format!(
                    "vendor placement expected one thread per CPU {cpus:?}, \
                     found a thread with affinity {mask:?}"
                ));
            }
        }
    }
    actual.sort_unstable();
    if actual.len() > cpus.len()
        || !actual.windows(2).all(|w| w[0] < w[1])
        || !actual.iter().all(|cpu| cpus.contains(cpu))
    {
        return Err(format!(
            "vendor placement expected one thread per CPU {cpus:?}, found {tasks:?}"
        ));
    }
    Ok(())
}

/// Read one snapshot of this process's threads and their CPU masks.
fn task_snapshot() -> std::io::Result<Vec<(i32, Vec<usize>)>> {
    std::fs::read_dir("/proc/self/task")?
        .map(|entry| {
            let entry = entry?;
            let invalid =
                || std::io::Error::new(std::io::ErrorKind::InvalidData, "invalid task status");
            let tid = entry
                .file_name()
                .to_string_lossy()
                .parse::<i32>()
                .map_err(|_| invalid())?;
            let mask =
                run_record::allowed_cpus(&std::fs::read_to_string(entry.path().join("status"))?)
                    .ok_or_else(invalid)?;
            Ok((tid, mask))
        })
        .collect::<std::io::Result<Vec<_>>>()
}

/// A vendor pool may still be starting or retiring workers when the placement is checked:
/// AOCL's OpenMP runtime restarts workers with new TIDs and binds them as they start, so a
/// single scan can catch a thread that exits before its status is read (ENOENT) or two
/// workers briefly sharing a CPU while a restarted worker inherits the creator's mask.
/// Retry transient read failures and wait for two consecutive identical snapshots before
/// judging placement. The caller still verifies the returned snapshot, so a stable wrong
/// placement fails exactly as before.
fn settled_tasks<F>(
    mut snapshot: F,
    limit: Duration,
    interval: Duration,
) -> Result<Vec<(i32, Vec<usize>)>, String>
where
    F: FnMut() -> std::io::Result<Vec<(i32, Vec<usize>)>>,
{
    let deadline = Instant::now() + limit;
    let mut previous = None;
    let mut last = None;
    let mut last_error = None;
    loop {
        match snapshot() {
            Ok(mut current) => {
                current.sort_unstable_by_key(|(tid, _)| (*tid != std::process::id() as i32, *tid));
                if previous.as_ref() == Some(&current) {
                    return Ok(current);
                }
                previous = Some(current.clone());
                last = Some(current);
                last_error = None;
            }
            Err(e) => {
                previous = None;
                last_error = Some(format!("cannot read vendor thread masks: {e}"));
            }
        }
        if Instant::now() >= deadline {
            return match last_error {
                Some(error) => Err(error),
                None => last.ok_or_else(|| "cannot read vendor thread masks".to_owned()),
            };
        }
        std::thread::sleep(interval);
    }
}

const SETTLE_LIMIT: Duration = Duration::from_secs(1);
const SETTLE_INTERVAL: Duration = Duration::from_millis(5);

fn tasks() -> Result<Vec<(i32, Vec<usize>)>, String> {
    settled_tasks(task_snapshot, SETTLE_LIMIT, SETTLE_INTERVAL)
}

#[cfg(target_os = "linux")]
fn pin(tid: i32, cpu: usize) -> Result<(), String> {
    crate::placement::pin_thread(tid, cpu)
}

#[cfg(not(target_os = "linux"))]
fn pin(_tid: i32, _cpu: usize) -> Result<(), String> {
    Err("vendor placement requires Linux".into())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn sparse_mask_and_exact_width() {
        assert_eq!(places(&[2, 7, 14]), "{2},{7},{14}");
        assert!(validate_mask(&[2, 7], 2).is_ok());
        assert!(validate_mask(&[2, 7], 1).is_err());
        assert!(validate_mask(&[2, 7], 3).is_err());
        assert!(validate_mask(&[2, 2], 2).is_err());
    }

    #[test]
    fn owner_exact_thread_lists_pass() {
        // The two exact lists from the AOCL 4T run (job 4157): workers restarted on CPUs 2 and 3.
        let first = [
            (3593960, vec![0]),
            (3593962, vec![1]),
            (3593963, vec![2]),
            (3593964, vec![3]),
        ];
        let first_restarted = [
            (3593960, vec![0]),
            (3593962, vec![1]),
            (3594083, vec![2]),
            (3594084, vec![3]),
        ];
        let second = [
            (3594164, vec![0]),
            (3594166, vec![1]),
            (3594167, vec![2]),
            (3594168, vec![3]),
        ];
        let second_restarted = [
            (3594164, vec![0]),
            (3594166, vec![1]),
            (3594329, vec![2]),
            (3594330, vec![3]),
        ];
        for tasks in [&first, &first_restarted, &second, &second_restarted] {
            assert!(verify(tasks, &[0, 1, 2, 3]).is_ok(), "{tasks:?}");
        }
    }

    #[test]
    fn retired_workers_must_stay_on_the_declared_cpus() {
        // AOCL LU at 8T leaves the initial pool shrunk to four live workers (job 4167).
        let shrunk = [(11, vec![0]), (12, vec![1]), (13, vec![2]), (14, vec![3])];
        assert!(verify(&shrunk, &[0, 1, 2, 3, 4, 5, 6, 7]).is_ok());
        assert!(verify_start(&shrunk, &[0, 1, 2, 3, 4, 5, 6, 7]).is_err());
        assert!(verify(&[(11, vec![0]), (12, vec![4])], &[0, 1, 2, 3]).is_err());
        assert!(verify(&[], &[0]).is_err());
    }

    #[test]
    fn four_of_eight_live_workers_from_job_4167_wide_8t_pass() {
        // The two TID lists the 4167 linalg-wide-8t log recorded after lapack-aocl lu.
        let first = [
            (3967478, vec![0]),
            (3967480, vec![1]),
            (3967481, vec![2]),
            (3967482, vec![3]),
        ];
        let second = [
            (3967552, vec![0]),
            (3967554, vec![1]),
            (3967555, vec![2]),
            (3967556, vec![3]),
        ];
        for tasks in [&first, &second] {
            assert!(verify(tasks, &[0, 1, 2, 3, 4, 5, 6, 7]).is_ok(), "{tasks:?}");
        }
        assert!(verify_start(&first, &[0, 1, 2, 3, 4, 5, 6, 7]).is_err());
    }

    #[test]
    fn two_threads_on_one_cpu_fail() {
        let stacked = [(11, vec![0]), (12, vec![0]), (13, vec![2]), (14, vec![3])];
        assert!(verify(&stacked, &[0, 1, 2, 3]).is_err());
    }

    #[test]
    fn rejects_stacked_unbound_and_extra_workers() {
        let good = [(11, vec![7]), (12, vec![2])];
        assert!(verify(&good, &[2, 7]).is_ok());
        assert!(verify(&[(11, vec![2]), (12, vec![2])], &[2, 7]).is_err());
        assert!(verify(&[(11, vec![2, 7]), (12, vec![2])], &[2, 7]).is_err());
        assert!(verify(&[(11, vec![7]), (12, vec![2]), (13, vec![2, 7])], &[2, 7]).is_err());
        assert!(verify(&[(11, vec![7]), (12, vec![2]), (13, vec![3])], &[2, 7]).is_err());
    }

    #[test]
    fn settled_tasks_retries_a_vanished_thread_and_a_restarting_pool() {
        let bad = vec![(11, vec![0]), (12, vec![15]), (13, vec![15])];
        let good = vec![(11, vec![0]), (12, vec![1]), (13, vec![15])];
        let mut snapshots = vec![
            Err(std::io::Error::new(
                std::io::ErrorKind::NotFound,
                "task exited",
            )),
            Ok(bad),
            Ok(good.clone()),
            Ok(good.clone()),
        ];
        let got = settled_tasks(
            || snapshots.remove(0),
            Duration::from_millis(100),
            Duration::from_millis(1),
        )
        .unwrap();
        assert_eq!(got, good);
        assert!(verify(&got, &[0, 1, 15]).is_ok());
    }

    #[test]
    fn settled_tasks_still_reports_a_stable_wrong_placement() {
        let stacked = vec![(11, vec![0]), (12, vec![0])];
        let mut snapshots = vec![Ok(stacked.clone()), Ok(stacked.clone())];
        let got = settled_tasks(
            || snapshots.remove(0),
            Duration::from_millis(100),
            Duration::from_millis(1),
        )
        .unwrap();
        assert!(verify(&got, &[0, 1]).is_err());
    }

    #[test]
    fn settled_tasks_reports_a_read_that_never_succeeds() {
        let err = settled_tasks(
            || Err(std::io::Error::new(std::io::ErrorKind::NotFound, "gone")),
            Duration::from_millis(5),
            Duration::from_millis(1),
        )
        .unwrap_err();
        assert!(err.contains("cannot read vendor thread masks"), "{err}");
    }
}
