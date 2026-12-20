/* The calculator page (F-012). The arithmetic is in core.js; this file only draws. */
(function () {
  "use strict";
  const T = window.Taxed;
  const $ = (id) => document.getElementById(id);
  const fmt = (x) => BigInt(x).toLocaleString("en-GB");

  /* Live limits: S(n) is built in the browser up to this n. Base 2 grows fastest. */
  const LIVE = (B) => (B === 2 ? 150 : B === 3 ? 300 : 400);
  const DRAW = 64;                 // draw the tree for at most this many ones

  const tables = {};
  let stored = null, storedLoading = null;
  let B = 2;

  function table() { return tables[B] || (tables[B] = new T.OnesTable(B)); }

  function loadStored() {
    if (!storedLoading) {
      storedLoading = fetch("sets-base2.txt")
        .then((r) => { if (!r.ok) throw new Error(r.status); return r.text(); })
        .then((t) => (stored = new T.StoredSets(t)));
    }
    return storedLoading;
  }

  function el(tag, attrs, ...kids) {
    const e = document.createElement(tag);
    for (const k in attrs || {}) {
      if (k === "class") e.className = attrs[k];
      else if (k.startsWith("on")) e.addEventListener(k.slice(2), attrs[k]);
      else e.setAttribute(k, attrs[k]);
    }
    for (const c of kids) e.append(c instanceof Node ? c : document.createTextNode(String(c)));
    return e;
  }

  function digitChar(d) { return d < 10 ? String(d) : String.fromCharCode(55 + d); }
  function inBase(x, B) { return x.toString(B).toUpperCase(); }
  function baseName(B) { return B === 2 ? "binary" : B === 10 ? "base 10" : "base " + B; }

  function readBig(text) {
    const s = text.replace(/[\s,_]/g, "");
    if (!/^[0-9]+$/.test(s)) throw new Error("Type a whole number, such as 11.");
    return BigInt(s);
  }

  /* ---------- Base selector ---------- */

  function initBase() {
    const sel = $("base");
    for (let b = 2; b <= 16; b++) sel.append(el("option", { value: b }, b));
    sel.value = "2";
    sel.addEventListener("change", () => { B = Number(sel.value); refreshAll(); });
  }

  function baseNote() {
    $("base-note").textContent = B === 2
      ? `Base 2 is the operation of the note; other bases are in its Section 6. Sets of ones are built here up to n = ${LIVE(2)} and read from stored data up to 30,000.`
      : `Carries are now counted in base ${B}, so 1 ⊕ 1 = 2, since 1 + 1 makes no carry. Sets of ones are built here up to n = ${LIVE(B)}.`;
  }

  /* ---------- Section 2: two numbers ---------- */

  function columnTable(r) {
    const w = r.work, n = w.ds.length;
    const cell = (s, cls) => el("td", cls ? { class: cls } : {}, s);
    const tr = (cls, label, cells) => {
      const row = el("tr", cls ? { class: cls } : {}, el("td", { class: "label" }, label));
      cells.forEach((c) => row.append(c));
      return row;
    };
    const idx = [...Array(n).keys()].reverse();      // highest column first
    const topA = Math.max(...w.da.map((d, i) => (d ? i : 0)));
    const topC = Math.max(...w.dc.map((d, i) => (d ? i : 0)));
    const digit = (arr, top, i) => (i <= top ? digitChar(arr[i]) : "");
    const rows = [
      tr("carry", "carries", idx.map((i) => cell(w.into[i] ? "1" : "", w.into[i] ? "carried" : ""))),
      tr("", "", idx.map((i) => cell(digit(w.da, topA, i)))),
      tr("", "+", idx.map((i) => cell(digit(w.dc, topC, i)))),
      tr("sum", "", idx.map((i) => cell(digitChar(w.ds[i]), w.into[i] ? "carried" : ""))),
    ];
    return el("div", { class: "columns" }, el("table", {}, ...rows));
  }

  function renderAdd() {
    const out = $("add-out");
    out.replaceChildren();
    let a, c;
    try { a = readBig($("add-a").value); c = readBig($("add-b").value); }
    catch (e) { out.append(el("p", { class: "error" }, e.message)); return; }
    const r = T.taxedAdd(a, c, B);
    out.append(el("p", {}, `In ${baseName(B)}, ${fmt(a)} is ${inBase(a, B)} and ${fmt(c)} is ${inBase(c, B)}.`));
    if (r.work.ds.length <= 400) out.append(columnTable(r));
    else out.append(el("p", { class: "small" }, `The numbers have ${r.work.ds.length} digits, too many to show the columns.`));
    const carries = r.tax === 1 ? "1 carry" : `${r.tax} carries`;
    out.append(el("p", {},
      `${fmt(a)} + ${fmt(c)} = ${fmt(r.sum)}, with `, el("span", { class: "tax" }, carries),
      ", so ", el("b", {}, `${fmt(a)} ⊕ ${fmt(c)} = ${fmt(r.sum)} + ${r.tax} = ${fmt(r.value)}`), "."));
  }

  /* ---------- Section 3: brackets ---------- */

  function renderExpr() {
    const out = $("expr-out");
    out.replaceChildren();
    const text = $("expr").value;
    if (!text.trim()) return;
    let p;
    try { p = T.parse(text); } catch (e) { out.append(el("p", { class: "error" }, e.message)); return; }
    const r = T.evaluate(p.tree, B);
    if (p.unbracketed)
      out.append(el("p", { class: "small" }, "Without brackets the sum is read from the left: " + T.show(p.tree) + "."));
    if (r.steps.length === 0) { out.append(el("p", {}, `That is just the number ${fmt(r.value)}.`)); return; }
    const ol = el("ol", { class: "steps" });
    for (const s of r.steps.slice(0, 200)) {
      ol.append(el("li", {}, `${fmt(s.a)} ⊕ ${fmt(s.c)} = ${fmt(s.a + s.c)} + `,
        el("span", { class: "tax" }, String(s.tax)), ` = ${fmt(s.value)}`));
    }
    if (r.steps.length > 200) ol.append(el("li", {}, `… and ${r.steps.length - 200} more steps`));
    out.append(el("p", {}, "Innermost brackets first:"), ol,
      el("p", {}, el("b", {}, `${T.show(p.tree)} = ${fmt(r.value)}`)));
    const other = regroup(p.tree);
    if (other) {
      const v = T.evaluate(other, B).value;
      out.append(el("p", {}, `With the other brackets, ${T.show(other)} = ${fmt(v)}`,
        v === r.value ? ", the same this time." : ". The brackets change the answer."));
    }
  }

  /* For (x ⊕ y) ⊕ z give x ⊕ (y ⊕ z), and the reverse; otherwise nothing. */
  function regroup(t) {
    if (t.num !== undefined) return null;
    if (t.left.num === undefined) return { left: t.left.left, right: { left: t.left.right, right: t.right } };
    if (t.right.num === undefined) return { left: { left: t.left, right: t.right.left }, right: t.right.right };
    return null;
  }

  /* ---------- Section 4: sums of n ones ---------- */

  let job = 0;   // cancels an unfinished computation when the input changes

  function readN() {
    const n = Math.floor(Number($("ones-n").value));
    return Number.isFinite(n) && n >= 1 ? n : null;
  }

  /* Build S(1..n) a little at a time so the page stays responsive. */
  function buildUpTo(n, onProgress, alive) {
    const tb = table();
    return new Promise((resolve, reject) => {
      function step() {
        if (!alive()) return reject(new Error("cancelled"));
        const start = performance.now();
        while (tb.sets.length <= n && performance.now() - start < 40) tb.extendTo(tb.sets.length);
        if (tb.sets.length > n) resolve(tb);
        else { onProgress(tb.sets.length - 1); setTimeout(step, 0); }
      }
      step();
    });
  }

  function renderOnes() {
    const out = $("ones-out"), pick = $("pick-out");
    pick.replaceChildren();
    const n = readN();
    if (n === null) { job++; out.replaceChildren(el("p", { class: "error" }, "Type a whole number n ≥ 1.")); return; }
    if (n <= LIVE(B)) {
      const my = ++job;
      out.replaceChildren(el("p", { class: "small" }, "Working…"));
      buildUpTo(n, (m) => out.replaceChildren(el("p", { class: "small" }, `Working… S(${m}) done of ${n}.`)), () => my === job)
        .then((tb) => showSet(n, tb.set(n), true), () => {});
      return;
    }
    job++;
    if (B !== 2 || n > 30000) {
      out.replaceChildren(el("p", {}, B === 2
        ? "The page holds the sets up to n = 30,000."
        : `In base ${B} the page builds the sets up to n = ${LIVE(B)}. Beyond that it has no data.`));
      return;
    }
    out.replaceChildren(el("p", { class: "small" }, "Reading the stored sets…"));
    loadStored().then((st) => { if (readN() === n && B === 2) showSet(n, st.set(n), false); },
      () => out.replaceChildren(el("p", { class: "error" }, "Could not read the stored sets (sets-base2.txt).")));
  }

  /* max/n to four decimals, cut off rather than rounded, with … when the decimal goes on. */
  function ratio(p, q) {
    const k = Math.floor((p * 10000) / q), r = (k / 10000).toFixed(4);
    return k * q === p * 10000 ? r : r + "…";
  }

  function showSet(n, set, live) {
    const out = $("ones-out");
    const s = T.summary(set);
    const kids = [];
    kids.push(el("p", {},
      `S(${n}) has ${fmt(s.size)} totals, from ${fmt(s.min)} to ${fmt(s.max)}`,
      s.holes.length ? `, with ${s.holes.length} missing between them.` : ", with none missing between them."));
    if (n >= 2) kids.push(el("p", { class: "small" },
      `The greatest total divided by n is ${ratio(s.max, n)}.`));
    if (!live) kids.push(el("p", { class: "small" },
      `From the project's stored computation (n > ${LIVE(2)} is too slow to build here). No bracketing is shown for these.`));
    if (s.size + s.holes.length <= 3000) {
      const box = el("div", { class: "totals" });
      for (let v = s.min; v <= s.max; v++) {
        const isHole = s.holes.includes(v);
        const b = el("button", { class: (isHole ? "hole" : "") + (v === s.max ? " max" : ""),
                                 title: isHole ? "no bracketing gives this" : "show a bracketing" }, v);
        if (!isHole && live) b.addEventListener("click", () => {
          box.querySelectorAll(".picked").forEach((x) => x.classList.remove("picked"));
          b.classList.add("picked");
          showTree(n, v);
        });
        box.append(b);
      }
      kids.push(box);
      kids.push(el("p", { class: "small" }, "Dashed: missing totals. Bold: the greatest, the dearest bracketing."));
    }
    out.replaceChildren(...kids);
    if (live) showTree(n, s.max);
  }

  function showTree(n, v) {
    const pick = $("pick-out");
    const t = table().tree(n, v);
    const kids = [el("p", {}, `One bracketing of ${n} ones with total ${fmt(v)}:`),
                  el("div", { class: "formula" }, T.formula(t))];
    if (n <= DRAW) kids.push(drawTree(t));
    else kids.push(el("p", { class: "small" }, `The tree is drawn for up to ${DRAW} ones.`));
    pick.replaceChildren(...kids);
  }

  /* Each 1 is a dot at the bottom; each ⊕ is a node labelled with its value, and its tax in red. */
  function drawTree(t) {
    const NS = "http://www.w3.org/2000/svg";
    const svgEl = (tag, attrs, text) => {
      const e = document.createElementNS(NS, tag);
      for (const k in attrs) e.setAttribute(k, attrs[k]);
      if (text !== undefined) e.textContent = text;
      return e;
    };
    let leaf = 0, depth = 0;
    (function place(u, d) {
      u.d = d; depth = Math.max(depth, d);
      if (!u.left) { u.x = leaf++; return; }
      place(u.left, d + 1); place(u.right, d + 1);
      u.x = (u.left.x + u.right.x) / 2;
    })(t, 0);
    const dx = 22, dy = 34, pad = 22;
    const W = Math.max(1, leaf - 1) * dx + 2 * pad, H = depth * dy + 2 * pad;
    const X = (u) => pad + u.x * dx, Y = (u) => pad + (u.left ? u.d : depth) * dy;
    const svg = svgEl("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img",
                               "aria-label": "bracketing tree" });
    (function lines(u) {
      if (!u.left) return;
      for (const k of [u.left, u.right]) {
        svg.append(svgEl("line", { x1: X(u), y1: Y(u), x2: X(k), y2: Y(k) }));
        lines(k);
      }
    })(t);
    (function nodes(u) {
      if (!u.left) { svg.append(svgEl("circle", { class: "leaf", cx: X(u), cy: Y(u), r: 3 })); return; }
      const tax = u.value - u.left.value - u.right.value;
      const label = svgEl("text", { x: X(u) + 5, y: Y(u) - 4 });
      label.append(svgEl("tspan", {}, String(u.value)));
      if (tax) label.append(svgEl("tspan", { class: "taxed", dx: 2 }, "+" + tax));
      svg.append(svgEl("circle", { class: "node", cx: X(u), cy: Y(u), r: 2 }), label);
      nodes(u.left); nodes(u.right);
    })(t);
    return el("div", { class: "tree" }, svg,
      el("p", { class: "small" }, "Each dot at the bottom is a 1. Each junction adds its two branches; the figure after + is the tax."));
  }

  /* ---------- Section 5: build a number ---------- */

  let buildJob = 0;

  function renderBuild() {
    const out = $("build-out"), my = ++buildJob;
    out.replaceChildren();
    let v;
    try { v = readBig($("build-v").value); } catch (e) { out.append(el("p", { class: "error" }, e.message)); return; }
    if (v === 0n) { out.append(el("p", {}, "Only positive numbers are sums of ones.")); return; }
    const bad = T.unreachable(B);
    if (bad.some((x) => BigInt(x) === v)) {
      out.append(el("p", {}, el("b", {}, `No bracketing of ones makes ${fmt(v)} in ${baseName(B)}.`)),
        el("p", { class: "small" }, `This is proved, not searched: exactly ${bad.length} numbers are never made, namely ${bad.join(", ")} (${B === 2 ? "Corollary 5" : "Theorem 25"} of the note).`));
      return;
    }
    if (v > BigInt(Number.MAX_SAFE_INTEGER)) {
      out.append(el("p", {}, `Some bracketing of ones makes ${fmt(v)}: every number not in the list ${bad.join(", ")} is made. The page does not search numbers this large for the fewest ones.`));
      return;
    }
    const x = Number(v), limit = LIVE(B);
    out.append(el("p", { class: "small" }, "Searching…"));
    const done = (n, live) => {
      if (my !== buildJob) return;
      out.replaceChildren();
      if (n === undefined) {
        out.append(el("p", {}, `Some bracketing of ones makes ${fmt(v)}, since it is not one of ${bad.join(", ")}. The fewest ones needed lie beyond what the page holds (n ≤ ${B === 2 ? "30,000" : limit}).`));
        return;
      }
      if (n === null) { out.append(el("p", { class: "error" }, "Internal error: a reachable number was not found.")); return; }
      out.append(el("p", {}, el("b", {}, `${fmt(v)} needs ${fmt(n)} ones`), `, and no fewer will do.`));
      if (live) {
        const t = table().tree(n, x);
        out.append(el("div", { class: "formula" }, T.formula(t)));
        if (n <= DRAW) out.append(drawTree(t));
      } else {
        out.append(el("p", { class: "small" }, "From the project's stored computation; no bracketing is shown."));
      }
    };
    const tb = table();
    // In base 2 the stored sets give the answer at once; build live only to draw it.
    if (B === 2) {
      loadStored().then((st) => {
        if (my !== buildJob) return;
        const n = st.fewest(x);
        if (n === undefined || n > limit) { done(n, false); return; }
        buildUpTo(n, () => {}, () => my === buildJob).then(() => done(n, true), () => {});
      }, () => liveSearch());
      return;
    }
    liveSearch();
    function liveSearch() {
    // Every total of n ones is at least n, so a live search needs n ≤ min(v, limit).
    const reach = Math.min(x, limit);
    const scan = () => {
      for (let n = 1; n <= Math.min(reach, tb.sets.length - 1); n++) if (tb.sets[n].includes(x)) return n;
      return undefined;
    };
    const first = scan();
    if (first !== undefined) { done(first, true); return; }
    // Build further, a step at a time, stopping as soon as the number appears.
    (function step() {
      if (my !== buildJob) return;
      const start = performance.now();
      while (tb.sets.length - 1 < reach && performance.now() - start < 40) {
        tb.extendTo(tb.sets.length);
        if (tb.sets[tb.sets.length - 1].includes(x)) { done(tb.sets.length - 1, true); return; }
      }
      if (tb.sets.length - 1 < reach) { setTimeout(step, 0); return; }
      if (x <= limit) { done(null, true); return; }       // cannot happen for a reachable number
      if (B !== 2) { done(undefined, false); return; }
      loadStored().then((st) => done(st.fewest(x), false),
        () => { if (my === buildJob) out.replaceChildren(el("p", { class: "error" }, "Could not read the stored sets.")); });
    })();
    }
  }

  /* ---------- Wiring ---------- */

  function refreshAll() { baseNote(); renderAdd(); renderExpr(); renderOnes(); renderBuild(); }

  initBase();
  $("add-a").addEventListener("input", renderAdd);
  $("add-b").addEventListener("input", renderAdd);
  $("expr").addEventListener("input", renderExpr);
  document.querySelectorAll("[data-expr]").forEach((b) =>
    b.addEventListener("click", () => { $("expr").value = b.dataset.expr; renderExpr(); }));
  $("ones-n").addEventListener("input", renderOnes);
  $("ones-prev").addEventListener("click", () => { const n = readN() || 2; $("ones-n").value = Math.max(1, n - 1); renderOnes(); });
  $("ones-next").addEventListener("click", () => { const n = readN() || 0; $("ones-n").value = n + 1; renderOnes(); });
  $("build-v").addEventListener("input", renderBuild);
  refreshAll();
})();
