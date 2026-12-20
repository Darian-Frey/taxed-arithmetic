/* Taxed arithmetic: the calculations behind the calculator (F-012).
 *
 * a (+) b = a + b + (number of carries when a and b are added in base b by the column method).
 * Definitions as in SPEC.md. This file has no dependencies and runs both in the browser and
 * under Node, where tools/calculator_check.py compares it with tools/taxed.py.
 */
(function (root) {
  "use strict";

  /** Column-by-column addition of two BigInts in base B. Returns the digits of both numbers,
   *  of the sum, the carry into each column, and the number of carries. Digits are listed
   *  from the units column up. */
  function columns(a, c, B) {
    const base = BigInt(B);
    const da = [], dc = [], ds = [], into = [];
    let x = a, y = c, carry = 0n, count = 0;
    while (x > 0n || y > 0n || carry > 0n) {
      const p = x % base, q = y % base, t = p + q + carry;
      da.push(Number(p));
      dc.push(Number(q));
      into.push(Number(carry));
      ds.push(Number(t % base));
      carry = t >= base ? 1n : 0n;
      if (carry) count++;
      x /= base;
      y /= base;
    }
    if (da.length === 0) { da.push(0); dc.push(0); ds.push(0); into.push(0); }
    return { da, dc, ds, into, carries: count };
  }

  /** Taxed addition of BigInts, with the working. */
  function taxedAdd(a, c, B) {
    const w = columns(a, c, B);
    return { value: a + c + BigInt(w.carries), sum: a + c, tax: w.carries, work: w };
  }

  /** Number of carries for ordinary numbers (fast path for the set computations). */
  function carriesNum(a, c, B) {
    let carry = 0, n = 0;
    while (a > 0 || c > 0) {
      carry = (a % B) + (c % B) + carry >= B ? 1 : 0;
      n += carry;
      a = Math.floor(a / B);
      c = Math.floor(c / B);
    }
    return n;
  }

  function taxedNum(a, c, B) { return a + c + carriesNum(a, c, B); }

  /* ---------- Expressions: numbers, +, (+) or the ⊕ sign, and brackets ---------- */

  function tokenize(text) {
    const out = [];
    const s = text.replace(/⊕|\(\+\)/g, "+");
    let i = 0;
    while (i < s.length) {
      const ch = s[i];
      if (/\s/.test(ch)) { i++; continue; }
      if (/[0-9]/.test(ch)) {
        let j = i;
        while (j < s.length && /[0-9,_]/.test(s[j])) j++;
        out.push({ kind: "num", value: BigInt(s.slice(i, j).replace(/[,_]/g, "")) });
        i = j;
      } else if ("+()".includes(ch)) {
        out.push({ kind: ch });
        i++;
      } else {
        throw new Error(`I do not understand "${ch}". Use numbers, ⊕ (or +) and brackets.`);
      }
    }
    return out;
  }

  /** Parse into a tree {num} or {left, right}. A chain without brackets is read from the left,
   *  and that is reported, since the order matters. */
  function parse(text) {
    const toks = tokenize(text);
    let pos = 0, unbracketed = false;
    function primary() {
      const t = toks[pos];
      if (!t) throw new Error("The expression ends too early.");
      if (t.kind === "num") { pos++; return { num: t.value }; }
      if (t.kind === "(") {
        pos++;
        const e = expr();
        if (!toks[pos] || toks[pos].kind !== ")") throw new Error("A bracket is not closed.");
        pos++;
        return e;
      }
      throw new Error(`Expected a number or "(" at "${t.kind}".`);
    }
    function expr() {
      let left = primary(), terms = 1;
      while (toks[pos] && toks[pos].kind === "+") {
        pos++;
        left = { left, right: primary() };
        if (++terms > 2) unbracketed = true;
      }
      return left;
    }
    const tree = expr();
    if (pos < toks.length) throw new Error(`Unexpected "${toks[pos].kind}".`);
    if (tree.num !== undefined && toks.length === 0) throw new Error("Type an expression.");
    return { tree, unbracketed };
  }

  /** Evaluate a tree, innermost first, recording each step. */
  function evaluate(tree, B) {
    const steps = [];
    function go(t) {
      if (t.num !== undefined) return t.num;
      const a = go(t.left), c = go(t.right);
      const r = taxedAdd(a, c, B);
      steps.push({ a, c, tax: r.tax, value: r.value });
      return r.value;
    }
    return { value: go(tree), steps };
  }

  function show(t) {
    if (t.num !== undefined) return t.num.toString();
    const wrap = (u) => (u.num !== undefined ? show(u) : "(" + show(u) + ")");
    return wrap(t.left) + " ⊕ " + wrap(t.right);
  }

  /* ---------- Sums of n ones: S(n), with one way of reaching each total ---------- */

  /** Builds S(1..n) on demand, for one base. For each total it keeps the first split found,
   *  in the same order as taxed.py: the least i, then the least a, then the least c. */
  function OnesTable(B) {
    this.B = B;
    this.sets = [null, [1]];          // sets[n]: sorted totals
    this.how = [null, new Map([[1, null]])];
  }

  OnesTable.prototype.extendTo = function (n) {
    const B = this.B;
    for (let m = this.sets.length; m <= n; m++) {
      const how = new Map();
      for (let i = 1; i <= m >> 1; i++) {
        const A = this.sets[i], C = this.sets[m - i];
        for (const a of A) {
          for (const c of C) {
            const v = taxedNum(a, c, B);
            if (!how.has(v)) how.set(v, [i, a, c]);
          }
        }
      }
      this.sets.push(Array.from(how.keys()).sort((x, y) => x - y));
      this.how.push(how);
    }
  };

  OnesTable.prototype.set = function (n) { this.extendTo(n); return this.sets[n]; };

  /** A bracketing tree of n ones with total v, or null if v is not in S(n). */
  OnesTable.prototype.tree = function (n, v) {
    this.extendTo(n);
    if (!this.how[n].has(v)) return null;
    const w = this.how[n].get(v);
    if (w === null) return { ones: 1, value: 1 };
    const [i, a, c] = w;
    return { ones: n, value: v, left: this.tree(i, a), right: this.tree(n - i, c) };
  };

  /** The bracketing as a formula, with every 1 written out. */
  function formula(t) {
    if (!t.left) return "1";
    const wrap = (u) => (u.left ? "(" + formula(u) + ")" : "1");
    return wrap(t.left) + " ⊕ " + wrap(t.right);
  }

  /** Summary of a sorted set of totals: least, greatest, size and the missing values between. */
  function summary(set) {
    const holes = [];
    for (let k = 1; k < set.length; k++)
      for (let x = set[k - 1] + 1; x < set[k]; x++) holes.push(x);
    return { min: set[0], max: set[set.length - 1], size: set.length, holes };
  }

  /** The numbers that no bracketing of ones can make (THEOREMS.md Corollary 4, Proposition 15). */
  function unreachable(B) {
    if (B === 2) return [2, 4, 5, 10, 12];
    const out = [];
    for (let k = 1; k <= B; k++) out.push(k * B);
    out.push(B * B + 1);
    return out;
  }

  /* ---------- Sums of n ones from stored data (base 2, n up to 30,000) ---------- */

  /** Reads the text of sets-base2.txt: line n holds min, max and the holes of S(n). The sets
   *  come from the project's exhaustive computation (data/results.csv). */
  function StoredSets(text) {
    this.B = 2;
    this.min = [0]; this.max = [0]; this.holes = [null];
    for (const line of text.split("\n")) {
      if (!line || line[0] === "#") continue;
      const f = line.split(" ").map(Number);
      this.min.push(f[0]); this.max.push(f[1]);
      this.holes.push(f.length > 2 ? new Set(f.slice(2)) : null);
    }
    this.N = this.min.length - 1;
  }

  StoredSets.prototype.has = function (n, v) {
    return n >= 1 && n <= this.N && v >= this.min[n] && v <= this.max[n] &&
           !(this.holes[n] && this.holes[n].has(v));
  };

  StoredSets.prototype.set = function (n) {
    const out = [];
    for (let v = this.min[n]; v <= this.max[n]; v++) if (this.has(n, v)) out.push(v);
    return out;
  };

  /** The least n with v in S(n). The greatest total grows with n (M(n) (+) 1 > M(n)), so a
   *  binary search finds where to start; every total of n ones is at least n, so none past v. */
  StoredSets.prototype.fewest = function (v) {
    if (v > this.max[this.N]) return undefined;
    let lo = 1, hi = this.N;
    while (lo < hi) { const mid = (lo + hi) >> 1; if (this.max[mid] >= v) hi = mid; else lo = mid + 1; }
    for (let n = lo; n <= this.N && n <= v; n++) if (this.has(n, v)) return n;
    return null;
  };

  /** The same for a live table, up to its limit: null if no number of ones makes v (every
   *  total of n ones is at least n), undefined if the answer lies past the limit. */
  OnesTable.prototype.fewest = function (v, limit) {
    for (let n = 1; n <= limit; n++) {
      if (n > v) return null;
      if (this.set(n).includes(v)) return n;
    }
    return v < limit ? null : undefined;
  };

  const api = { columns, taxedAdd, carriesNum, taxedNum, parse, evaluate, show,
                OnesTable, StoredSets, formula, summary, unreachable };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.Taxed = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
