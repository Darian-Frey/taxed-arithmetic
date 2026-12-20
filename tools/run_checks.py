#!/usr/bin/env python3
"""Run the project's checks in parallel and print a one-line result for each.

Usage: python3 tools/run_checks.py [quick|full]

  quick (default, about 35 s): every proof's checker, the author's and the reviewers', plus
        smoke tests; leaves out the five below and runs chain.py only to 10^7.
  full  (about 6 minutes): everything, including tools/lean_check.py (needs Lean),
        review/recompute_compare.py (needs gcc),
        review/compare.py 300 (about 200 s), review/check_prop8.py (about 95 s) and
        tools/chain.py 1e9 (about 65 s).

A check passes if it exits with 0 and its output contains the text it must print (the value
a proof depends on, such as 384/115). Checks that write files run first, one at a time, so
that no other check reads a half-written file. Exit status is 0 only if every check passes.
The quick tier needs only Python 3 and numpy; scipy, Rust and Lean are not needed (the search tools are not run).
"""
import os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (command, regex its output must contain or None, tier, writes files)
CHECKS = [
    ("tools/lower_bound.py", r"6800 ones.*total 22667 > 10n/3\. Certificate holds", "quick", True),
    ("tools/check_window.py", r"unreachable below 17: \[2, 4, 5, 10, 12\]", "quick", False),
    ("tools/verify_potential.py", r"= 64/19 ", "quick", False),
    ("tools/verify_potential_flag.py", r"= 384/115 ", "quick", False),
    ("tools/lambda_lower.py", r"lambda >= 3\.335279834", "quick", False),
    ("tools/primes_test.py", None, "quick", False),
    ("tools/chain.py 1e7", r"0\.3372554", "quick", False),
    ("tools/chain_density.py", r"C-026 refuted", "quick", False),
    ("tools/base_proof.py", r"592817 numbers in bases 3 to 20, all correct", "quick", False),
    ("tools/base_rules.py", r"base rules: confirmed", "quick", False),
    ("tools/base_dearest.py", r"Proposition 16: confirmed", "quick", False),
    ("tools/base3_bound.py", r"118381/59983, 81/41 and 17496/8863 confirmed", "quick", False),
    ("tools/dearest.py", r"just below the other maximum: confirmed", "quick", False),
    ("tools/check_bounds.py", r"all quoted bounds safe", "quick", False),
    ("tools/chain_series.py", r"confirmed for L < 1200", "quick", False),
    ("tools/calculator_check.py", r"calculator: (confirmed|skipped, Node not found)", "quick", False),
    ("tools/spectrum.py", r"\(2n - 3\)!! for n <= 8: confirmed", "quick", False),
    ("review/brute.py", None, "quick", False),
    ("review/check_prop5.py", r"3\.33490 <= best: True", "quick", False),
    ("review/check_prop7.py", r"all steps OK", "quick", False),
    ("review/check_cor9.py", r", 0 mismatches", "quick", False),
    ("review/check_prop10.py", r"ALL CHECKS PASS", "quick", False),
    ("review/check_prop11.py", r"VERDICT: PASS", "quick", False),
    ("review/check_prop12.py", r"VERDICT: PASS", "quick", False),
    ("review/check_prop13.py", r"VERDICT: PASS", "quick", False),
    ("review/check_prop14.py", r"VERDICT: PASS", "quick", False),
    ("review/check_prop15.py", r"VERDICT: PASS", "quick", False),
    ("review/check_prop16.py", r"VERDICT: PASS", "quick", False),
    ("review/check_prop17.py", r"VERDICT: PASS", "quick", False),
    ("review/check_note.py quick", r"ALL OK", "quick", False),
    ("tools/lean_check.py", r"Lean proofs: confirmed", "full", False),
    ("review/check_prop8.py", r"violations 0,", "full", False),
    ("review/compare.py 300 data/results.csv", r"mismatches 0", "full", False),
    ("review/recompute_compare.py --run 30000", r"compared n = 1 to 30000.*mismatches 0 ", "full", False),
    ("tools/chain.py 1e9", r"0\.3372549", "full", False),
]


def run(check):
    cmd, pattern, _, _ = check
    t0 = time.time()
    p = subprocess.run([sys.executable] + cmd.split(), cwd=ROOT, capture_output=True, text=True)
    out = p.stdout + p.stderr
    ok = p.returncode == 0 and (pattern is None or re.search(pattern, out) is not None)
    why = "" if ok else (f"exit {p.returncode}" if p.returncode else f"missing /{pattern}/")
    return cmd, ok, time.time() - t0, why, out


def report(res):
    cmd, ok, dt, why, out = res
    print(f"  {'ok  ' if ok else 'FAIL'} {dt:6.1f} s  {cmd}{'   (' + why + ')' if why else ''}", flush=True)
    if not ok:
        for line in out.strip().splitlines()[-5:]:
            print(f"         | {line}")
    return ok


if __name__ == "__main__":
    tier = sys.argv[1] if len(sys.argv) > 1 else "quick"
    if tier not in ("quick", "full"):
        sys.exit(__doc__)
    if tier == "full":   # the full tier replaces the 10^7 smoke test of chain.py by the 10^9 run
        chosen = [c for c in CHECKS if c[0] != "tools/chain.py 1e7"]
    else:
        chosen = [c for c in CHECKS if c[2] == "quick"]
    t0 = time.time()
    print(f"{tier}: {len(chosen)} checks on {os.cpu_count()} cores")
    results = [report(run(c)) for c in chosen if c[3]]          # writers first, one at a time
    rest = sorted((c for c in chosen if not c[3]), key=lambda c: c[2] != "full")   # start slow ones first
    with ThreadPoolExecutor(max_workers=os.cpu_count()) as ex:
        for fut in [ex.submit(run, c) for c in rest]:
            results.append(report(fut.result()))
    n_fail = results.count(False)
    print(f"{'ALL PASS' if not n_fail else f'{n_fail} FAILED'}: {len(results)} checks in {time.time() - t0:.0f} s")
    sys.exit(1 if n_fail else 0)
