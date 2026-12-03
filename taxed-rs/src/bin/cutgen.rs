//! Separation oracle for tools/potential_cut.py (Proposition 10 search, IMP-010).
//!
//! Reads a candidate potential Phi(x) = A s(x) + h0[x] (x < 2^k) or A s(x) + h1[x mod 2^k]
//! (x >= 2^k) as plain text: k, A, K, then the 2^k values of h0, then the 2^k values of h1,
//! whitespace separated. Goes through every case of Lemma 10.1 (the same cases as
//! tools/verify_potential_flag.py, with ch <= CMAX) and, for each pair of states, prints the
//! case with the largest E if E > K + tol, as one line: fa al fb bl c X fv vl E.
//! Last line: "max E" over all cases. Floating point: this finds constraints, it proves nothing.
//!
//! Usage: cutgen POTENTIAL_FILE [CMAX=40] [TOL=1e-9]
use std::{env, fs, thread};

fn main() {
    let args: Vec<String> = env::args().collect();
    let text = fs::read_to_string(&args[1]).expect("potential file");
    let cmax: u64 = args.get(2).map_or(40, |s| s.parse().unwrap());
    let tol: f64 = args.get(3).map_or(1e-9, |s| s.parse().unwrap());
    let nums: Vec<f64> = text.split_whitespace().map(|t| t.parse().unwrap()).collect();
    let k = nums[0] as u32;
    let m = 1u64 << k;
    let (a, kk) = (nums[1], nums[2]);
    let h0 = &nums[3..3 + m as usize];
    let h1 = &nums[3 + m as usize..3 + 2 * m as usize];
    let h = [h0, h1];
    let s = |x: u64| x.count_ones() as i64;

    let nthreads = thread::available_parallelism().map_or(4, |n| n.get());
    let results: Vec<(Vec<String>, f64)> = thread::scope(|sc| {
        let handles: Vec<_> = (0..nthreads)
            .map(|t| {
                sc.spawn(move || {
                    let mut out = Vec::new();
                    let mut gmax = f64::NEG_INFINITY;
                    for fa in 0..2usize {
                        for fb in fa..2usize {
                            for al in (t as u64..m).step_by(nthreads) {
                                let bl0 = if fa == fb { al } else { 0 };
                                for bl in bl0..m {
                                    if (fa == 0 && al == 0) || (fb == 0 && bl == 0) {
                                        continue; // x = 0 is not a total
                                    }
                                    let sum = al + bl;
                                    let cl = (s(al) + s(bl) - s(sum)) as u64; // carries in columns 0..k-1
                                    let carry = sum >> k;
                                    let abl = sum % m;
                                    let base = -h[fa][al as usize] - h[fb][bl as usize];
                                    let mut best = (f64::NEG_INFINITY, 0u64, 0i64, 0usize, 0u64);
                                    if fa == 0 && fb == 0 {
                                        let v = sum + cl;
                                        let x = s(v) - s(sum);
                                        let (fv, vl) = ((v >= m) as usize, v % m);
                                        let e = (1.0 - a) * cl as f64 + a * x as f64 + h[fv][vl as usize] + base;
                                        best = (e, cl, x, fv, vl);
                                    } else {
                                        let top = if fa == 1 || carry == 1 { cmax } else { 0 };
                                        for ch in 0..=top {
                                            let c = cl + ch;
                                            let vl = (abl + c) % m;
                                            let ci = (abl + c % m) >> k;
                                            let x = s(vl) - s(abl) + s((c >> k) + ci);
                                            let e = (1.0 - a) * c as f64 + a * x as f64 + h1[vl as usize] + base;
                                            if e > best.0 {
                                                best = (e, c, x, 1, vl);
                                            }
                                        }
                                    }
                                    gmax = gmax.max(best.0);
                                    if best.0 > kk + tol {
                                        out.push(format!("{fa} {al} {fb} {bl} {} {} {} {} {:.12}",
                                                         best.1, best.2, best.3, best.4, best.0));
                                    }
                                }
                            }
                        }
                    }
                    (out, gmax)
                })
            })
            .collect();
        handles.into_iter().map(|h| h.join().unwrap()).collect()
    });
    let mut gmax = f64::NEG_INFINITY;
    for (lines, g) in results {
        for l in lines {
            println!("{l}");
        }
        gmax = gmax.max(g);
    }
    println!("max {gmax:.12}");
}
