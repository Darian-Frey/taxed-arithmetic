#!/usr/bin/env python3
"""Check the Lean proofs in lean/ (F-031). Needs Lean: https://lean-lang.org (elan).

1. Build the proofs, and check that no step is missing (Lean marks a gap "sorryAx") and that
   only Lean's three standard axioms are used.
2. Lean checks proofs, not definitions: compare Lean's taxed addition with taxed.py.
3. Check that the build can fail: three slightly stronger, false statements must be rejected.
"""
import os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from taxed import tadd

LEAN = Path(__file__).resolve().parent.parent / "lean"
ENV = dict(os.environ, PATH=os.environ["PATH"] + os.pathsep + str(Path.home() / ".elan/bin"))
THEOREMS = ["phi_add_le", "lower_bound", "lower_bound_two"]
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
# (what is made false, true text, false text)
FALSE = [
    ("Proposition 15(a) plus 1", "n + (n - 1) / (b - 1) ≤ v :=", "n + (n - 1) / (b - 1) + 1 ≤ v :="),
    ("Theorem 1 plus 1", "2 * n - 1 ≤ v :=", "2 * n ≤ v :="),
    ("Lemma 15.1 strict", "phi b a + phi b c ≤ phi b (add b a c)", "phi b a + phi b c < phi b (add b a c)"),
]
EVAL = """import Taxed
def main : IO Unit := do
  for b in [2,3,4,5,7,10,12,16] do
    for a in List.range 150 do
      for c in List.range 150 do
        IO.println s!"{b} {a} {c} {Taxed.add b a c}"
  for (b,a,c) in [(2,2^61-1,1),(3,3^40-1,3^20+5),(10,999999999999,1),(10,123456789987,987654321123)] do
    IO.println s!"{b} {a} {c} {Taxed.add b a c}"
"""


def lake(*args):
    p = subprocess.run(["lake", *args], cwd=LEAN, env=ENV, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


if not shutil.which("lake", path=ENV["PATH"]):
    sys.exit("Lean is not installed (no 'lake' command found); nothing was checked")

code, out = lake("build")
if code:
    sys.exit(out + "\nthe build failed")
src = (LEAN / "Taxed/LowerBound.lean").read_text()
code, out = lake("env", "lean", "Taxed/LowerBound.lean")
used = {m[1]: set(re.split(r",\s*", m[2].strip()))
        for m in re.finditer(r"'Taxed\.(\w+)' depends on axioms: \[([^\]]*)\]", out)}
if code or set(used) != set(THEOREMS) or any(not a <= STANDARD for a in used.values()):
    sys.exit(out + "\na proof is incomplete or uses a non-standard axiom")
print(f"built; {', '.join(THEOREMS)}: no gaps, standard axioms only")

with tempfile.TemporaryDirectory() as tmp:
    f = Path(tmp) / "Eval.lean"
    f.write_text(EVAL)
    code, out = lake("env", "lean", "--run", str(f))
    rows = [tuple(map(int, line.split())) for line in out.splitlines()] if not code else []
    bad = [r for r in rows if tadd(r[1], r[2], r[0]) != r[3]]
    if len(rows) != 8 * 150 * 150 + 4 or bad:
        sys.exit(f"Lean's addition disagrees with taxed.py, or did not run: {bad[:3]} {out[:300]}")
    print(f"Lean's addition agrees with taxed.py on {len(rows)} sums in 8 bases")

    for name, true, false in FALSE:
        if src.count(true) != 1:
            sys.exit(f"'{true}' should occur exactly once in LowerBound.lean")
        f = Path(tmp) / "Bad.lean"
        f.write_text(src.replace(true, false))
        code, out = lake("env", "lean", str(f))
        if not code or "error" not in out:
            sys.exit(f"Lean accepted a false statement: {name}")
        print(f"false statement rejected: {name}")
print("Lean proofs: confirmed")
