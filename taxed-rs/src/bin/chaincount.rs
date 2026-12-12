//! Direct count for THEOREMS.md Proposition 11 (C-040): the position T(j) of 2^j - 1 in the chain
//! 1, 3, 6, 7, 11, ... (x -> x + 1 + trailing ones of x), for j = 1 .. JMAX. A check against slips,
//! independent of the recursion in tools/chain_density.py: it only applies the step.
//! About 9 * 10^8 steps a second: JMAX = 36 in about 30 s, 38 in 2 minutes, 40 in 8 minutes.
//! Usage: chaincount [JMAX=38]. Prints "SKIPPED" if some 2^j - 1 were not hit (Lemma 11.1 says never).
use std::time::Instant;
fn main() {
    let jmax: u32 = std::env::args().nth(1).map_or(38, |s| s.parse().unwrap());
    let t0 = Instant::now();
    let (mut x, mut i): (u64, u64) = (1, 1);
    let mut next_j = 1u32;
    let limit = (1u64 << jmax) - 1;
    while x <= limit {
        if x & (x + 1) == 0 {
            // x = 2^next_j - 1
            println!("j={:2} T={} ({:.0} s)", next_j, i, t0.elapsed().as_secs_f64());
            next_j += 1;
        } else if x > (1u64 << next_j) - 1 {
            println!("SKIPPED 2^{} - 1", next_j); next_j += 1;
        }
        x += 1 + (x.trailing_ones() as u64);
        i += 1;
    }
}
