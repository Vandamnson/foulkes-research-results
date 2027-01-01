"""Exact tests of the translation complex with a middle interval.

All computations use the Python standard library only. Small grid
profiles exercise the formulas, not a numerical onset of the theorem.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import gcd


def rank(columns):
    """Sparse, fraction-free column reduction over Q."""
    pivots = {}
    for x in columns:
        while x:
            k = max(x)
            if k not in pivots:
                pivots[k] = x
                break
            y = pivots[k]
            g = gcd(x[k], y[k])
            a, b = y[k]//g, x[k]//g
            x = {i: a*v for i, v in x.items()}
            for i, v in y.items():
                x[i] = x.get(i, 0)-b*v
                if x[i] == 0:
                    del x[i]
    return len(pivots)


@lru_cache(None)
def basis(n, l, u):
    letters = [(i, d-i) for d in range(l, u+1) for i in range(d+1)]
    out = defaultdict(list)
    for term in combinations_with_replacement(sorted(letters), n):
        out[(sum(i for i, j in term), sum(j for i, j in term))].append(term)
    return dict(out)


def derivative(term, l, k):
    out = Counter()
    for r, (i, j) in enumerate(term):
        if i+j > l and (i, j)[k] > 0:
            nxt = (i-(k == 0), j-(k == 1))
            t = tuple(sorted(term[:r]+(nxt,)+term[r+1:]))
            out[t] += (i, j)[k]
    return out



@lru_cache(None)
def cohomology(n, l, u, r, s):
    weight = basis(n, l, u)
    C0 = weight.get((r, s), [])
    C1 = [weight.get((r-1, s), []), weight.get((r, s-1), [])]
    C2 = weight.get((r-1, s-1), [])
    A = [{(k, y): v for k in range(2)
          for y, v in derivative(t, l, k).items()} for t in C0]
    B = {(k, t): {y: (-1 if k == 0 else 1)*v
                  for y, v in derivative(t, l, 1-k).items()}
         for k in range(2) for t in C1[k]}
    for col in A:
        u0 = Counter()
        for t, v in col.items():
            for y, w in B[t].items():
                u0[y] += v*w
        assert not any(u0.values())
    r0, r1 = rank(A), rank(B.values())
    return (len(C0)-r0, len(B)-r0-r1, len(C2)-r1)


@lru_cache(None)
def multiplicities(n, l, u, r, s):
    h = cohomology(n, l, u, r, s)
    hh = cohomology(n, l, u, r+1, s-1)
    vals = tuple(a-b for a, b in zip(h, hh))
    assert min(vals) >= 0
    return vals


def euler(h):
    return h[0]-h[1]+h[2]


def split_terms(n, cap, l, u, max_d):
    """Euler weight profiles when only the middle interval differentiates."""
    outside = sorted((i, d-i) for d in range(cap+1) for i in range(d+1)
                     if not l <= d <= u)
    terms = defaultdict(Counter)
    for r in range(n+1):
        for t in combinations_with_replacement(outside, r):
            deg = tuple(sorted(i+j for i, j in t))
            if sum(deg)+(n-r)*l > max_d:
                continue
            wt = (sum(i for i, j in t), sum(j for i, j in t))
            terms[deg][wt] += 1
    return terms


@lru_cache(None)
def margin(n, low, up, out, r, s):
    """Pieri plus the upper margin on every supporting lowered-cap term."""
    L = n-len(out)
    d = r+s-sum(out)
    if L == 0:
        return False
    for second in range(min(d//2, s)+1):
        first = d-second
        if first > r:
            continue
        for k in range(L+1):
            N = k*(low-1)+(L-k)*up
            if N >= d+first:
                continue
            for h, j in product(range(2), repeat=2):
                H, J = first-h, second-j
                if H < J or J < 0:
                    continue
                if k*min(H, low-1)+(L-k)*min(H, up) >= H+J:
                    return False
    return True


def complex_checks():
    ct = Counter()
    for n in range(1, 5):
        for cap in range(2, 7):
            max_d = min(n*cap+2, 10)
            for l in range(1, cap+1):
                for u in range(l, cap+1):
                    outside = split_terms(n, cap, l, u, max_d)
                    for d in range(max_d+1):
                        for s in range(1+d//2):
                            r = d-s
                            h = multiplicities(n, 0, cap, r, s)
                            if n*cap >= d+r:
                                assert h[1:] == (0, 0)
                                ct["upper"] += 1
                            tgt = 0
                            for out, weights in outside.items():
                                prof = [0, 0, 0]
                                t = n-len(out)

                                for (i, j), m in weights.items():
                                    for z, sign in [(0, 1), (1, -1)]:
                                        C = cohomology(t, l, u, r-i+z, s-j-z)
                                        for q in range(3):
                                            prof[q] += sign*m*C[q]
                                assert min(prof) >= 0
                                tgt += euler(prof)
                                if margin(n, l, u, out, r, s):
                                    assert prof[1:] == [0, 0]
                                    ct["resolved"] += 1
                                    ct["resolved nonzero"] += (prof[0] > 0)
                                ct["higher outside sufficient test"] += any(prof[1:])
                            assert tgt == euler(h)
                            ct["splits"] += 1
    print("translation dimensions and Euler identities", dict(ct))



if __name__ == "__main__":
    complex_checks()
