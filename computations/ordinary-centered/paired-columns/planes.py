"""Exact balance, normal supports, column splitting and dimension checks."""
from itertools import combinations_with_replacement, permutations, product
from math import comb, prod
from random import Random

assert __debug__


def monomials(p, m):
    return {tuple(w.count(i) for i in range(p))
            for w in combinations_with_replacement(range(p), m)}


def planes(p, m):
    basis = monomials(p, m)
    powers = [e for e in basis if max(e) == m]
    assert len(powers) == p
    # A root operator cannot have an entry between different pure powers.
    for u, v in permutations(powers, 2):
        assert sum(abs(x-y) for x, y in zip(u, v)) > 2
    rest = basis.difference(powers)
    cycles = []
    while rest:
        e = min(rest)
        cycle = sorted({e[i:] + e[:i] for i in range(p)})
        cycles.append(cycle)
        rest.difference_update(cycle)
    # Track p times the diagonal trace. Every partial Fourier selection
    # then contributes m times its size to each diagonal entry.
    used, size, diagonal = 0, 0, [0] * p
    for height in range(1, len(basis) + 1):
        while height - size > p:
            cycle = cycles[used]
            used += 1
            size += len(cycle)
            for e in cycle:
                diagonal = [x + p * y for x, y in zip(diagonal, e)]
        take = height - size
        assert 0 <= take <= p
        assert all(x + m * take == height * m for x in diagonal)
    return len(basis)


def normal(p):
    d = p + 1
    support = {e for e in monomials(p, d) if max(e) < d - 1}
    assert len(support) == comb(2*p, d) - p*p
    # Only the identity permutation fixes all these basis lines.
    assert sum(all(tuple(e[i] for i in perm) == e for e in support)
               for perm in permutations(range(p))) == 1
    # Test diagonal d-th roots by direct enumeration of exponents.
    assert sum(all(sum(a*b for a, b in zip(w, e)) % d == 0 for e in support)
               for w in product(range(d), repeat=p)) == d
    return len(support)


def numerator(row):
    return prod(row[i] - row[j] + j - i for j in range(len(row))
                for i in range(j))


def split(rng, h, q, j):
    p = h + q
    d = h + 1
    a = comb(d - j + h - 1, h - 1)
    assert comb(p + 1 - j + p - 1, p - 1) >= a
    # A multiple of p is used to test the integer split only.
    width = p * rng.randrange(1, 5)
    divisor = rng.randrange(2, 20)
    counts = [rng.randrange(1000) for _ in range(a)]
    fixed = [width * (((divisor-1)*x)//(divisor*width)) for x in counts]
    row = [sum(counts[i:]) for i in range(a)]
    xi = [row[i] - sum(fixed[i:]) for i in range(a)]
    assert (sum(row)-sum(xi))*(p+1-j) % p == 0
    assert divisor * sum(xi) >= sum(row)
    assert divisor * sum(xi) < sum(row) + divisor * width * a*(a+1)//2
    assert numerator(xi) * divisor**comb(a, 2) >= numerator(row)


if __name__ == "__main__":
    print("balanced dimensions", sum(planes(p, m) for p in range(2, 9)
                                     for m in range(2, 9)))
    print("normal dimensions", [normal(p) for p in range(3, 7)])
    rng = Random(125)
    trials = 0
    for h, q in product(range(1, 6), range(1, 7)):
        p = h + q
        assert comb(2*p-1, p) - p >= comb(2*h-1, h)
        assert p == 2 or comb(2*p, p+1) - p*p - comb(2*h, h+1) + 1 > 0
        for j in range(2, min(h+1, p-1)+1):
            for _ in range(20):
                split(rng, h, q, j)
                trials += 1
    print("Weyl split checks", trials)
