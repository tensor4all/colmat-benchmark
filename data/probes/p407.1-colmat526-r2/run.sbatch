#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
# p407.1 round 2 on evo2: colmat-rs#526 own build (fbench links) and
# tlinalg compact_factor through tlbench, both colmat f68171c4 vs f2080915.
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-$PWD}"

W=${P407_WORK_DIR:-/home/shinaoka/work/p407.1-colmat526/r2}
S=${P407_SLOT_DIR:-/home/shinaoka/projects/workers/evo-w13/p407.1-colmat526}
COL_BEFORE=${P407_COL_BEFORE:-$S/colmat-before}
COL_AFTER=${P407_COL_AFTER:-$S/colmat-after}
COL_COUNT=${P407_COL_COUNT:-$S/colmat-count-after}
UP=${P407_UPSTREAM:-$S/upstream-faer}
TOOLKIT=${P407_TOOLKIT:-$S/toolkit}
SR=${P407_SR:-$S/r2}
H_FB=${P407_H_FB:-$W/harness-fbench}
H_TL_B=${P407_H_TL_B:-$W/harness-tl-before}
H_TL_A=${P407_H_TL_A:-$W/harness-tl-after}
TL_B=${P407_TL_B:-$SR/tlinalg-rs-before}
TL_A=${P407_TL_A:-$SR/tlinalg-rs-after}
CH_B=${P407_CH_B:-$SR/cargo-home-before}
CH_A=${P407_CH_A:-$SR/cargo-home-after}
CH_C=${P407_CH_C:-$SR/cargo-home-count}

COL_BEFORE_SHA=f68171c40eda11a96d2d7d3d09316b02f68f1e09
COL_AFTER_SHA=f2080915623229efbdf1f675f59270ed54d3441a
UP_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
H_FB_SHA=0a2ce8f9a4b24de0b2d2311f3b842d6129b9c4e1
H_TL_SHA=339e80b8841042463b4876c3ffdcf0bb6d5c1d3b
TOOLKIT_SHA=4d1ddd57e37a5748c0761515bbd9e92e73308748
TL_SHA=08799fcc4eb596b53044b76cc893954756ed54a2
PROFILE=evo2-zen5-16c-smt-off

export PATH="$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$TOOLKIT${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-$(nproc)}
export RUSTC_WRAPPER=""
unset CARGO_ENCODED_RUSTFLAGS RUSTFLAGS
unset OPENBLAS_NUM_THREADS OMP_NUM_THREADS RAYON_NUM_THREADS MKL_NUM_THREADS \
    MKL_DOMAIN_NUM_THREADS MKL_INTERFACE_LAYER MKL_THREADING_LAYER MKL_DYNAMIC \
    BLIS_NUM_THREADS FLA_NUM_THREADS FBENCH_ALLOW_BOOST FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES
export RUSTFLAGS="-C linker=$W/linker-wrapper.sh"

REHEARSE=${P407_REHEARSE:-0}
if [[ "$REHEARSE" == "1" ]]; then
    export FBENCH_ALLOW_BOOST=1 PINNED_MAX_BUSY=1.0 PINNED_IDLE_SECONDS=1 PINNED_RETRIES=8
    profile=$PROFILE
    allocated=""
    observer_fb=${P407_REHEARSE_OBSERVER:-4-7}
    observer_tl=${P407_REHEARSE_OBSERVER:-4-7}
    PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/rehearse}
else
    source "$H_FB/scripts/evo2/common.sh"
    evo2_check_slurm_and_partition perf ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu /
    evo2_check_power_state / before
    profile=$(evo2_detect_profile /)
    allocated=$(evo2_read_allocated_cpus /)
    PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
    observer_from_profile() {
        python3 - "$1" "$PROFILE" <<'PY'
import sys, yaml
doc = yaml.safe_load(open(sys.argv[1]))
for p in doc["profiles"]:
    if isinstance(p, dict) and p.get("name") == sys.argv[2]:
        for row in p.get("thread_rows") or []:
            if int(row["threads"]) == 1:
                print(row.get("observer") or "")
                raise SystemExit(0)
raise SystemExit(1)
PY
    }
    observer_fb=$(observer_from_profile "$H_FB/benchmarks/profiles.yaml")
    observer_tl=$(observer_from_profile "$H_TL_B/benchmarks/profiles.yaml")
fi
export PINNED_EVIDENCE_DIR
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/build" "$W/cells" "$W/links" "$W/placement" "$W/bin" "$W/dry"

RUSTC_BIN=$(command -v rustc)
SYSROOT=$("$RUSTC_BIN" --print sysroot)
LLD="$SYSROOT/lib/rustlib/x86_64-unknown-linux-gnu/bin/rust-lld"
[[ -x "$LLD" ]] || { echo "ERROR: rust-lld not found at $LLD" >&2; exit 2; }
printf '%s\n' "$LLD" > "$W/rust-lld.path"
chmod +x "$W/linker-wrapper.sh" "$W/bin/ld.lld"

echo "p407.1-r2 init: job=${SLURM_JOB_ID:-manual} mode=${1:-} rehearse=$REHEARSE host=$(hostname) nproc=$(nproc) profile=$profile observer_fb=$observer_fb observer_tl=$observer_tl rustc=$($RUSTC_BIN --version) lld=$LLD"

check_rev() {
    local repo=$1 want=$2 got
    got=$(git -C "$repo" rev-parse HEAD)
    [[ "$got" == "$want" ]] || { echo "ERROR: $repo at $got, want $want" >&2; exit 2; }
    [[ -z "$(git -C "$repo" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: $repo has tracked modifications" >&2; exit 2; }
}
check_revs() {
    check_rev "$COL_BEFORE" "$COL_BEFORE_SHA"
    check_rev "$COL_AFTER" "$COL_AFTER_SHA"
    check_rev "$UP" "$UP_SHA"
    check_rev "$H_FB" "$H_FB_SHA"
    check_rev "$H_TL_B" "$H_TL_SHA"
    check_rev "$H_TL_A" "$H_TL_SHA"
    check_rev "$TOOLKIT" "$TOOLKIT_SHA"
    check_rev "$TL_B" "$TL_SHA"
    check_rev "$TL_A" "$TL_SHA"
    [[ $(git -C "$COL_AFTER" merge-base "$COL_BEFORE_SHA" "$COL_AFTER_SHA") == "$COL_BEFORE_SHA" ]] || {
        echo "ERROR: before is not merge-base of after" >&2; exit 2; }
    [[ $(git -C "$COL_COUNT" rev-parse HEAD) == "$COL_AFTER_SHA" ]] || {
        echo "ERROR: colmat-count-after is not at $COL_AFTER_SHA" >&2; exit 2; }
}
check_revs

pre_measure() {
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_check_power_state / before
        evo2_idle_gate "$H_FB" "$allocated" python3
    fi
}

place_fields() {
    python3 "$W/placement.py" --fields "$1"
}

build_fbench_arm() {
    local arm=$1 checkout rev out
    if [[ "$arm" == before ]]; then checkout=$COL_BEFORE; else checkout=$COL_AFTER; fi
    rev=$(git -C "$checkout" rev-parse HEAD)
    out="$W/build/pin-openblas-${rev:0:12}.env"
    P407_SHUFFLE_SEED= BENCH_VENDOR=openblas BENCH_FEATURES=fbench/link-openblas \
        "$H_FB/scripts/build_for_faer_rev.sh" --checkout "$checkout" --upstream "$UP" \
        --vendor openblas --out "$out" --bin fbench --target-profile "$profile"
    source "$out"
    local bin="$BIN_DIR/fbench"
    local sha; sha=$(sha256sum "$bin" | awk '{print $1}')
    local f; f=$(place_fields "$bin")
    printf 'job_id\tharness\tarm\tcolmat_rev\tbinary\tsha256\tkb0_addrs\tkb0_mods\tkb1_addrs\tkb1_mods\n' \
        > "$W/placement/build-fbench-${arm}.tsv"
    printf '%s\tfbench\t%s\t%s\t%s\t%s\t%s\n' "${SLURM_JOB_ID:-manual}" "$arm" "$rev" "$bin" "$sha" "$f" \
        >> "$W/placement/build-fbench-${arm}.tsv"
    echo "build fbench arm=$arm rev=$rev bin=$bin sha256=$sha placement=$f"
}

build_tl_arm() {
    local arm=$1 H TL CH colrev out
    if [[ "$arm" == before ]]; then H=$H_TL_B; TL=$TL_B; CH=$CH_B; colrev=$COL_BEFORE_SHA; else H=$H_TL_A; TL=$TL_A; CH=$CH_A; colrev=$COL_AFTER_SHA; fi
    out="$W/build/pin-tl-${arm}.env"
    P407_SHUFFLE_SEED= CARGO_HOME="$CH" "$H/scripts/build_for_tlinalg_rev.sh" "$TL" "$out" tlbench
    source "$out"
    local bin="$BIN_DIR/tlbench"
    local sha; sha=$(sha256sum "$bin" | awk '{print $1}')
    local f; f=$(place_fields "$bin")
    printf 'job_id\tharness\tarm\tcolmat_rev\ttlinalg_rev\tbinary\tsha256\tkb0_addrs\tkb0_mods\tkb1_addrs\tkb1_mods\n' \
        > "$W/placement/build-tl-${arm}.tsv"
    printf '%s\ttlbench\t%s\t%s\t%s\t%s\t%s\t%s\n' "${SLURM_JOB_ID:-manual}" "$arm" \
        "$colrev" "$TL_SHA" "$bin" "$sha" "$f" >> "$W/placement/build-tl-${arm}.tsv"
    echo "build tlbench arm=$arm rev=$TL_SHA bin=$bin sha256=$sha placement=$f"
}

build_pathcounts() {
    mkdir -p "$W/pathcount-fbench/src" "$W/target-pathcount-fbench" "$W/target-pathcount-tl"
    sed "s|@COL_COUNT@|$COL_COUNT|g" "$W/pathcount-fbench-src/Cargo.toml.in" > "$W/pathcount-fbench/Cargo.toml"
    cp "$W/pathcount-fbench-src/src_main.rs" "$W/pathcount-fbench/src/main.rs"
    cp "$W/pathcount-fbench-src/Cargo.lock" "$W/pathcount-fbench/Cargo.lock"
    (
        cd "$W/pathcount-fbench"
        RUSTC_WRAPPER="" CARGO_TARGET_DIR="$W/target-pathcount-fbench" \
            CARGO_BUILD_JOBS="$CARGO_BUILD_JOBS" cargo build --release --locked
    )
    "$W/target-pathcount-fbench/release/pathcount" > "$W/build/path-counts-fbench.tsv"
    echo "pathcount fbench:"; cat "$W/build/path-counts-fbench.tsv"

    mkdir -p "$TL_A/crates/tlinalg/examples"
    cp "$W/pathcount-tl-example.rs" "$TL_A/crates/tlinalg/examples/p407pathcount.rs"
    (
        cd "$TL_A"
        RUSTC_WRAPPER="" CARGO_HOME="$CH_C" CARGO_TARGET_DIR="$W/target-pathcount-tl" \
            CARGO_BUILD_JOBS="$CARGO_BUILD_JOBS" \
            cargo build --release -p tlinalg --example p407pathcount
    )
    "$W/target-pathcount-tl/release/examples/p407pathcount" > "$W/build/path-counts-tlinalg.tsv"
    echo "pathcount tlinalg:"; cat "$W/build/path-counts-tlinalg.tsv"
}

run_fbench_one() {
    local shape=$1 arm=$2 round=$3 slot=$4 seed=$5
    local checkout rev out bin sha f kb0a kb0m kb1a kb1m label
    if [[ "$arm" == before ]]; then checkout=$COL_BEFORE; else checkout=$COL_AFTER; fi
    rev=$(git -C "$checkout" rev-parse HEAD)
    export P407_SHUFFLE_SEED="$seed"
    touch "$H_FB/fbench/src/main.rs"
    BENCH_VENDOR=openblas BENCH_FEATURES=fbench/link-openblas \
        "$H_FB/scripts/build_for_faer_rev.sh" --checkout "$checkout" --upstream "$UP" \
        --vendor openblas --out "$W/build/pin-openblas-${rev:0:12}.env" --bin fbench --target-profile "$profile"
    source "$W/build/pin-openblas-${rev:0:12}.env"
    bin="$BIN_DIR/fbench"
    [[ -x "$bin" ]] || { echo "ERROR: missing $bin" >&2; exit 2; }
    sha=$(sha256sum "$bin" | awk '{print $1}')
    IFS=$'\t' read -r kb0a kb0m kb1a kb1m < <(place_fields "$bin")
    label="p407.1-526-fb-${shape}-r${round}-s${slot}-${arm}-l${seed}-j${SLURM_JOB_ID:-manual}"
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "${SLURM_JOB_ID:-manual}" "fbench" "$H_FB_SHA" "$rev" "$rev" "$arm" "qr_factor" "$shape" \
        "$round" "$slot" "$seed" "$bin" "$sha" "$kb0a" "$kb0m" "$kb1a" "$kb1m" "$label" \
        >> "$W/links/links-${SLURM_JOB_ID:-manual}-fb-${shape}.tsv"
    echo "=== fbench cell job=${SLURM_JOB_ID:-manual} shape=$shape arm=$arm round=$round slot=$slot seed=$seed rev=$rev sha=$sha kb0_mods=$kb0m kb1_mods=$kb1m label=$label start=$(date -Is) ==="
    local -a cmd
    if [[ "$REHEARSE" == "1" ]]; then
        export P407_HARNESS="$H_FB"
        cmd=(python3 "$W/rehearse_record.py" "$profile" p407-526-1t --vendor openblas
            --checkout "$checkout" --upstream "$UP" --cells "target/qr_factor/${shape}/c64/f/1"
            --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250
            --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    else
        cmd=(python3 "$H_FB/scripts/record_run.py" "$profile" p407-526-1t --vendor openblas
            --checkout "$checkout" --upstream "$UP" --cells "target/qr_factor/${shape}/c64/f/1"
            --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250
            --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    fi
    pre_measure
    local rc=0
    ( cd "$H_FB" && taskset -c "$observer_fb" "${cmd[@]}" ) || rc=$?
    echo "=== fbench cell done arm=$arm round=$round slot=$slot rc=$rc end=$(date -Is) ==="
    return $rc
}

run_tl_one() {
    local shape=$1 arm=$2 round=$3 slot=$4 seed=$5
    local H TL CH colrev out bin sha f kb0a kb0m kb1a kb1m label
    if [[ "$arm" == before ]]; then H=$H_TL_B; TL=$TL_B; CH=$CH_B; colrev=$COL_BEFORE_SHA; else H=$H_TL_A; TL=$TL_A; CH=$CH_A; colrev=$COL_AFTER_SHA; fi
    export CARGO_HOME="$CH"
    export P407_SHUFFLE_SEED="$seed"
    touch "$TL/crates/tlinalg-bench/src/bin/tlbench.rs"
    "$H/scripts/build_for_tlinalg_rev.sh" "$TL" "$W/build/pin-tl-${arm}.env" tlbench
    source "$W/build/pin-tl-${arm}.env"
    bin="$BIN_DIR/tlbench"
    [[ -x "$bin" ]] || { echo "ERROR: missing $bin" >&2; exit 2; }
    sha=$(sha256sum "$bin" | awk '{print $1}')
    IFS=$'\t' read -r kb0a kb0m kb1a kb1m < <(place_fields "$bin")
    label="p407.1-526-tl-${shape}-r${round}-s${slot}-${arm}-l${seed}-j${SLURM_JOB_ID:-manual}"
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "${SLURM_JOB_ID:-manual}" "tlbench" "$H_TL_SHA" "$TL_SHA" "$colrev" "$arm" "householder_factor" "$shape" \
        "$round" "$slot" "$seed" "$bin" "$sha" "$kb0a" "$kb0m" "$kb1a" "$kb1m" "$label" \
        >> "$W/links/links-${SLURM_JOB_ID:-manual}-tl-${shape}.tsv"
    echo "=== tlinalg cell job=${SLURM_JOB_ID:-manual} shape=$shape arm=$arm round=$round slot=$slot seed=$seed colmat=$colrev sha=$sha kb0_mods=$kb0m kb1_mods=$kb1m label=$label start=$(date -Is) ==="
    local -a cmd
    if [[ "$REHEARSE" == "1" ]]; then
        export P407_HARNESS="$H"
        cmd=(python3 "$W/rehearse_record.py" "$profile" tlinalg-scaling
            --checkout "$TL" --cells "householder-scaling/householder_factor/${shape}/c64/-/1"
            --aa 2 --reps 5 --prime-ms 1250 --no-publish --label "$label" --allow-local-commits)
    else
        cmd=(python3 "$H/scripts/record_run.py" "$profile" tlinalg-scaling
            --checkout "$TL" --cells "householder-scaling/householder_factor/${shape}/c64/-/1"
            --aa 2 --reps 5 --prime-ms 1250 --no-publish --label "$label" --allow-local-commits)
    fi
    pre_measure
    local rc=0
    ( cd "$H" && taskset -c "$observer_tl" "${cmd[@]}" ) || rc=$?
    echo "=== tlinalg cell done arm=$arm round=$round slot=$slot rc=$rc end=$(date -Is) ==="
    return $rc
}

mode=${1:?mode required}
shift || true

rc=0
if [[ "$mode" == "build" ]]; then
    arm=${1:?build arm required}
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_idle_gate "$H_FB" "$allocated" python3
    fi
    build_fbench_arm "$arm"
    build_tl_arm "$arm"
    if [[ "$arm" == after ]]; then
        build_pathcounts
    fi
    python3 - "$W" "$arm" "$COL_BEFORE_SHA" "$COL_AFTER_SHA" "$UP_SHA" "$H_FB_SHA" "$H_TL_SHA" "$TOOLKIT_SHA" "$TL_SHA" <<'PY'
import json, pathlib, sys
w, arm, *vals = sys.argv[1:]
keys = ["colmat_before", "colmat_after", "upstream_faer", "harness_fbench", "harness_tlbench", "toolkit", "tlinalg_rs"]
out = {"round": "r2", "arm": arm, **dict(zip(keys, vals))}
pathlib.Path(w, "build", f"provenance-{arm}.json").write_text(json.dumps(out, indent=2) + "\n")
print("provenance", out)
PY
    echo "p407.1-r2 build done arm=$arm job=${SLURM_JOB_ID:-manual}"
elif [[ "$mode" == "cell-fbench" ]]; then
    shape=${1:?shape required}
    printf 'job_id\tharness\tharness_commit\tcolmat_rev\tlibrary_commit\tarm\tcell\tshape\tround\tslot\tlink_seed\tbinary\tsha256\tkb0_addrs\tkb0_mods\tkb1_addrs\tkb1_mods\tlabel\n' \
        > "$W/links/links-${SLURM_JOB_ID:-manual}-fb-${shape}.tsv"
    items=()
    if [[ "$REHEARSE" == "1" && "${P407_ONLY_ONE:-0}" == "1" ]]; then
        items=("after 1 2 1")
    else
        for round in 1 2 3; do
            for slot in 1 2 3 4; do
                case "$slot" in 1|4) arm=before ;; 2|3) arm=after ;; esac
                if [[ $slot -le 2 ]]; then seed=$((2*round-1)); else seed=$((2*round)); fi
                items+=("$arm $round $slot $seed")
            done
        done
    fi
    for item in "${items[@]}"; do
        read -r arm round slot seed <<< "$item"
        run_fbench_one "$shape" "$arm" "$round" "$slot" "$seed" || { rc=$?; break; }
    done
    echo "p407.1-r2 cell-fbench done shape=$shape job=${SLURM_JOB_ID:-manual} rc=$rc"
elif [[ "$mode" == "cell-tl" ]]; then
    shape=${1:?shape required}
    printf 'job_id\tharness\tharness_commit\tlibrary_commit\tcolmat_rev\tarm\tcell\tshape\tround\tslot\tlink_seed\tbinary\tsha256\tkb0_addrs\tkb0_mods\tkb1_addrs\tkb1_mods\tlabel\n' \
        > "$W/links/links-${SLURM_JOB_ID:-manual}-tl-${shape}.tsv"
    items=()
    if [[ "$REHEARSE" == "1" && "${P407_ONLY_ONE:-0}" == "1" ]]; then
        items=("after 1 2 1")
    else
        for round in 1 2 3; do
            for slot in 1 2 3 4; do
                case "$slot" in 1|4) arm=before ;; 2|3) arm=after ;; esac
                if [[ $slot -le 2 ]]; then seed=$((2*round-1)); else seed=$((2*round)); fi
                items+=("$arm $round $slot $seed")
            done
        done
    fi
    for item in "${items[@]}"; do
        read -r arm round slot seed <<< "$item"
        run_tl_one "$shape" "$arm" "$round" "$slot" "$seed" || { rc=$?; break; }
    done
    echo "p407.1-r2 cell-tl done shape=$shape job=${SLURM_JOB_ID:-manual} rc=$rc"
else
    echo "ERROR: unknown mode $mode" >&2
    exit 2
fi

if [[ "$REHEARSE" != "1" ]]; then
    if ! (source "$H_FB/scripts/evo2/common.sh"; evo2_check_power_state / after); then
        echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-manual}" >&2
        exit 2
    fi
fi
exit "$rc"
