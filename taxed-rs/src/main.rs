//! taxed-rs: compute S(n), the totals of all bracketings of n ones under
//! taxed addition a (+) b = a + b + (number of binary carries).
//!
//! Writes results.csv (and optionally witnesses.csv) in exactly the format of
//! taxed.py (SPEC.md section 4), with the same witness choice: the least i, then
//! the least a, then the least b.
//!
//! Two algorithms, which must give identical output:
//!
//! --brute   every pair (a, b) for every split i, as taxed.py does. Work grows as n^4.
//!
//! default   value by value. For each candidate total v, search for one pair with
//!           a (+) b = v, stopping at the first. Since the tax is at most cmax (see
//!           below), b must lie in [v - a - cmax, v - a], so only a few b need
//!           checking for each a. A value that is present is usually found at once;
//!           only the few absent values near the top need a full search. Exact,
//!           with no unproved assumption about the shape of S(n).
//!
//! Usage: taxed-rs N [--brute] [--witnesses | --witnesses-to M] [--out DIR] [--threads T] [--base B]
//! --witnesses-to M writes witnesses only for n <= M (they grow as n^2).
//! Output goes to the repository data/ folder unless --out is given.
//! --base B taxes the carries made in base B instead (F-007) and writes results_baseB.csv.

use std::env;
use std::fs::{self, File};
use std::io::{BufWriter, Write};
use std::sync::atomic::{AtomicU64, AtomicUsize, Ordering};
use std::time::Instant;

/// The base whose carries are taxed (--base, default 2). Set once, at the start.
static BASE: AtomicU64 = AtomicU64::new(2);

/// Number of carries when adding a and b in the chosen base, by the usual column
/// method. taxed.py uses the digit-sum identity instead, so the two check each other.
fn carries_columns(mut a: u64, mut b: u64, base: u64) -> u64 {
    let (mut carry, mut count) = (0, 0);
    while a > 0 || b > 0 {
        carry = (a % base + b % base + carry >= base) as u64;
        count += carry;
        a /= base;
        b /= base;
    }
    count
}

/// Number of carries when adding a and b in binary.
///
/// (a + b) ^ a ^ b has a 1 in exactly the columns that receive a carry, and every
/// carry out of one column is the carry into the next, so counting those 1s counts
/// the carries. This deliberately differs from taxed.py, which uses the digit-sum
/// identity s(a) + s(b) - s(a + b), so the two programs check each other (AV-002).
#[inline]
fn carries(a: u64, b: u64) -> u64 {
    ((a + b) ^ a ^ b).count_ones() as u64
}

#[inline]
fn tadd(a: u64, b: u64) -> u64 {
    let base = BASE.load(Ordering::Relaxed);
    a + b + if base == 2 { carries(a, b) } else { carries_columns(a, b, base) }
}

/// Number of digits of x in the chosen base.
fn digits(mut x: u64) -> u64 {
    let mut k = 0;
    while x > 0 {
        x /= BASE.load(Ordering::Relaxed);
        k += 1;
    }
    k
}

/// A set of positive integers stored as sorted, disjoint runs [start, end].
/// S(n) is close to one interval with a few holes, so this is small, but it is
/// exact for any set.
struct Set {
    runs: Vec<(u64, u64)>,
    size: u64,
}

impl Set {
    fn from_sorted(vals: &[u64]) -> Set {
        let mut runs: Vec<(u64, u64)> = Vec::new();
        for &v in vals {
            match runs.last_mut() {
                Some(r) if r.1 + 1 == v => r.1 = v,
                _ => runs.push((v, v)),
            }
        }
        Set { runs, size: vals.len() as u64 }
    }
    fn min(&self) -> u64 {
        self.runs[0].0
    }
    fn max(&self) -> u64 {
        self.runs[self.runs.len() - 1].1
    }
    /// The elements in [lo, hi], in increasing order.
    fn range(&self, lo: u64, hi: u64) -> impl Iterator<Item = u64> + '_ {
        let k = self.runs.partition_point(|r| r.1 < lo);
        self.runs[k..]
            .iter()
            .take_while(move |r| r.0 <= hi)
            .flat_map(move |&(s, e)| s.max(lo)..=e.min(hi))
    }
    fn all(&self) -> impl Iterator<Item = u64> + '_ {
        self.runs.iter().flat_map(|&(s, e)| s..=e)
    }
    /// Integers strictly between min and max that are not in the set.
    fn holes(&self) -> Vec<u64> {
        self.runs.windows(2).flat_map(|w| (w[0].1 + 1)..w[1].0).collect()
    }
}

/// One way of making v: v = a (+) b with a in S(i), b in S(n - i).
type Witness = (usize, u64, u64);

/// Run f(0), ..., f(count - 1) on `threads` threads and return the results in order.
fn par_map<T: Send, F: Fn(usize) -> T + Sync>(count: usize, threads: usize, f: F) -> Vec<T> {
    if threads <= 1 || count <= 1 {
        return (0..count).map(&f).collect();
    }
    let next = AtomicUsize::new(0);
    let parts: Vec<Vec<(usize, T)>> = std::thread::scope(|s| {
        let handles: Vec<_> = (0..threads.min(count))
            .map(|_| {
                s.spawn(|| {
                    let mut local = Vec::new();
                    loop {
                        let k = next.fetch_add(1, Ordering::Relaxed);
                        if k >= count {
                            break;
                        }
                        local.push((k, f(k)));
                    }
                    local
                })
            })
            .collect();
        handles.into_iter().map(|h| h.join().unwrap()).collect()
    });
    let mut out: Vec<Option<T>> = (0..count).map(|_| None).collect();
    for part in parts {
        for (k, t) in part {
            out[k] = Some(t);
        }
    }
    out.into_iter().map(|t| t.unwrap()).collect()
}

/// Smart algorithm: the first witness for v in order of (i, a, b), or None if v is
/// not in S(n). Exhaustive: every pair that could give v is tried before None.
fn find(v: u64, n: usize, s: &[Set], cmax: u64) -> Option<Witness> {
    for i in 1..=n / 2 {
        let (sa, sb) = (&s[i], &s[n - i]);
        let (amin, amax, bmin, bmax) = (sa.min(), sa.max(), sb.min(), sb.max());
        // a + b <= v <= a + b + cmax must be possible for this split
        if v < amin + bmin || v > amax + bmax + cmax {
            continue;
        }
        let a_lo = amin.max(v.saturating_sub(bmax + cmax));
        let a_hi = amax.min(v - bmin);
        for a in sa.range(a_lo, a_hi) {
            let b_lo = bmin.max((v - a).saturating_sub(cmax));
            let b_hi = bmax.min(v - a);
            for b in sb.range(b_lo, b_hi) {
                if tadd(a, b) == v {
                    return Some((i, a, b));
                }
            }
        }
    }
    None
}

/// Smart algorithm: all of S(n) with witnesses, in increasing order of value.
fn step_smart(n: usize, s: &[Set], lo: u64, hi: u64, cmax: u64, threads: usize) -> Vec<(u64, Witness)> {
    const CHUNK: u64 = 32;
    let chunks = ((hi - lo) / CHUNK + 1) as usize;
    par_map(chunks, threads, |c| {
        let start = lo + c as u64 * CHUNK;
        (start..=(start + CHUNK - 1).min(hi))
            .filter_map(|v| find(v, n, s, cmax).map(|w| (v, w)))
            .collect::<Vec<_>>()
    })
    .into_iter()
    .flatten()
    .collect()
}

/// Brute-force algorithm: every pair, as taxed.py does.
fn step_brute(n: usize, s: &[Set], lo: u64, hi: u64, threads: usize) -> Vec<(u64, Witness)> {
    let width = (hi - lo + 1) as usize;
    // for each split i, the first (a, b) giving each value, in order of discovery
    let per_split: Vec<Vec<(u64, u64, u64)>> = par_map(n / 2, threads, |k| {
        let i = k + 1;
        let mut seen = vec![false; width];
        let mut found = Vec::new();
        for a in s[i].all() {
            for b in s[n - i].all() {
                let v = tadd(a, b);
                assert!(v >= lo && v <= hi, "bound failed: n={n} a={a} b={b} v={v}");
                if !seen[(v - lo) as usize] {
                    seen[(v - lo) as usize] = true;
                    found.push((v, a, b));
                }
            }
        }
        found
    });
    let mut best: Vec<Option<Witness>> = vec![None; width];
    for (k, found) in per_split.iter().enumerate() {
        for &(v, a, b) in found {
            let slot = &mut best[(v - lo) as usize];
            if slot.is_none() {
                *slot = Some((k + 1, a, b));
            }
        }
    }
    best.into_iter()
        .enumerate()
        .filter_map(|(k, w)| w.map(|w| (lo + k as u64, w)))
        .collect()
}

fn main() {
    let args: Vec<String> = env::args().skip(1).collect();
    let usage = "usage: taxed-rs N [--brute] [--witnesses | --witnesses-to M] [--out DIR] [--threads T] [--base B]";
    let mut big_n: Option<usize> = None;
    let mut brute = false;
    let mut wit_to: Option<Option<usize>> = None; // Some(None): up to N
    // default: the repository data/ folder, wherever the program is run from
    let mut out = String::from(concat!(env!("CARGO_MANIFEST_DIR"), "/../data"));
    let mut threads = std::thread::available_parallelism().map(|t| t.get()).unwrap_or(1);
    let mut k = 0;
    while k < args.len() {
        match args[k].as_str() {
            "--brute" => brute = true,
            "--witnesses" => wit_to = Some(None),
            "--witnesses-to" => {
                k += 1;
                wit_to = Some(Some(args.get(k).and_then(|m| m.parse().ok()).expect(usage)));
            }
            "--out" => {
                k += 1;
                out = args.get(k).expect(usage).clone();
            }
            "--base" => {
                k += 1;
                let b: u64 = args.get(k).and_then(|t| t.parse().ok()).expect(usage);
                assert!(b >= 2, "the base must be at least 2");
                BASE.store(b, Ordering::Relaxed);
            }
            "--threads" => {
                k += 1;
                threads = args.get(k).and_then(|t| t.parse().ok()).expect(usage);
            }
            x => big_n = Some(x.parse().expect(usage)),
        }
        k += 1;
    }
    let big_n = big_n.expect(usage);
    let wit_to: Option<usize> = wit_to.map(|m| m.unwrap_or(big_n).min(big_n));
    // other bases get their own files, so they can never overwrite the base-2 data
    let base = BASE.load(Ordering::Relaxed);
    let tag = if base == 2 { String::new() } else { format!("_base{base}") };
    let res_path = format!("{out}/results{tag}.csv");
    let wit_path = format!("{out}/witnesses{tag}.csv");
    // write to temporary files and rename at the end, so an interrupted run
    // never leaves a shortened results.csv behind
    let mut res = BufWriter::new(File::create(format!("{res_path}.tmp")).unwrap());
    let mut wit = wit_to.map(|_| BufWriter::new(File::create(format!("{wit_path}.tmp")).unwrap()));
    write!(res, "n,size,min,max,chain,holes\r\n").unwrap();
    if let Some(w) = wit.as_mut() {
        write!(w, "n,value,i,a,b\r\n").unwrap();
    }
    write!(res, "1,1,1,1,1,\r\n").unwrap();

    let mut s: Vec<Set> = vec![Set::from_sorted(&[]), Set::from_sorted(&[1])];
    let (mut chain, mut gmax) = (1u64, 1u64);
    let (t0, mut last) = (Instant::now(), Instant::now());
    let mode = if brute { "brute" } else { "smart" };
    eprintln!("taxed-rs: {mode} algorithm, base {base}, n <= {big_n}, {threads} threads");
    for n in 2..=big_n {
        // carries(a, b) <= digits(max(a, b)): a column with two 0 digits cannot carry
        let cmax = digits(gmax);
        let lo = (1..=n / 2).map(|i| s[i].min() + s[n - i].min()).min().unwrap();
        let hi = (1..=n / 2).map(|i| s[i].max() + s[n - i].max()).max().unwrap() + cmax;
        let vals = if brute {
            step_brute(n, &s, lo, hi, threads)
        } else {
            step_smart(n, &s, lo, hi, cmax, threads)
        };
        let set = Set::from_sorted(&vals.iter().map(|x| x.0).collect::<Vec<_>>());
        chain = tadd(chain, 1);
        let holes: Vec<String> = set.holes().iter().map(|h| h.to_string()).collect();
        write!(res, "{},{},{},{},{},{}\r\n", n, set.size, set.min(), set.max(), chain, holes.join(" ")).unwrap();
        if let (Some(w), true) = (wit.as_mut(), n <= wit_to.unwrap_or(0)) {
            for &(v, (i, a, b)) in &vals {
                write!(w, "{n},{v},{i},{a},{b}\r\n").unwrap();
            }
        }
        gmax = gmax.max(set.max());
        s.push(set);
        if last.elapsed().as_secs_f64() >= 10.0 || n == big_n {
            let el = t0.elapsed().as_secs_f64();
            let p = if brute { 4.0 } else { 2.0 }; // measured growth: about n^4 and n^1.8
            let left = el * ((big_n as f64 / n as f64).powf(p) - 1.0);
            eprintln!("n = {n}/{big_n}  elapsed {:.1} min  about {:.1} min left", el / 60.0, left / 60.0);
            last = Instant::now();
        }
    }
    res.flush().unwrap();
    drop(res);
    fs::rename(format!("{res_path}.tmp"), &res_path).unwrap();
    if let Some(mut w) = wit {
        w.flush().unwrap();
        drop(w);
        fs::rename(format!("{wit_path}.tmp"), &wit_path).unwrap();
    }
    eprintln!("done in {:.1} s", t0.elapsed().as_secs_f64());
}
