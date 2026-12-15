#!/usr/bin/env python3
"""Compare the output of review/recompute.c with a results.csv from the main code, row by row.

Usage: recompute_compare.py OUT.csv [RESULTS.csv]   (default data/results.csv)
       recompute_compare.py --run N [RESULTS.csv]   build recompute.c with gcc in a
                                                    temporary folder, run it to N first"""
import csv, subprocess, sys, tempfile
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit(__doc__)
if sys.argv[1] == "--run":
    N = sys.argv.pop(2)
    tmp = tempfile.TemporaryDirectory()
    exe, out = Path(tmp.name) / "recompute", Path(tmp.name) / "out.csv"
    subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", "-o", exe,
                    Path(__file__).resolve().parent / "recompute.c"], check=True)
    with open(out, "w") as f:
        subprocess.run([exe, N], stdout=f, check=True)
    sys.argv[1] = str(out)

res = sys.argv[2] if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / "data" / "results.csv"
KEYS = ("n", "size", "min", "max", "holes")
a, b = ([tuple(r[k] for k in KEYS) for r in csv.DictReader(open(p))] for p in (sys.argv[1], res))
m = min(len(a), len(b))
bad = [x[0] for x, y in zip(a, b) if x != y]
ok = m > 0 and not bad
print(f"rows: {len(a)} recomputed, {len(b)} in results; compared n = 1 to {m}; "
      f"{sum(1 for r in a[:m] if r[4])} sets with holes; mismatches {len(bad)} {bad[:10]}")
print("VERDICT:", "PASS" if ok else "FAIL")
sys.exit(not ok)
