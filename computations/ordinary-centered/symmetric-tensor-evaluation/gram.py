"""Exact complex Gaussian moments by expansion in two alphabets.

The direct integrals use E z^i conjugate(z)^j = [i=j] i!, independent
across entries. Test words are right-highest polynomials and some of
their row lowerings. Coefficients, unnormalized norms and moments are
integers.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from math import factorial, prod


def add(x, y):
    return tuple(u+v for u, v in zip(x, y))


def multiply(f, g):
    ans = Counter()
    for x, a in f.items():
        for y, b in g.items():
            ans[add(x, y)] += a*b
    return {x: a for x, a in ans.items() if a}


def minor(n, k):
    terms = {}
    for p in permutations(range(k)):
        x = tuple(int(i < k and j == p[i]) for i, j in product(range(n), repeat=2))
        terms[x] = (-1)**sum(y > z for i, y in enumerate(p) for z in p[i+1:])
    return terms


@lru_cache(None)
def weight(x):
    return prod(factorial(i) for i in x)


def norm2(f):
    return sum(a*a*weight(x) for x, a in f.items())


def move(f, pairs):
    out = Counter()
    for x, a in f.items():
        for i, j in pairs:
            if x[j]:
                t = list(x)
                t[i] += 1
                t[j] -= 1
                out[tuple(t)] += a*x[j]
    return {x: a for x, a in out.items() if a}


def integral(f, factors):
    # Integrate |f|^2 times a product of pairs z_i * conjugate(z_j).
    # The exponent of the conjugated word is determined by the first
    # word and factors, avoiding a quadratic expansion of |f|^2.
    total = 0
    for x, a in f.items():
        x1, y = list(x), list(x)
        for i, j in factors:
            x1[i] += 1
            y[i] += 1
            y[j] -= 1
        b = f.get(tuple(y), 0)
        if b:
            total += a*b*weight(tuple(x1))
    return total


def test(n, f):
    assert f
    checks = 0
    norm = norm2(f)
    for col in (True, False):
        def index(i, j):
            return j*n+i if col else i*n+j
        sums = {tuple(sum(x[index(i, j)] for j in range(n)) for i in range(n))
                for x in f}
        assert len(sums) == 1
        w = sums.pop()
        for i, j in product(range(n), repeat=2):
            pairs = [(index(i, a), index(j, a)) for a in range(n)]
            square = sum(integral(f, [(s, t), (v, u)])
                         for s, t in pairs for u, v in pairs)
            if i == j:
                mean = sum(integral(f, [p]) for p in pairs)
                assert mean == (w[i]+n)*norm
                assert square == (w[i]+n)*(w[i]+n+1)*norm
            else:
                moved = move(f, pairs)
                if col and i < j:
                    assert not moved
                assert square == norm2(moved)+(w[i]+n)*norm
            checks += 1
    return checks


def main():
    checks = polynomials = 0
    for n in range(2, 6):
        for lengths in ((1,), (2,), (1, 2), (2, 2), (n,), (1, n), (1, 1, 2)):
            f = {(0,)*(n*n): 1}
            for k in lengths:
                f = multiply(f, minor(n, k))
            for i in range(n):
                g = f if i == 0 else move(f, [(i*n+a, a) for a in range(n)])
                if g:
                    checks += test(n, g)
                    polynomials += 1
    print("Polynomials tested", polynomials)
    print("Row and column moments tested", checks)


if __name__ == "__main__":
    main()
