"""Separate the principal, correction and cap terms against ordinary traces."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-extras"))
from characters import oracle, contracted, correction, reference, splits, parts
assert __debug__


@cache
def sites(cu, cm, s, t, v, i, P, R, gain):
    # Newton identities on the union of all allowed sites. Zero-color
    # sites have cap cu. Occupied auxiliary sites have cap cm.
    if min(s, t, v, i) < 0:
        return 0
    if not s+t:
        return int(not (v+i+sum(P)+sum(R)))
    size = t or s
    out = 0
    for j in range(1, size+1):
        sign = 1 if t or j % 2 else -1
        ns, nt = (s, t-j) if t else (s-j, 0)
        for p, p0 in splits(P, j):
            for h, h0 in splits(R, j):
                cap = (cm if p+h else cu)-int(t == 0)+h-p
                for a in range(min(v//j, cap)+1):
                    first = int(gain and t > 0 and a+p+h == 0)
                    for b in range(first, min(i//j, cap-a)+1):
                        out += sign*sites(cu, cm, ns, nt, v-a*j, i-b*j, p0, h0, gain)
    assert out >= 0 and out % size == 0
    return out//size


def one(n, c, d, L, M, Q, gamma):
    g0 = g1 = d0 = d1 = 0
    k = n+1-L
    for (s, t, v, i, P), coef in contracted(L, k, M, Q, gamma, 0):
        val = coef*sites(c, c, s, t, v, i, P, (), True)
        if t == k and sum(P) == sum(gamma):
            g0 += val
        else:
            g1 += val
    for (s, t, v, i, P), coef in contracted(L, k-1, M, Q, gamma, 0):
        x, y, z = (sites(h, l, s, t, v, i, P, (), False)
                   for h, l in ((c, c), (c+d, c), (c+d, c+d)))
        d0 += coef*(y-x)
        d1 += coef*(z-y)
    return g0, g1, d0, d1


def two(a, b, M, Q, gamma, mu):
    g, c = b-a, a-2
    top = (3,)*g+mu
    tail = (M+3, Q+3)+tuple(j+3 for j in gamma)+(3,)*(a-3-len(gamma)-len(mu))
    tail += tuple(3-j for j in reversed(mu))
    lam = (a*b-sum(tail),)+tail
    assert len(lam) == a and lam[0] >= lam[1]
    base = extra = principal = roots = 0
    for (v, i, P, R), coef in correction(M, Q, gamma, mu, True):
        x = sites(c+g, c, a, 0, v, i, P, R, False)
        y = sites(c+g, c+g, a, 0, v, i, P, R, False)
        base += coef*x
        extra += coef*(y-x)
    for (v, i, P, R), coef in correction(M, Q, gamma, top, True):
        val = coef*sites(c, c, b, 0, v, i, P, R, False)
        if sum(P)+sum(R) == sum(gamma)+sum(top):
            principal += val
        else:
            roots += val
    assert reference(lam, a, b) == base+extra, (lam, base, extra)
    assert reference(lam, b, a) == principal+roots, (lam, principal, roots)
    return base, extra, principal, roots


def main():
    stats = Counter()
    for n, c, d in [(5, 5, 2), (6, 6, 1), (7, 6, 3)]:
        for L in range(4, n+1):
            for m in range(1, 4):
                for gam in parts(m):
                    if len(gam) > L-3 or L-m < 1:
                        continue
                    for Q in range(gam[0], 4):
                        for M in range(Q, min(9, (n*c-L-m-Q)//2)+1):
                            key = (L, M, Q, gam)
                            g0, g1, d0, d1 = one(n, c, d, *key)
                            val = oracle(n, c, *key)
                            assert g0+g1 == oracle(n+1, c, *key)-val >= 0
                            assert d0+d1 == oracle(n, c+d, *key)-val
                            stats["one-column steps"] += 1
                            stats["G corrections nonzero"] += g1 != 0
                            stats["D0 nonzero"] += d0 != 0
                            stats["D1 nonzero"] += d1 != 0
                            stats["G terms with opposite signs"] += g0*g1 < 0
        sites.cache_clear()
        contracted.cache_clear()
    for a, b in [(4, 5), (5, 6), (6, 7)]:
        for gam, mu in [((), ()), ((1,), ()), ((2,), ()), ((), (1,)),
                        ((1,), (1,)), ((1,1), ()), ((), (2,))]:
            if len(gam)+len(mu) > a-3:
                continue
            for Q in range(max(1, max(gam, default=0)), 4):
                for M in range(Q, min(8, (a*b-3*a-Q-sum(gam)+sum(mu))//2)+1):
                    x, y, z, w = two(a, b, M, Q, gam, mu)
                    stats["larger odd pairs"] += 1
                    stats["larger odd both colors"] += bool(gam and mu)
                    stats["larger odd new marked sites nonzero"] += y != 0
                    stats["larger odd target corrections nonzero"] += w != 0
                    stats["larger odd source positive"] += x+y > 0
        sites.cache_clear()
    for name, value in sorted(stats.items()):
        print(name, value)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
