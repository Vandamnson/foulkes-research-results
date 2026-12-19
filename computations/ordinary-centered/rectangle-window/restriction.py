"""Direct restriction of every allowed monomial at a Vandermonde matrix."""
from itertools import combinations, product
from math import prod, isqrt
from collections import Counter
from functools import cache

P = 1000003
assert __debug__ and all(P % i for i in range(2, isqrt(P)+1))


def compositions(m, n):
    if n == 1:
        yield (m,)
    else:
        for i in range(m+1):
            for more in compositions(m-i, n-1):
                yield (i,)+more


def monomials(n, r, m, length):
    for t in range(length, m//2+1):
        for deg in compositions(m-2*t, t):
            for cols in combinations(range(n), t):
                for parts in product(*(compositions(i+2, r) for i in deg)):
                    yield tuple((j, row) for j, vec in zip(cols, parts)
                                for row, e in enumerate(vec) for _ in range(e))


def test(n, p, r, m, length):
    # C has column j equal to (1,j,...,j^(p-1)). Eliminate 0,...,p-1.
    def lagrange(i, j):
        top = prod(j-h for h in range(p) if h != i)
        bottom = prod(i-h for h in range(p) if h != i)
        assert top % bottom == 0
        return top//bottom

    for j in range(p, n):
        for k in range(p):
            assert sum(lagrange(i, j)*i**k for i in range(p)) == j**k

    @cache
    def eliminate(mon):
        if not mon or mon[0][0] >= p:
            return {mon: 1}
        (i, row), tail = mon[0], mon[1:]
        out = Counter()
        for a, c in eliminate(tail).items():
            for j in range(p, n):
                out[tuple(sorted(a+((j, row),)))] -= c*lagrange(i, j)
        return dict(out)

    basis = {}
    count = 0
    for mon in monomials(n, r, m, length):
        count += 1
        row = {a: c % P for a, c in eliminate(mon).items() if c % P}
        while row:
            k = min(row)
            v = row[k]
            if k not in basis:
                inv = pow(v, -1, P)
                basis[k] = {a: c*inv % P for a, c in row.items()}
                break
            for a, c in basis[k].items():
                z = (row.get(a, 0)-v*c) % P
                if z:
                    row[a] = z
                else:
                    row.pop(a, None)
    rank = len(basis)
    bound = m-n+3*p-2
    print(f"n={n:2d} p={p} X rows={r} M={m} L={length} bound={bound:2d}   rank {rank}/{count}")
    if length > bound:
        assert rank == count and count
    else:
        # Six quartics in two remaining variables cannot be independent.
        assert (n, p, r, m, length) == (3, 1, 1, 4, 1)
        assert rank == 5 and count == 6
    eliminate.cache_clear()


if __name__ == "__main__":
    print("Integer substitutions and ranks modulo", P)
    for args in [(3,1,1,4,1), (4,1,1,4,2), (5,1,2,5,2), (6,1,1,7,3),
                 (7,1,1,8,3), (8,2,2,5,2), (8,2,1,6,3), (9,2,1,7,3),
                 (11,3,1,6,3), (12,3,1,6,2)]:
        test(*args)
