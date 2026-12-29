"""Exact span of projected orbit vectors for a selection of small cuts."""
from functools import lru_cache
from itertools import combinations, permutations
from math import factorial
from random import Random

prime = 1000003
rng = Random(402037)


def orbits(n, k):
    # Set partitions into unordered blocks of equal size.
    def visit(left, blocks):
        if not left:
            yield tuple(blocks)
            return
        for rest in combinations(left[1:], k - 1):
            block = (left[0],) + rest
            remaining = tuple(x for x in left if x not in block)
            yield from visit(remaining, blocks + [block])
    yield from visit(tuple(range(n * k)), [])


@lru_cache(None)
def signed_perms(size):
    return [(perm, (-1)**sum(x > y for i, x in enumerate(perm) for y in perm[i + 1:]))
            for perm in permutations(range(size))]


def project(blocks, groups):
    terms = {blocks: 1}
    for positions, alternate in groups:
        if len(positions) < 2:
            continue
        new = {}
        for perm, sign in signed_perms(len(positions)):
            sigma = dict(zip(positions, (positions[i] for i in perm)))
            for word, value in terms.items():
                v = tuple(sorted(tuple(sorted(sigma.get(i, i) for i in b)) for b in word))
                new[v] = new.get(v, 0) + (sign if alternate else 1) * value
        terms = {w: v for w, v in new.items() if v}
        if not terms:
            break
    return terms


def check(n, k, d, s):
    assert d >= k and d % 2 == 0 and s * (d + 1) >= n * k
    words = list(orbits(n, k))
    index = {w: i for i, w in enumerate(words)}
    expect = factorial(k * n) // (factorial(k)**n * factorial(n))
    assert len(index) == expect
    basis = {}
    positions = list(range(n * k))
    for _ in range(4000):
        groups = [([], j < d) for j in range(d + s)]
        for pos in positions:
            possible = [g for g in groups if len(g[0]) < (n if g[1] else 4)]
            rng.choice(possible)[0].append(pos)
        coeffs = project(rng.choice(words), groups)
        v = {index[a]: b % prime for a, b in coeffs.items() if b % prime}
        while v:
            pivot = max(v)
            if pivot not in basis:
                unit = pow(v[pivot], -1, prime)
                basis[pivot] = {j: x * unit % prime for j, x in v.items()}
                break
            factor = v[pivot]
            for j, x in basis[pivot].items():
                y = (v.get(j, 0) - factor * x) % prime
                if y:
                    v[j] = y
                else:
                    v.pop(j, None)
        if len(basis) == expect:
            break
    print((n, k, d, s), "rank", len(basis), "required", expect)
    assert len(basis) == expect


for params in ((3, 2, 2, 2), (4, 2, 2, 3), (3, 3, 4, 2), (2, 4, 4, 2)):
    check(*params)
