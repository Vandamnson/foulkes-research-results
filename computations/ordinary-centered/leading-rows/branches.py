"""Small exact signed character checks for the branch construction.

Evaluate a skew Schur character on a permutation using Jacobi--Trudi.
For the detached strip compare its signed invariant dimension with an
independent enumeration of color histograms and their stabilizers.
"""
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import factorial, prod


def shapes(d, width):
    for x in combinations_with_replacement(range(width + 1), d):
        yield x[::-1]


@lru_cache(None)
def complete(cycles, m):
    if m < 0:
        return 0
    # Generating series prod_c (1 - t^c)^(-1).
    counts = [1] + [0]*m
    for c in cycles:
        for i in range(c, m+1):
            counts[i] += counts[i-c]
    return counts[m]


@lru_cache(None)
def signs(d):
    return tuple((p, (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:]))
                 for p in permutations(range(d)))


@lru_cache(None)
def skew(top, base, cycles):
    return sum(s * prod(complete(cycles, top[i]-base[j]+j-i)
                        for i, j in enumerate(p))
               for p, s in signs(len(top)))


@lru_cache(None)
def cycles(n):
    out = []
    for p in permutations(range(n)):
        seen, row = set(), []
        for i in range(n):
            if i in seen:
                continue
            count = 0
            while i not in seen:
                seen.add(i)
                count += 1
                i = p[i]
            row.append(count)
        out.append(tuple(sorted(row)))
    return tuple(out)


@lru_cache(None)
def group(positions):
    return tuple(tuple(sorted(sum(data, ())))
                 for data in product(*(cycles(n) for n in positions)))


@lru_cache(None)
def multiplicity(top, base, positions, parity):
    G = group(positions)
    assert len(G) == prod(factorial(n) for n in positions)
    total = sum(skew(top, base, c) * (-1)**(parity*(sum(c)-len(c))) for c in G)
    assert total >= 0 and total % len(G) == 0
    return total//len(G)


@lru_cache(None)
def refine(positions, cost):
    result = []
    for lists in product(*(combinations_with_replacement(range(cost+1), n)
                           for n in positions)):
        if sum(map(sum, lists)) == cost:
            result.append(tuple(sorted(x.count(c) for x in lists for c in set(x))))
    return tuple(result)


def detached():
    total = nonzero = repeated = 0
    for rank in (1, 2, 3):
        for top in shapes(rank, 3):
            for base in shapes(rank, 3):
                if not all(x >= y for x, y in zip(top, base)):
                    continue
                for cost in (0, 1, 2, 3):
                    # Touching at the corner is allowed.
                    new_top = (top[0] + cost,) + top
                    new_base = (top[0],) + base
                    for pos in ((2,), (2, 1), (3, 2), (2, 2, 1), (4,)):
                        for eps in (0, 1):
                            count = multiplicity(new_top, new_base, pos, eps)
                            ways = [multiplicity(top, base, sub, eps)
                                    for sub in refine(pos, cost)]
                            assert sum(ways) == count
                            total += 1
                            nonzero += int(count > 0)
                            repeated += int(sum(z > 0 for z in ways) > 1)
    assert repeated
    print("Detached strips, positive multiplicities, multiple refinements",
          total, nonzero, repeated)


def terminal():
    count = 0
    for n in range(1, 6):
        for mu in shapes(n, 3):
            for j in (0, 1, 2, 3):
                R = mu[0] + j
                top = (R,)+mu
                branches = [x for x in product(*(range(y, z+1)
                            for z, y in zip(top, top[1:])))
                            if sum(x) == sum(mu) + j]
                assert all(sum(top)-sum(x) == R-j for x in branches)
                for c in sorted(set(cycles(n))):
                    expected = complete(c, j)*skew(mu, (0,)*n, c)
                    assert sum(skew(x, (0,)*n, c) for x in branches) == expected
                    count += 1
    print("Terminal restrictions on cycle types", count)


if __name__ == "__main__":
    detached()
    terminal()
