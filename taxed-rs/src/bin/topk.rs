//! topk N K: the maxima M(n) from a short recursion that keeps only the values of
//! S(n) within K of the maximum (C-046, F-027). Prints "n max best_from_maxima mask",
//! where bit d of mask says max - d was reached.
//!
//! Every value kept is a real total, so the maxima are always lower bounds for M(n).
//! That they equal M(n) is NOT proved. K = 1 is exact to n = 39,313 and fails at
//! 39,314; K = 2 agrees with the exhaustive run to n = 100,000.

fn tadd(a: i64, b: i64) -> i64 {
    a + b + ((a + b) ^ a ^ b).count_ones() as i64
}

fn main() {
    let a: Vec<usize> = std::env::args().skip(1).map(|x| x.parse().unwrap()).collect();
    let (nmax, k) = (a[0], a[1] as i64);
    assert!((0..=30).contains(&k));
    let full: u32 = (1u32 << (k + 1)) - 1;
    let (mut m, mut w) = (vec![0i64; nmax + 1], vec![0u32; nmax + 1]);
    m[1] = 1;
    w[1] = 1;
    let mut out = String::new();
    for n in 2..=nmax {
        let best = (1..=n / 2).map(|i| tadd(m[i], m[n - i])).max().unwrap();
        let (mut top, mut s) = (best, 0u64);
        for i in 1..=n / 2 {
            let (x, y) = (m[i], m[n - i]);
            if x + y + 40 < top - k {
                continue; // at most 40 carries for totals below 2^40
            }
            for d in (0..=k).filter(|d| w[i] >> d & 1 == 1) {
                for e in (0..=k).filter(|e| w[n - i] >> e & 1 == 1) {
                    let t = tadd(x - d, y - e);
                    if t > top {
                        s = if t - top > 40 { 0 } else { s << (t - top) };
                        top = t;
                    }
                    if top - t <= k {
                        s |= 1 << (top - t);
                    }
                }
            }
        }
        m[n] = top;
        w[n] = s as u32 & full;
        out += &format!("{n} {top} {best} {}\n", w[n]);
    }
    print!("{out}");
}
