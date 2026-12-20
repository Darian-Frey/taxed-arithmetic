#!/usr/bin/env python3
"""Check that quoted decimals of proved constants are rounded the safe way (AV-012, IMP-011).

Usage: python3 tools/check_bounds.py [-v]        (about 7 s)

Every constant is recomputed exactly from its certificate, recursion or data file. Then, in the
Markdown documents, the note and the output of the scripts that print bounds:

1. Relations. Every "x < y", "x = y" and so on between things the script can evaluate (decimals,
   fractions, lambda, D, D_odd, D_odd/D) must be true. lambda is known only to lie between its two
   proved bounds, so "x <= lambda" needs x <= the lower bound and "lambda <= y" needs y >= the
   upper one. "=" before a decimal needs its digits to be a truncation of the true value, and
   the decimal to be marked with an ellipsis unless it is exact.
2. Bare decimals. A decimal that looks like a bound of lambda rounded the unsafe way fails
   wherever it stands, unless it is marked "…" or introduced by "about", "near" and the like.
3. Small sizes such as 2.33 x 10^-10 (a gap, an interval width), in the direction of the words
   before them: "within", "below" need an upper bound, "larger by" a lower one.
4. Key figures quoted from the data, each against data/ or CLAIMS.md. A pattern that is no longer
   found fails too, so that the list cannot go stale unnoticed.

Text inside double quotes is skipped: it is how the documents cite past mistakes. Other deliberate
exceptions are in ALLOWED, with reasons; one that is no longer needed is an error.
The self-test first plants each kind of past mistake and requires every one to be caught.
What this cannot see: bounds stated only in words or as powers of 2, and figures not listed here.
"""
import csv
import json
import re
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERBOSE = "-v" in sys.argv[1:]
ALLOWED = [  # (file, text just around the number, reason)
    ("ATTACK_VECTORS.md", "printed as 3.335279835", "history of AV-012"),
    ("THEOREMS.md", "printed as 3.335279835", "history, fifth review"),
    ("CHANGELOG.md", "(3.33528 → 3.3352798", "history, fifth review"),
    ("THEOREMS.md", "rounded down to 3.36842", "history, fourth review"),
    ("THEOREMS.md", "rounded up to 3.33528", "history, fifth review"),
    ("THEOREMS.md", "at least 3.3352798 and below 3.33528", "a true statement about one ratio, not about λ"),
    ("THEOREMS.md", "not 2.3 × 10^-10", "history, seventh review"),
    ("THEOREMS.md", "two unsafe roundings (width 6.2", "history, eighth review"),
]
SCRIPTS = ["verify_potential.py", "verify_potential_flag.py", "lambda_lower.py", "chain_density.py"]


# ---------- exact constants ----------
def s(x):
    return bin(x).count("1")


def lambda_lower():
    c = json.loads((ROOT / "data/certificate_lambda_lower.json").read_text())
    split, val = {int(k): v for k, v in c["splits"].items()}, {1: 1}
    for m in sorted(split):
        a, b = val[split[m]], val[m - split[m]]
        val[m] = a + b + s(a) + s(b) - s(a + b)
    v = val[c["n"]]
    for _ in range(c["J"]):
        v = 2 * v + s(v)
    return F(v, 2 ** c["J"] * c["n"])


def density(odd, M=400):
    """Interval for D or D_odd: the recursion of Proposition 13(a), the tail bound of Proposition 11."""
    delta, T = [], 0
    for L in range(M):
        a = 1 if L == 0 or not odd else L & 1
        delta.append(a + T - sum(delta[i] for i in range(L.bit_length()) if L >> i & 1))
        T += delta[-1]
    tail = F(M + 1, 2 ** (M - 1))
    return F(T, 2 ** M) - tail, F(T, 2 ** M) + tail


LO = lambda_lower()
HI = F(json.loads((ROOT / "data/certificate_lambda_upper_flag.json").read_text())["bound"])
OLD_HI = F(json.loads((ROOT / "data/certificate_lambda_upper.json").read_text())["bound"])
D, DO = density(False), density(True)
NAMED = {"λ": (LO, HI), "D": D, "D_odd": DO, "D_odd/D": (DO[0] / D[1], DO[1] / D[0])}
SMALL = {"D − 86/255": (D[0] - F(86, 255), D[1] - F(86, 255)),
         "D_odd − 7/30": (DO[0] - F(7, 30), DO[1] - F(7, 30)),
         "width of the interval for D": (D[1] - D[0],) * 2}



def chain_count(x, M=64):
    """N(x), the number of chain terms <= x, without running the chain (Lemmas 11.2 and 13.1)."""
    delta, T = [], 0
    for L in range(M):
        delta.append(1 + T - sum(delta[i] for i in range(L.bit_length()) if L >> i & 1))
        T += delta[-1]

    def last(start, u):
        """largest term <= u on the chain from start, or None"""
        if start > u:
            return None
        if u == 0 or u & (u + 1) == 0:
            return u
        L = u.bit_length() - 1
        r = last(L if start < 2 ** L else start - 2 ** L, u - 2 ** L)
        return 2 ** L + r if r is not None else 2 ** L - 1 if start < 2 ** L else None

    t = last(1, x)
    return sum(delta[i] for i in range(t.bit_length()) if t >> i & 1)


# ---------- reading the text ----------
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
TEX = [(r"\\mathrm\{odd\}", "odd"), (r"D_\{odd\}", "D_odd"), (r"\\[td]?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2"),
       (r"\\frac(\d)(\d)", r"\1/\2"), (r"\\lambda\b", "λ"), (r"\\le\b|\\leq\b", "≤"), (r"\\ge\b|\\geq\b", "≥"),
       (r"\\ne\b|\\neq\b", "≠"), (r"\\[lc]?dots\b", "…"), (r"\\times\b", "×"), (r"\\approx\b", "≈"), (r"\{,\}", ","),
       (r"\^\{([^{}]*)\}", r"^\1"), (r"[$&]|\\,|\;|\\quad|\\qquad", " ")]
DEC = r"\d+\.\d+"
TERM = rf"{DEC}…?|\d[\d,]*\d/\d[\d,]*\d|\d+/\d+|λ|D_odd/D|D_odd|D|\d+"
PAIR = re.compile(rf"(?<![\w.,/^])({TERM})(?![\w.(/^])\s*(<=|>=|[<>≤≥=≠])\s*(?=({TERM})(?![\w(/^]|\.\d))")
ABOUT = re.compile(r"(about|around|roughly|close to|near|near to|nearly|approximately|≈|~)\s*$")


def normalise(text, tex=False):
    if tex:
        text = re.sub(r"(?m)(?<!\\)%.*$", "", text)
        for a, b in TEX:
            text = re.sub(a, b, text)
    text = re.sub(r"10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)", lambda m: "10^" + m[1].translate(SUP), text)
    text = text.replace("lambda", "λ").replace("...", "…").replace("\u2212", "-")
    return re.sub(r"(\d) …", r"\1…", text)


def value(term):
    """(low, high, number of decimals or None, marked with an ellipsis)"""
    if term in NAMED:
        return (*NAMED[term], None, False)
    marked, t = term.endswith("…"), term.rstrip("…").replace(",", "")
    v = F(t)
    if "." in t:
        k = len(t.split(".")[1])
        return (v, v + F(1, 10 ** k), k, True) if marked else (v, v, k, False)
    return v, v, None, False


def relation(x, rel, y):
    """None if the relation is proved, else what is wrong."""
    rel = {"<=": "≤", ">=": "≥"}.get(rel, rel)
    if rel in ">≥":
        x, y, rel = y, x, {">": "<", "≥": "≤"}[rel]
    (a, b, kx, mx), (c, d, ky, my) = value(x), value(y)
    if rel in "<≤" and "λ" in (x, y) and (mx or my):     # "3.33527983… ≤ λ" names the bound itself
        u, v, bound = (a, b, LO) if mx else (c, d, HI)
        if u <= bound < v:
            return None
    if rel == "≤":
        return None if b <= c or x == y else f"{x} ≤ {y} is not proved"
    if rel == "<":
        # a marked decimal is a half-open range, so touching ends are still strict
        return None if b < c or (b == c and mx) else f"{x} < {y} is not proved"
    if rel == "≠":
        return None if b < c or d < a else f"{x} ≠ {y} is not proved"
    if kx is None and ky is None:                        # no decimal: only exact numbers are judged
        return None if "λ" in (x, y) or a <= d and c <= b else f"{x} = {y} is false"
    if a == b == c == d:
        return None
    if not (mx or my):
        return f"{x} = {y}: a rounded decimal must be marked …"
    (lo, hi), (u, v) = ((a, b), (c, d)) if mx else ((c, d), (a, b))
    return None if lo <= u and v <= hi else f"{x} = {y}: the digits are not a truncation"


def scan(name, text):
    """All (line, message, excerpt) problems in a normalised text, and the number of facts checked."""
    bad, checked = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        line = re.sub(r'"[^"]*"|“[^”]*”|``.*?\'\'', lambda m: " " * len(m[0]), line)

        def report(pos, msg):
            bad.append((n, msg, line[max(0, pos - 40):pos + 50].strip()))

        for m in PAIR.finditer(line):
            before, after = line[:m.start()], line[m.end(3):]
            if re.search(r"[-+×·*/^|]\s*$", before) or re.match(r"\s*[-+×·*^]\s*[\w(Σ\\]", after):
                continue                                 # part of a longer expression
            if not ({m[1], m[3]} & NAMED.keys() or "." in m[1] + m[3]):
                continue                                 # whole numbers and fractions only
            if any(re.fullmatch(r"0\.[01]{8,}…?", g) for g in (m[1], m[3])):
                continue                                 # binary digits
            checked += 1
            msg = relation(*m.groups())
            if msg:
                report(m.start(), msg)
        for m in re.finditer(rf"(?<![\w.,/^])({DEC})(…?)(?!\d)(\s*×\s*10\^(-?\d+))?", line):
            q, k, before = F(m[1]), len(m[1].split(".")[1]), line[:m.start()]
            if m[3]:
                e = F(10) ** int(m[4])
                for label, (a, b) in SMALL.items():
                    if not abs(q * e - a) <= 10 * e * F(1, 10 ** k) or a / e >= 10 or a / e < 1:
                        continue
                    checked += 1
                    lo, hi = q * e, (q + F(1, 10 ** k)) * e
                    if ABOUT.search(before):
                        pass
                    elif m[2]:
                        if not lo <= a <= b <= hi:
                            report(m.start(), f"not a truncation of {label}")
                    elif re.search(r"(within|below|under|less than|at most|<|≤)\s*$", before):
                        if lo < b:
                            report(m.start(), f"below the true {label}")
                    elif re.search(r"(larger by|more than|at least|exceeds? \S+ by|>|≥)\s*$", before):
                        if lo > a:
                            report(m.start(), f"above the true {label}")
                    else:
                        report(m.start(), f"{label} quoted with neither … nor a direction")
                continue
            if m[2] or ABOUT.search(before) or k < 3:
                continue
            for label, c, unsafe in (("the lower bound of λ", LO, q > LO), ("384/115", HI, q < HI),
                                     ("64/19", OLD_HI, q < OLD_HI)):
                if abs(q - c) < F(1, 10 ** k):
                    checked += 1
                    if unsafe:
                        report(m.start(), f"{m[1]} is {label} rounded the unsafe way")
    return sorted(set(bad)), checked


# ---------- self-test: every past mistake, planted ----------
MUST_FAIL = [
    "so λ ≤ 3.36842 by Proposition 8", "64/19 < 3.36842", "3.33528 ≤ λ", "λ in [3.33528, 3.3392]",
    "lambda >= 3.335279835", "from 3.3684 to 3.3391.", "the cap drops to 3.3391 here", "λ < 3.33913", "λ = 3.3353…",
    "the gap is 2.33 × 10⁻¹⁰.", "larger by 2.33 × 10⁻¹⁰", "within 2.32 × 10⁻¹⁰", "intervals of width 6.2 × 10⁻¹¹⁸",
    "width below 6.2 × 10⁻¹¹⁸", "D = 0.3372550…", "D = 0.3372549", "D = 86/255", "D ≤ 86/255", "64/19 = 3.36843…",
    "384/115 = 3.33913", "D_odd/D = 119/172", "λ > 3.3353", "λ ≥ 3.33528…", "λ ≤ 3.33912…", "D_odd = 0.2333333334…"]
MUST_PASS = [
    "3.3352798 ≤ λ ≤ 384/115 < 3.33914", "64/19 = 3.36842…", "λ < 3.36843", "λ > 10/3", "λ ≥ 3.33527983…", "λ ≤ 3.33913…", "λ is about 3.3353",
    "D = 0.33725490219361…", "D ≠ 86/255", "within 2.33 × 10⁻¹⁰", "larger by 2.328… × 10⁻¹⁰",
    "below 6.3 × 10⁻¹¹⁸", "D_odd/D = 0.6918604646…", "D = 86/255 + 1/(2^32 − 1)", "λ ≤ 1 + A + h(1) = 64/19",
    'it once said "λ ≤ 3.36842"']
for text in MUST_FAIL:
    if not scan("", normalise(text))[0]:
        sys.exit(f"SELF-TEST FAILED: not caught: {text}")
for text in MUST_PASS:
    if scan("", normalise(text))[0]:
        sys.exit(f"SELF-TEST FAILED: false alarm: {text}: {scan('', normalise(text))[0]}")
tex = normalise(r"$3.33528 \le \lambda \le \tfrac{384}{115} < 3.33913$, $2.32 \times 10^{-10}$", tex=True)
if len({m for _, m, _ in scan("", tex)[0]}) < 3:
    sys.exit("SELF-TEST FAILED: LaTeX")
print(f"self-test: {len(MUST_FAIL) + 1} planted errors caught, {len(MUST_PASS)} correct statements passed")

# ---------- documents and script output ----------
texts = {p.name: normalise(p.read_text()) for p in sorted(ROOT.glob("*.md"))}
texts["note/taxed.tex"] = normalise((ROOT / "note/taxed.tex").read_text(), tex=True)
for p in sorted((ROOT / "docs").glob("*.html")):           # the web pages (F-012), tags removed
    texts[f"docs/{p.name}"] = normalise(re.sub(r"<[^>]+>", " ", p.read_text()).replace("&lt;", "<"))
for f in SCRIPTS:
    r = subprocess.run([sys.executable, str(ROOT / "tools" / f)], capture_output=True, text=True, cwd=ROOT)
    if r.returncode:
        sys.exit(f"FAIL: tools/{f} exited with {r.returncode}")
    texts[f"output of tools/{f}"] = normalise(r.stdout)
failures, total, used = [], 0, set()
for name, text in texts.items():
    bad, checked = scan(name, text)
    total += checked
    if VERBOSE:
        print(f"  {name}: {checked} checked")
    for n, msg, excerpt in bad:
        ok = [i for i, (f, t, _) in enumerate(ALLOWED) if f == name and t in excerpt]
        used.update(ok)
        if not ok:
            failures.append(f"{name}:{n}: {msg}\n      … {excerpt} …")
failures += [f"ALLOWED entry no longer needed: {ALLOWED[i]}" for i in range(len(ALLOWED)) if i not in used]

# ---------- key figures against the data ----------
rows = {int(r["n"]): r for r in csv.DictReader(open(ROOT / "data/results.csv"))}
M = {n: int(r["max"]) for n, r in rows.items()}
holes = {n: r["holes"].split() for n, r in rows.items() if r["holes"]}
records, deepest = [], 0
for n in sorted(holes):
    depth = M[n] - min(map(int, holes[n]))
    if depth > deepest:
        deepest = depth
    if depth == deepest >= 5 and depth > max([4] + [d for _, d in records]):   # C-027 lists them from 5
        records.append((n, depth))
status = re.findall(r"^\*\*Status:\*\* (\w+)", texts["CLAIMS.md"], re.M)
num = lambda x: f"{x:,}"
FIGURES = [  # (what, file, pattern, expected groups)
    ("number of claims by status", "CLAUDE.md", r"(\d+) claims: (\d+) Supported, (\d+) Proposed, (\d+) Refuted",
     [str(len(status))] + [str(status.count(w)) for w in ("Supported", "Proposed", "Refuted")]),
    ("first n with M(n) > 10n/3", "note/taxed.tex", r"for every\s+n < ([\d,]*\d)\s*, and\s+M\([\d,]+\) = ([\d,]*\d)",
     [num(next(n for n in sorted(M) if 3 * M[n] > 10 * n)), num(M[6800])]),
    ("384n/115 - M(n)", "THEOREMS.md", r"\(about (\d+), (\d+) and (\d+) at n = 8,000, 16,000 and 30,000\)",
     [str(round(HI * n - M[n])) for n in (8000, 16000, 30000)]),
    ("records of hole depth", "CLAIMS.md", r"rises ([\d, ]+) at n = ([\d, ]+) and ([\d,]+):",
     [", ".join(str(d) for _, d in records), ", ".join(num(n) for n, _ in records[:-1]), num(records[-1][0])]),
    ("values of n with holes", "CLAIMS.md", r"([\d,]+) values of n up to 30,000 have holes; the most in one S\(n\) is (\d+), at n = ([\d,]*\d)",
     [num(len(holes)), str(max(map(len, holes.values()))), num(max(holes, key=lambda n: len(holes[n])))]),
]
brute, x = 0, 1
while x <= 5000:
    brute, nxt = brute + 1, x + 1 + s(x ^ (x + 1)) - 1
    if any(chain_count(y) != brute for y in range(x, min(nxt, 5001))):
        sys.exit(f"SELF-TEST FAILED: chain_count near {x}")
    x = nxt
count = chain_count(10 ** 9)
places = next(k for k in range(1, 20) if count * 10 ** k // 10 ** 9 != 86 * 10 ** k // 255) - 1
word = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"][places]
FIGURES += [
    ("places of 86/255 matched at 10^9", "THEOREMS.md", r"the count matched that to (\w+) decimal places", [word]),
    ("places of 86/255 matched at 10^9", "CLAIMS.md", r"runs to 10\^9 matched to (\w+) decimal places", [word]),
    ("places of 86/255 matched at 10^9", "note/taxed.tex", r"to (\w+) decimal places, and the odd terms", [word]),
    ("N(10^9)", "BUGS.md", r"It is ([\d,]+), so the ratio", [num(count)]),
]
for n in (10, 100, 1000, 10000, 30000):
    FIGURES.append((f"table row n = {n}", "note/taxed.tex", rf"(?m)^{num(n)}\s+([\d,]+)\s+([\d,]+)\s+[\d.…]+\\\\",
                    [num(int(rows[n]["size"])), num(M[n])]))
for what, name, pattern, expected in FIGURES:
    found = re.findall(pattern, texts[name])
    if not found:
        failures.append(f"{name}: key figure not found, update its pattern: {what}")
    for g in found:
        if ([g] if isinstance(g, str) else list(g)) != expected:
            failures.append(f"{name}: {what}: text says {g}, the data say {expected}")

if failures:
    print("\n".join("  " + f for f in failures))
    sys.exit(f"{len(failures)} PROBLEMS")
print(f"all quoted bounds safe: {total} quotations in {len(texts)} texts, {len(FIGURES)} key figures")
