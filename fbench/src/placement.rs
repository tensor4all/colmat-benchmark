//! One CPU per Rayon worker, so the `faer` control row is placed like the `colmat` row.
//!
//! The `colmat` row runs on a `threadteam` team, which by default pins each member to its own CPU of
//! the caller's affinity mask. The `faer` row's spindle group runs on the global Rayon pool, whose
//! workers nobody placed: with as many spinning workers as CPUs the scheduler sometimes puts two on
//! one CPU, and every barrier then waits for a time slice. The unchanged control row moved by up to
//! several times between process starts while the `colmat` row of the same process stayed flat, and
//! the baseline-state check refused the pair (tensor4all/colmat-rs#468 on evo2).
//!
//! The rule is the team's: worker `k` gets the `k`-th CPU of the process's own mask, never a CPU
//! outside it. It applies only when the mask holds exactly one CPU per worker, which is how
//! `pinned.sh` launches every measured row; any other mask is left to the scheduler and reported.

/// The CPU of each worker, or `None` when the mask does not hold exactly one CPU per worker.
fn assign(allowed: &[usize], workers: usize) -> Option<Vec<usize>> {
    (!allowed.is_empty() && allowed.len() == workers).then(|| allowed.to_vec())
}

#[cfg(target_os = "linux")]
fn allowed() -> Option<Vec<usize>> {
    crate::run_record::allowed_cpus(&std::fs::read_to_string("/proc/thread-self/status").ok()?)
}

#[cfg(target_os = "linux")]
fn pin_current_thread(cpu: usize) -> Result<(), String> {
    pin_thread(0, cpu)
}

#[cfg(target_os = "linux")]
pub(crate) fn pin_thread(tid: i32, cpu: usize) -> Result<(), String> {
    if cpu >= libc::CPU_SETSIZE as usize {
        return Err(format!("cpu {cpu} does not fit a cpu_set_t"));
    }
    // SAFETY: a zeroed `cpu_set_t` is the empty set, `cpu` is in range, and pid 0 is this thread.
    let failed = unsafe {
        let mut set: libc::cpu_set_t = std::mem::zeroed();
        libc::CPU_SET(cpu, &mut set);
        libc::sched_setaffinity(tid, std::mem::size_of_val(&set), &set) != 0
    };
    if failed {
        return Err(format!("cannot pin a worker to cpu {cpu}: {}", std::io::Error::last_os_error()));
    }
    Ok(())
}

/// Pin every worker of the global Rayon pool; the calling thread keeps the whole mask, because the
/// `colmat` team and the vendor pools take theirs from it. A refused pin is an error, not a warning:
/// the row would claim a placement it does not have.
#[cfg(target_os = "linux")]
pub fn pin_rayon_workers(workers: usize) -> Result<(), String> {
    let Some(cpus) = allowed().and_then(|a| assign(&a, workers)) else {
        return Ok(());
    };
    rayon::broadcast(|ctx| pin_current_thread(cpus[ctx.index()])).into_iter().collect()
}

#[cfg(not(target_os = "linux"))]
pub fn pin_rayon_workers(_workers: usize) -> Result<(), String> {
    Ok(())
}

/// The mask each worker reads back, in worker order (`0|1|2|3`; `0-3|0-3|..` when unpinned).
#[cfg(target_os = "linux")]
pub fn describe() -> String {
    let masks = rayon::broadcast(|_| {
        allowed().map_or("unknown".to_owned(), |a| crate::run_record::format_cpu_list(&a))
    });
    masks.join("|")
}

#[cfg(not(target_os = "linux"))]
pub fn describe() -> String {
    "unplaced".to_owned()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn places_only_a_mask_with_one_cpu_per_worker() {
        assert_eq!(assign(&[0, 1, 2, 3], 4), Some(vec![0, 1, 2, 3]));
        assert_eq!(assign(&[4, 6], 2), Some(vec![4, 6]));
        // one worker on a one-CPU mask is the same rule, not an exception to it
        assert_eq!(assign(&[5], 1), Some(vec![5]));
        // fewer CPUs would stack workers, more would choose for the scheduler
        assert_eq!(assign(&[0, 1], 4), None);
        assert_eq!(assign(&[0, 1, 2, 3], 2), None);
        assert_eq!(assign(&[0, 1], 1), None);
        assert_eq!(assign(&[], 0), None);
    }

    #[cfg(target_os = "linux")]
    #[test]
    fn a_pinned_thread_reads_its_own_cpu_back() {
        std::thread::spawn(|| {
            let cpu = allowed().unwrap()[0];
            pin_current_thread(cpu).unwrap();
            assert_eq!(allowed().unwrap(), [cpu]);
        })
        .join()
        .unwrap();
        assert!(pin_current_thread(usize::MAX).is_err());
    }
}
