"""Uniform bounds for small exterior degrees in adjacent-low.txt."""
from collections import defaultdict
from math import comb, lcm
from itertools import product
from fractions import Fraction as F
from functools import cache
from check_small_odd_transfer import partial, shifted_check, small_row

@cache
def sub(h):
    A = [{0: 1}] + [defaultdict(int) for _ in range(h)]
    for j in range(h):
        for s in reversed(range(j + 1)):
            for v, c in A[s].items():
                A[s + 1][v + j] += c
    return A

@cache
def data(h, s):
    W = partial(h)
    L = W[0][0]
    B = defaultdict(F)
    A = sub(h)[s]
    assert sum(A.values()) == comb(h, s)
    c0 = -h * (h - 1) // 2 - s - 1
    mom = [sum((c * ((c0 + j) ** t + (c0 + j + 1) ** t) for j, c in A.items())) for t in range(len(L))]
    for t in range(len(L)):
        B[t] = (-1) ** s * sum((L[u] * comb(u, t) * mom[u - t] for u in range(t, len(L))))
    return B

@cache
def cost(h):
    W = partial(h)
    E = defaultdict(F)
    for d in range(2, h + 1):
        B = W[d - 1]
        for t in range(len(B[0])):
            U = max((abs(sum((B[(j + 1) % d][w] * comb(w, t) for w in range(t, len(B[0])))) + B[j][t]) for j in range(d)))
            E[t] += U * h ** t * 2 ** (h - 1)
    return E

def poly(r, c):
    Z = defaultdict(F)
    for h, sign in [(r, 1), (r - 1, -1)]:
        for s in range((h - c + 1) // 2):
            b = h - 2 * s - c
            a = b - 1
            for t, d in data(h, s).items():
                for j in range(t + 1):
                    u = sign * d * comb(t, j) * b ** (t - j)
                    for v in range(j + 1):
                        Z[v, j - v] += u * comb(j, v) * a ** v * b ** (j - v)
        for t, d in cost(h).items():
            for j in range(t + 1):
                for v in range(j + 1):
                    Z[v, j - v] -= d * comb(t, j) * comb(j, v)
    return Z

def run_small(r):
    period = lcm(*range(2, r + 1))

    @cache
    def direct(q, v, c):
        p = q + v + 1
        M = 2 * p + 1
        L = c * p + q + 1

        def one(h):
            a = small_row(M, h)
            u = h * (M - h) // 2 + 1 - L
            return (a[u] if u >= 0 else 0) - (a[u - 2] if u >= 2 else 0)
        return one(r) - one(r - 1)
    count = 0
    for c in range(r - 1):
        for i, j in product(range(period), repeat=2):
            for a, b in [(i, j)] if i + j + 1 >= r else [(i + period, j), (i, j + period)]:
                for d in range(r - 1):
                    for e in range(r - 1 - d):
                        val = sum(((-1) ** (d + e - x - y) * comb(d, x) * comb(e, y) * direct(a + x * period, b + y * period, c) for x in range(d + 1) for y in range(e + 1)))
                        assert val >= 0, (r, c, a, b, d, e, val)
                        count += 1
    print('Small exterior degree', r, 'exact binomial coefficients', count)
if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for r in [3, 4]:
        run_small(r)
    for r in range(5, 32):
        for c in range(2):
            Z = poly(r, c)
            for swap in (False, True):
                shifted_check(Z, 87, swap)
        print('Both sectors and both shifted bounds passed at r =', r, flush=True)
