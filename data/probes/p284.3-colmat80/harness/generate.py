#!/usr/bin/env python3
"""Common deterministic skew-symmetric binary matrices for colmat-rs#80 (seed 171/242)."""
from pathlib import Path
import array, hashlib, json, math, sys

if len(sys.argv) != 2:
    raise SystemExit("usage: generate.py OUTPUT_DIR")

root = Path(sys.argv[1])
root.mkdir(parents=True, exist_ok=True)
mask = (1 << 64) - 1
records = []


def sample(i: int, j: int, seed: int) -> float:
    x = (i * 1000003 + j + seed * 0x9E3779B97F4A7C15) & mask
    x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & mask
    x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & mask
    x ^= x >> 31
    return ((x >> 11) / (1 << 53) - 0.5) * 4.0


for n in [2, 64, 128, 256, 512, 1024]:
    for dtype in ["f64", "c64"]:
        data = array.array("d")
        for j in range(n):
            for i in range(n):
                if n == 2:
                    v = 0.0 if i == j else (2.5 if i < j else -2.5)
                    im = 0.0 if i == j else (1.25 if i < j else -1.25)
                elif i == j:
                    v = im = 0.0
                else:
                    p, q = max(i, j), min(i, j)
                    sign = 1.0 if i > j else -1.0
                    v = sign * sample(p, q, 171) / math.sqrt(n)
                    im = sign * sample(p, q, 242) / math.sqrt(n)
                data.append(v)
                if dtype == "c64":
                    data.append(im)
        if sys.byteorder != "little":
            data.byteswap()
        path = root / f"n{n}-{dtype}.bin"
        raw = data.tobytes()
        path.write_bytes(raw)
        if n == 2:
            assert data[2 if dtype == "f64" else 4] == 2.5
        records.append(
            {
                "n": n,
                "dtype": dtype,
                "path": path.name,
                "sha256": hashlib.sha256(raw).hexdigest(),
            }
        )

(root / "manifest.json").write_text(
    json.dumps(
        {
            "seed_real": 171,
            "seed_imag": 242,
            "distribution": "uniform[-2,2]/sqrt(n), independent complex components; testn2 upper 2.5+1.25i",
            "layout": "little-endian column-major, complex interleaved",
            "matrices": records,
        },
        indent=2,
    )
    + "\n"
)
print(f"Generated {len(records)} deterministic matrices and manifest in {root}")
