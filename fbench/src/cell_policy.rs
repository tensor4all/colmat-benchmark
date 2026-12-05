//! Per-cell policy a suite declares: a wall-clock cap per cell shape/size, and cells the arm
//! legitimately omits (colmat-benchmark#189, #190).
//!
//! The recorder exports the declaration from `benchmarks/cell_policy.yaml` as two environment
//! variables, because the toolkit's suite schema is closed and the harness takes no config file:
//!
//! * `FBENCH_CELL_CAPS`: `family|shape|threads=seconds;...`, first match wins, `*` matches anything.
//! * `FBENCH_CELL_OMIT`: `family|shape|threads=reason;...`, same matching; the reason has no `;`.
//!
//! An explicit `--cell-timeout` always beats a declared cap. A cell with no matching entry keeps the
//! flat default.

struct Entry {
    family: String,
    shape: String,
    threads: String,
    value: String,
}

pub struct CellPolicy {
    caps: Vec<Entry>,
    omit: Vec<Entry>,
}

fn parse(text: &str) -> Result<Vec<Entry>, String> {
    let mut out = Vec::new();
    for item in text.split(';').map(str::trim).filter(|i| !i.is_empty()) {
        let (key, value) = item
            .split_once('=')
            .ok_or_else(|| format!("cell policy entry {item:?} is not `family|shape|threads=value`"))?;
        let parts: Vec<&str> = key.split('|').collect();
        if parts.len() != 3 || parts.iter().any(|p| p.is_empty()) || value.trim().is_empty() {
            return Err(format!("cell policy entry {item:?} is not `family|shape|threads=value`"));
        }
        out.push(Entry {
            family: parts[0].to_owned(),
            shape: parts[1].to_owned(),
            threads: parts[2].to_owned(),
            value: value.trim().to_owned(),
        });
    }
    Ok(out)
}

fn find<'a>(entries: &'a [Entry], family: &str, shape: &str, threads: usize) -> Option<&'a Entry> {
    let t = threads.to_string();
    let hit = |pattern: &str, actual: &str| pattern == "*" || pattern == actual;
    entries
        .iter()
        .find(|e| hit(&e.family, family) && hit(&e.shape, shape) && hit(&e.threads, &t))
}

impl CellPolicy {
    pub fn parse(caps: &str, omit: &str) -> Result<Self, String> {
        let caps = parse(caps)?;
        for e in &caps {
            e.value
                .parse::<u64>()
                .map_err(|_| format!("cell cap {:?} is not a number of seconds", e.value))?;
        }
        Ok(Self { caps, omit: parse(omit)? })
    }

    pub fn from_env() -> Result<Self, String> {
        let get = |k: &str| std::env::var(k).unwrap_or_default();
        Self::parse(&get("FBENCH_CELL_CAPS"), &get("FBENCH_CELL_OMIT"))
    }

    /// The declared cap in seconds for this cell, if an entry matches.
    pub fn cap(&self, family: &str, shape: &str, threads: usize) -> Option<u64> {
        find(&self.caps, family, shape, threads).and_then(|e| e.value.parse().ok())
    }

    /// The declared reason this cell is omitted by the arm, if an entry matches.
    pub fn omitted(&self, family: &str, shape: &str, threads: usize) -> Option<&str> {
        find(&self.omit, family, shape, threads).map(|e| e.value.as_str())
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn first_match_wins_and_star_matches_anything() {
        let p = CellPolicy::parse("full_piv_lu|8192|*=7200;*|8192|*=5400", "svd_thin|8192|128=too slow").unwrap();
        assert_eq!(p.cap("full_piv_lu", "8192", 16), Some(7200));
        assert_eq!(p.cap("lu", "8192", 16), Some(5400));
        assert_eq!(p.cap("lu", "4096", 16), None);
        assert_eq!(p.omitted("svd_thin", "8192", 128), Some("too slow"));
        assert_eq!(p.omitted("svd_thin", "8192", 64), None);
    }

    #[test]
    fn malformed_entries_are_refused() {
        assert!(CellPolicy::parse("lu|8192=5", "").is_err());
        assert!(CellPolicy::parse("lu|8192|*=abc", "").is_err());
        assert!(CellPolicy::parse("", "lu|8192|*=").is_err());
    }
}
