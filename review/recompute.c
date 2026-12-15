/* recompute.c: an independent computation of every S(n), n <= N (AV-002).
 *
 * Reads no data and shares no code with tools/ or taxed-rs/. Method:
 *
 *  - Carries come from a table built by literal column-by-column addition of
 *    10-bit blocks (taxed.py uses digit sums, taxed-rs an XOR).
 *  - n <= BRUTE: every pair (a, b) of every split, straight from the definition.
 *  - n > BRUTE: let P be the best total of two maxima, a real member of S(n).
 *    TOP ZONE, v >= P - D: every pair that could reach it is tried. A carry out of
 *    column j needs a + b >= 2^(j+1), so there are at most C = floor(log2(max a+b))
 *    carries, and a pair with shortfalls d, e below its two maxima reaches the zone
 *    only if d + e <= M(i) + M(n-i) + C - (P - D). So the zone is settled exactly,
 *    both the members and the absences.
 *    LOWER ZONE, 2n - 1 <= v < P - D: a pair is found for every v. Values not found
 *    among small pieces get a full search, and are holes if that fails.
 *    Below 2n - 1 there is nothing (THEOREMS.md Theorem 1, proved by hand).
 *
 * Each S(n) is kept as min, max and the list of all absent values between.
 *
 * gcc -O3 -march=native -fopenmp review/recompute.c -o recompute
 * ./recompute N > out.csv      columns n,size,min,max,holes; progress on stderr
 * Then: python3 review/recompute_compare.py out.csv results.csv
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

enum { BLK = 10, BS = 1 << BLK, BRUTE = 300, D = 20, MARK = 4 };
static uint8_t tab[2][BS][BS];          /* carries out of the 10 columns; bit 7: carry out of the last */

static void build(void) {
    for (int ci = 0; ci < 2; ci++)
        for (int a = 0; a < BS; a++)
            for (int b = 0; b < BS; b++) {
                int carry = ci, count = 0;
                for (int j = 0; j < BLK; j++) {
                    int column = (a >> j & 1) + (b >> j & 1) + carry;
                    carry = column >= 2;
                    count += carry;
                }
                tab[ci][a][b] = (uint8_t)(count | carry << 7);
            }
}
static inline int carries(int a, int b) {      /* a, b < 2^20, and a + b < 2^20 checked in main */
    int lo = tab[0][a & (BS - 1)][b & (BS - 1)];
    return (lo & 127) + (tab[lo >> 7][a >> BLK][b >> BLK] & 127);
}
static inline int taxed(int a, int b) { return a + b + carries(a, b); }

typedef struct { int lo, hi, nh; int *h; uint64_t top; } Set;   /* top: bit d set if hi - d is a member */
static Set *S;

static int member(const Set *s, int x) {
    if (x < s->lo || x > s->hi) return 0;
    for (int k = 0; k < s->nh; k++) if (s->h[k] == x) return 0;
    return 1;
}
static void store(int n, const uint8_t *in, int lo, int hi) {
    Set *s = &S[n];
    while (!in[lo]) lo++;
    while (!in[hi]) hi--;
    s->lo = lo; s->hi = hi; s->nh = 0;
    for (int v = lo; v <= hi; v++) s->nh += !in[v];
    s->h = malloc(sizeof(int) * (s->nh + 1));
    int k = 0;
    for (int v = lo; v <= hi; v++) if (!in[v]) s->h[k++] = v;
    s->top = 0;
    for (int d = 0; d < 64 && hi - d >= lo; d++) if (in[hi - d]) s->top |= 1ull << d;
}
/* full search for one value: every split, every carry count, every a */
static int search(int n, int v, int C) {
    for (int i = 1; i <= n / 2; i++) {
        const Set *A = &S[i], *B = &S[n - i];
        for (int c = 0; c <= C; c++) {
            int t = v - c, from = A->lo > t - B->hi ? A->lo : t - B->hi;
            int to = A->hi < t - B->lo ? A->hi : t - B->lo;
            for (int a = from; a <= to; a++)
                if (carries(a, t - a) == c && member(A, a) && member(B, t - a)) return 1;
        }
    }
    return 0;
}

int main(int argc, char **argv) {
    int N = argc > 1 ? atoi(argv[1]) : 2000, cap = 4 * N + 64;    /* totals <= 4n - 3, Proposition 7 */
    if (N < 1 || cap >= 1 << 20) return 2;
    build();
    S = calloc(N + 1, sizeof(Set));
    uint8_t *in = calloc(cap + 64, 1);
    in[1] = 1; store(1, in, 1, 1);
    long long searched = 0, deep = 0;
    int maxslack = 0;
    double t0 = (double)time(0), last = t0;
    for (int n = 2; n <= N; n++) {
        memset(in, 0, cap);
        if (n <= BRUTE) {
            for (int i = 1; i <= n / 2; i++)
                for (int a = S[i].lo; a <= S[i].hi; a++) if (member(&S[i], a))
                    for (int b = S[n - i].lo; b <= S[n - i].hi; b++) if (member(&S[n - i], b)) {
                        int v = taxed(a, b);
                        if (v >= cap) return 3;
                        in[v] = 1;
                    }
            store(n, in, 1, cap - 1);
            continue;
        }
        int P = 0, big = 0;
        #pragma omp parallel for reduction(max:P,big) if (n > 4000)
        for (int i = 1; i <= n / 2; i++) {
            int x = S[i].hi, y = S[n - i].hi, v = taxed(x, y);
            if (v > P) P = v;
            if (x + y > big) big = x + y;
        }
        int C = 31 - __builtin_clz(big), L = P - D, bad = 0;
        uint64_t got = 0;                                  /* bit v - L */
        #pragma omp parallel for schedule(dynamic, 256) reduction(|:got,bad) reduction(max:maxslack)
        for (int i = 1; i <= n / 2; i++) {
            int x = S[i].hi, y = S[n - i].hi, slack = x + y + C - L;
            if (slack < 0) continue;
            if (slack > maxslack) maxslack = slack;
            if (slack > 63) { bad = 1; continue; }
            for (int d = 0; d <= slack; d++) if (S[i].top >> d & 1)
                for (int e = 0; e <= slack - d; e++) if (S[n - i].top >> e & 1) {
                    int v = taxed(x - d, y - e);
                    if (v >= L) { if (v - L > 63) bad = 1; else got |= 1ull << (v - L); }
                }
        }
        if (bad) { fprintf(stderr, "window too small at n = %d\n", n); return 4; }
        /* lower zone: mark totals with a small piece, then search for what is left */
        for (int i = 1; i <= MARK; i++)
            for (int b = S[i].lo; b <= S[i].hi; b++) if (member(&S[i], b)) {
                const Set *A = &S[n - i];
                int a = A->lo;
                for (int k = 0; k <= A->nh; k++) {
                    int end = k < A->nh ? A->h[k] : A->hi + 1;
                    for (; a < end; a++) in[taxed(a, b)] = 1;
                    a = end + 1;
                }
            }
        for (int v = 2 * n - 1; v < L; v++) if (!in[v]) {
            searched++;
            if (search(n, v, C)) in[v] = 1; else deep++;
        }
        int hi = 0;
        for (int k = 0; k < 64; k++) {
            int yes = got >> k & 1;
            if (in[L + k] && !yes) { fprintf(stderr, "inconsistent at n = %d, v = %d\n", n, L + k); return 5; }
            in[L + k] = (uint8_t)yes;
            if (yes) hi = L + k;
        }
        for (int v = L + 64; v < cap; v++) if (in[v]) return 6;
        for (int v = 1; v < 2 * n - 1; v++) if (in[v]) return 7;   /* would contradict Theorem 1 */
        store(n, in, 2 * n - 1, hi);
        double now = (double)time(0);
        if (now - last >= 15) {
            last = now;
            double f = (double)n / N, el = now - t0;
            fprintf(stderr, "n = %d/%d  elapsed %.1f min  about %.1f min left\n", n, N, el / 60, el * (1 / (f * f) - 1) / 60);
        }
    }
    puts("n,size,min,max,holes");
    for (int n = 1; n <= N; n++) {
        printf("%d,%d,%d,%d,", n, S[n].hi - S[n].lo + 1 - S[n].nh, S[n].lo, S[n].hi);
        for (int k = 0; k < S[n].nh; k++) printf(k ? " %d" : "%d", S[n].h[k]);
        putchar('\n');
    }
    fprintf(stderr, "done n <= %d in %.0f s; widest window %d of 63; %lld values needed a full search, %lld holes found below the top zone\n",
            N, (double)time(0) - t0, maxslack, searched, deep);
    return 0;
}
