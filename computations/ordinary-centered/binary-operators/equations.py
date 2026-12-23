"""Solve the first-output constraints on symmetrized monomials over Q."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb

assert __debug__


@lru_cache(None)
def basis(d, n):
    if d == 0:
        return ((n,),)
    return tuple((x,) + ys for x in range(n + 1) for ys in tails(d, n-x, 0))


def tails(d, n, lo):
    if d == 0:
        if not n:
            yield ()
        return
    for i in range(lo, n//d + 1):
        for t in tails(d - 1, n - i, i):
            yield (i,) + t


def key(x, ys):
    return (x,) + tuple(sorted(ys))


def elementary(m, d, r):
    # Input basis is the average over the d! permutations of a monomial.
    # Multiplication commutes with averaging, so compute before averaging.
    for h in range(1, min(m+d, r)+1):
        for x, *ys in basis(d, r-h):
            row = Counter()
            for q in range(max(0, h-m), min(h, d)+1):
                for subset in combinations(range(d), q):
                    row[key(x+h-q, [e+(i in subset) for i,e in enumerate(ys)])] += comb(m,h-q)
            yield row


def unipotent(d, r, A, C):
    for x, *ys in basis(d, r-1):
        row = Counter({key(x+1,ys): A-x})
        for i,e in enumerate(ys):
            t = ys.copy()
            t[i] += 1
            row[key(x,t)] += C-e
        yield row


def spectator(k, d, r):
    # Expand (u-x)^k times the product of (u-y_i) without using (6).
    row = Counter()
    for a in range(k+1):
        for b in range(d+1):
            if a+b == r:
                row[(a,)+(0,)*(d-b)+(1,)*b] += (-1)**r * comb(k,a) * comb(d,b)
    return row


def rank(rows):
    pivots = {}
    for row in rows:
        x = {k:Fraction(v) for k,v in row.items() if v}
        while x:
            h = min(x)
            t = x[h]
            if h not in pivots:
                pivots[h] = {k:v/t for k,v in x.items()}
                break
            for k,v in pivots[h].items():
                x[k] = x.get(k,0)-t*v
                if not x[k]:
                    del x[k]
    return len(pivots)


def main():
    quotient = total = allowed = sharp = 0
    for k in range(1,5):
        for m in (k+1, k+3, k+7):
            for d in range(7):
                for r in range(d+3):
                    N = len(basis(d,r))
                    rows = list(elementary(m,d,r))
                    assert N-rank(rows) == int(r<=d)
                    quotient += 1
                    for diff in (-1,0,1):
                        P = m*(k+d-1)-k*d-r+1+diff
                        c = 30
                        A,C = m*c-P-k*d, c-k-d+1
                        assert min(A,C) >= r
                        extra = list(unipotent(d,r,A,C)) if r else []
                        good = r<=d and (r==0 or not diff)
                        assert N-rank(rows+extra) == good
                        total += 1
                        allowed += good
                        if good:
                            assert rank(rows+extra+[spectator(k,d,r)]) == N
                            sharp += 1
    print("coefficient quotients by exact rank",quotient)
    print("systems after the unipotent equations",total)
    print("one-dimensional systems",allowed)
    print("sharpness tests by another free argument",sharp)


if __name__ == "__main__":
    main()
