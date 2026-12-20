#!/usr/bin/env python3
"""Check the calculator's arithmetic (docs/core.js, F-012) against taxed.py and data/results.csv.

Runs core.js under Node and compares:
  1. a (+) b and its carries for 3,000 pairs, numbers up to 10^60, bases 2 to 16;
  2. bracketed expressions, against taxed.py's own evaluation;
  3. S(n) for n <= 150 in base 2 against results.csv;
  4. S(n) and the stored bracketing of every total, for n <= 36 in bases 2 to 6, against
     taxed.compute: the same split (i, a, b) for every total, so the page shows the same
     bracketing as `taxed.py show`; and every bracketing re-evaluated by taxed.evaluate;
  5. docs/sets-base2.txt against results.csv (it must be regenerated if the data change), and
     the fewest ones for every v <= 3,000 in base 2, from the stored sets and from a live table;
  6. the numbers no bracketing makes (proved: Corollary 4 and Proposition 15), against the
     live tables, for v <= 120 in bases 2 to 6.

Needs Node (https://nodejs.org). Without it the check says so and passes, so that the quick
tier still needs only Python.
"""
import csv, json, random, shutil, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import taxed                                          # noqa: E402
import calculator_data                                # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CORE = ROOT / "docs" / "core.js"

NODE_SCRIPT = r"""
const T = require(process.argv[1]);
const fs = require("fs");
const job = JSON.parse(fs.readFileSync(0, "utf8"));
const out = {};
out.add = job.pairs.map(([a, c, B]) => {
  const r = T.taxedAdd(BigInt(a), BigInt(c), B);
  const small = BigInt(a) < 2n ** 50n && BigInt(c) < 2n ** 50n;
  return [r.value.toString(), r.tax, small ? T.taxedNum(Number(a), Number(c), B) : null];
});
out.expr = job.exprs.map(([s, B]) => T.evaluate(T.parse(s).tree, B).value.toString());
const t2 = new T.OnesTable(2);
out.base2 = [];
for (let n = 1; n <= job.n2; n++) out.base2.push(T.summary(t2.set(n)));
out.small = {};
for (const B of job.bases) {
  const t = new T.OnesTable(B), rows = [];
  for (let n = 1; n <= job.nsmall; n++) {
    const how = {};
    for (const v of t.set(n)) {
      const w = t.how[n].get(v), tree = t.tree(n, v);
      how[v] = [w, T.formula(tree)];
    }
    rows.push(how);
  }
  out.small[B] = rows;
  const fewest = [];
  for (let v = 1; v <= job.vsmall; v++) fewest.push(t.fewest(v, job.vsmall));
  out["fewest" + B] = fewest;
  out["unreach" + B] = T.unreachable(B);
}
const st = new T.StoredSets(fs.readFileSync(job.stored, "utf8"));
out.storedN = st.N;
out.storedSample = job.sample.map((n) => T.summary(st.set(n)));
out.storedFewest = [];
for (let v = 1; v <= job.vfew; v++) out.storedFewest.push(st.fewest(v) ?? null);
out.liveFewest = [];
for (let v = 1; v <= job.vfew; v++) {
  const f = t2.fewest(v, job.n2);
  out.liveFewest.push(f === undefined ? "beyond" : f);
}
process.stdout.write(JSON.stringify(out));
"""


def main():
    node = shutil.which("node")
    if not node:
        print("calculator: skipped, Node not found")
        return
    rnd = random.Random(12)
    pairs = []
    for _ in range(3000):
        B = rnd.randint(2, 16)
        size = rnd.choice([10, 1000, 2**50, 10**20, 10**60])
        pairs.append([str(rnd.randrange(size)), str(rnd.randrange(size)), B])
    pairs += [["1", "1", 2], ["0", "0", 2], ["0", "5", 3], ["255", "1", 2], ["2", "2", 3]]

    def rand_expr(depth):
        if depth == 0 or rnd.random() < 0.3:
            return str(rnd.randint(0, 40))
        return f"({rand_expr(depth - 1)} {rnd.choice(['+', '⊕', '(+)'])} {rand_expr(depth - 1)})"
    exprs = [[rand_expr(4), rnd.randint(2, 7)] for _ in range(300)]
    exprs += [["(1 + 2) + 3", 2], ["1 ⊕ (2 ⊕ 3)", 2], ["1 + 1 + 1 + 1", 2], ["1,000 + 24", 10]]

    rows = list(csv.DictReader(open(ROOT / "data" / "results.csv")))
    N2, NSMALL, VSMALL, VFEW = 150, 36, 120, 3000
    BASES = [2, 3, 4, 5, 6]
    sample = [1, 2, 3, 7, 88, 151, 583, 1000, 12345, 29999, 30000]
    job = dict(pairs=pairs, exprs=exprs, n2=N2, nsmall=NSMALL, vsmall=VSMALL, vfew=VFEW,
               bases=BASES, sample=sample, stored=str(ROOT / "docs" / "sets-base2.txt"))
    r = subprocess.run([node, "-e", NODE_SCRIPT, str(CORE)], input=json.dumps(job),
                       capture_output=True, text=True, timeout=600)
    if r.returncode:
        sys.exit("Node failed:\n" + r.stderr)
    out = json.loads(r.stdout)
    bad = []

    # 1. two numbers
    for (a, c, B), (v, tax, fast) in zip(pairs, out["add"]):
        a, c = int(a), int(c)
        if int(v) != taxed.tadd(a, c, B) or tax != taxed.carries(a, c, B) or \
           (fast is not None and fast != taxed.tadd(a, c, B)):
            bad.append(f"add {a} {c} base {B}")
    print(f"two numbers: {len(pairs)} pairs compared")

    # 2. expressions, evaluated here by a separate parser
    def py_eval(s, B):
        s = s.replace("⊕", "+").replace("(+)", "+").replace(",", "")
        toks, i = [], 0
        while i < len(s):
            if s[i].isdigit():
                j = i
                while j < len(s) and s[j].isdigit():
                    j += 1
                toks.append(int(s[i:j])); i = j
            elif s[i] in "+()":
                toks.append(s[i]); i += 1
            else:
                i += 1
        pos = 0
        def prim():
            nonlocal pos
            t = toks[pos]; pos += 1
            if t == "(":
                v = ex(); pos += 1
                return v
            return t
        def ex():
            nonlocal pos
            v = prim()
            while pos < len(toks) and toks[pos] == "+":
                pos += 1
                v = taxed.tadd(v, prim(), B)
            return v
        return ex()
    for (s, B), v in zip(exprs, out["expr"]):
        if int(v) != py_eval(s, B):
            bad.append(f"expression {s} base {B}")
    print(f"expressions: {len(exprs)} compared")

    # 3. S(n), base 2, against results.csv
    for n, s in enumerate(out["base2"], 1):
        row = rows[n - 1]
        if [s["min"], s["max"], s["size"], s["holes"]] != \
           [int(row["min"]), int(row["max"]), int(row["size"]), [int(x) for x in row["holes"].split()]]:
            bad.append(f"S({n}) base 2")
    print(f"S(n) in base 2: n <= {N2} compared with results.csv")

    # 4. sets and bracketings, small n, bases 2 to 6
    trees = 0
    for B in BASES:
        S, W = taxed.compute(NSMALL, base=B)
        for n in range(1, NSMALL + 1):
            how = out["small"][str(B)][n - 1]
            if sorted(int(v) for v in how) != [int(x) for x in S[n]]:
                bad.append(f"S({n}) base {B}")
                continue
            for v, (w, form) in how.items():
                v = int(v)
                if n > 1 and tuple(w) != W[n][v]:
                    bad.append(f"split of {v} in S({n}) base {B}: {w} vs {W[n][v]}")
                expr = form.replace(" ⊕ ", "")
                # formula "(1 ⊕ 1) ⊕ 1" -> "((11)1)" for taxed.evaluate
                expr = "(" + expr + ")" if n > 1 else "1"
                if expr.count("1") != n or taxed.evaluate(expr, B) != v:
                    bad.append(f"bracketing of {v} in S({n}) base {B}")
                trees += 1
    print(f"bracketings: {trees} in bases 2 to 6, n <= {NSMALL}, same split as taxed.py, all re-evaluated")

    # 5. stored sets and the fewest ones
    if (ROOT / "docs" / "sets-base2.txt").read_text() != calculator_data.text():
        bad.append("docs/sets-base2.txt is out of date: run tools/calculator_data.py")
    if out["storedN"] != len(rows):
        bad.append("stored sets: wrong number of rows")
    for n, s in zip(sample, out["storedSample"]):
        row = rows[n - 1]
        if [s["min"], s["max"], s["size"], s["holes"]] != \
           [int(row["min"]), int(row["max"]), int(row["size"]), [int(x) for x in row["holes"].split()]]:
            bad.append(f"stored S({n})")
    first = {}
    for row in rows:
        n, lo, hi = int(row["n"]), int(row["min"]), int(row["max"])
        holes = {int(x) for x in row["holes"].split()}
        for v in range(lo, min(hi, VFEW) + 1):
            if v not in holes:
                first.setdefault(v, n)
        if lo > VFEW:
            break
    for v in range(1, VFEW + 1):
        want = first.get(v)
        if out["storedFewest"][v - 1] != want:
            bad.append(f"fewest ones for {v} (stored)")
        live = out["liveFewest"][v - 1]
        if live != (want if want is not None and want <= N2 else ("beyond" if want else None)):
            bad.append(f"fewest ones for {v} (live): {live} vs {want}")
    print(f"fewest ones: every v <= {VFEW}, stored and live, compared with results.csv")

    # 6. unreachable numbers: the proved lists against the live tables
    for B in BASES:
        never = [v for v in range(1, VSMALL + 1) if out["fewest" + str(B)][v - 1] is None]
        listed = [x for x in out["unreach" + str(B)] if x <= VSMALL]
        if never != listed:
            bad.append(f"unreachable in base {B}: {never} vs {listed}")
    print(f"unreachable numbers: bases 2 to 6, v <= {VSMALL}, as proved")

    if bad:
        print(f"{len(bad)} mismatches, first: " + "; ".join(bad[:5]))
        sys.exit(1)
    print("calculator: confirmed")


if __name__ == "__main__":
    main()
