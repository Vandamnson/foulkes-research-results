"""Construct the pulled-back contractions in the monomial bases and test ranks."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb

PRIME = 1000003


def insert(basis, col):
    while col:
        i = min(col)
        if i not in basis:
            inv = pow(col[i], -1, PRIME)
            basis[i] = {j: a*inv % PRIME for j, a in col.items()}
            return True
        t = col[i]
        for j, v in basis[i].items():
            u = (col.get(j, 0)-t*v) % PRIME
            if u:
                col[j] = u
            else:
                col.pop(j, None)
    return False


def matrices(s, x, d):
    y = x+d
    L = x+y
    assert d > 0 and d % 2 == 0
    # W_i maps to sum F_r V_(i-r), in the bases dual to plain monomials.
    @cache
    def entry(i, j):
        a = Counter()
        for r in range(s+1):
            h = i-r
            t = j-(L-1-h)
            if 0 <= h < L and 0 <= t <= s:
                a[tuple(sorted((r, t)))] += (-1)**h*comb(L-1, h)
        return {k: v for k, v in a.items() if v}

    @cache
    def pf(T):
        if not T:
            return {(): 1}
        a = Counter()
        for j in range(1, len(T)):
            b = pf(T[1:j]+T[j+1:])
            for u, r in entry(T[0], T[j]).items():
                for v, t in b.items():
                    a[tuple(sorted(u+v))] += (-1)**(j-1)*r*t
        return {k: v for k, v in a.items() if v}

    for e in range(max(0, x-1), x+2):
        cols = comb(L+s, y)*comb(e+s, s)
        rows = comb(L+s, x)*comb(e+d+s, s)
        if min(cols, rows) > 2400:
            continue
        basis = {}
        for I in combinations(range(L+s), y):
            terms = []
            for indices in combinations(range(y), d):
                T = tuple(I[i] for i in indices)
                J = tuple(i for i in I if i not in T)
                sign = (-1)**(sum(indices)-d*(d-1)//2)
                terms.extend((J, mon, sign*val) for mon, val in pf(T).items())
            for alpha in combinations_with_replacement(range(s+1), e):
                v = {(J, tuple(sorted(mon+alpha))): t % PRIME for J, mon, t in terms
                     if t % PRIME}
                insert(basis, v)
        rank = len(basis)
        assert rank == min(cols, rows)
        assert e != x or rank == cols == rows
        yield e, cols, rows, rank


def main():
    count = 0
    print("s x d | degree, columns, rows, rank modulo", PRIME)
    for s, x, d in [(0, 2, 4), (1, 3, 2), (2, 0, 4), (2, 2, 2), (2, 2, 4),
                    (3, 1, 4), (3, 2, 2), (4, 1, 2), (5, 1, 2), (1, 1, 6)]:
        results = list(matrices(s, x, d))
        assert any(e == x for e, *_ in results)
        print(s, x, d, results)
        count += len(results)
    print("full rank matrices", count)


if __name__ == "__main__":
    main()
