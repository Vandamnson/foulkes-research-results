"""Certify a full Vandermonde orbit of Pluecker ratios at integer matrices.

An equality of rational functions over C would persist at every reduction
of integer data where the displayed denominators are invertible.
"""
from itertools import combinations, permutations
from math import factorial, isqrt
from random import Random

PRIME = 2_147_483_647


def minors(n, p, rng):
    while True:
        cur = {0: 1}
        for i in range(1, p+1):
            row = [rng.randrange(PRIME) for _ in range(n)]
            nxt = {}
            for J in combinations(range(n), i):
                mask = sum(1 << j for j in J)
                nxt[mask] = sum((-1)**(i-1-k) * row[j] * cur[mask ^ (1 << j)]
                                for k, j in enumerate(J)) % PRIME
            cur = nxt
        if 0 not in cur.values():
            return cur


def check(n, p):
    rng = Random(n*100+p)
    det = minors(n, p, rng)
    # Quadruples formed by the cyclic intervals of length four. The
    # incidence signatures of distinct columns differ when n>=5.
    forms = []
    for a in range(n):
        Q = tuple(sorted((a+i) % n for i in range(4)))
        T = tuple(j for j in range(n) if j not in Q)[:p-2]
        forms.append((T, Q))
    assert len({tuple(i in Q for _, Q in forms) for i in range(n)}) == n
    cache = {}

    def ratio(mask, i, j, k, l):
        key = (mask, i, j, k, l)
        if key in cache:
            return cache[key]

        # Order common columns first, and append the two named columns.
        # Their crossings with the common columns cancel in the quotient.
        def delta(x, y):
            return (1 if x < y else -1)*det[mask | (1 << x) | (1 << y)]

        num = delta(i, j)*delta(k, l)
        den = delta(i, k)*delta(j, l)
        value = (num*pow(den, -1, PRIME)) % PRIME
        cache[key] = value
        return value

    # Check also that the signs satisfy the three-term Pluecker relation.
    for T, (i,j,k,l) in forms:
        mask = sum(1 << j for j in T)
        assert (ratio(mask,i,j,k,l)+ratio(mask,i,l,k,j)) % PRIME == 1
    for trial in range(1, 30):
        coeffs = [rng.randrange(PRIME) for _ in forms]
        seen = set()
        for perm in permutations(range(n)):
            value = sum(c*ratio(sum(1 << perm[t] for t in T),
                                perm[i], perm[j], perm[k], perm[l])
                        for c, (T, (i,j,k,l)) in zip(coeffs, forms)) % PRIME
            if value in seen:
                break
            seen.add(value)
        if len(seen) == factorial(n):
            print('rank', n, 'height', p, 'orbit', len(seen), 'trial', trial)
            return len(seen)
    raise AssertionError((n,p))


if __name__ == '__main__':
    assert all(PRIME % i for i in range(2, isqrt(PRIME)+1))
    total = sum(check(n, p) for n in range(5, 9) for p in range(2, n-1))
    print('permutation evaluations on successful trials', total)
