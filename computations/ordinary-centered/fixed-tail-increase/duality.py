"""Small exact tests of the regrouping and permutation-character arguments."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd
from increments import tuples, parts


def rank(q, l, p, r):
    # In the interleaved wedge order (e_i^*, e_i), a whole new pair
    # crosses any earlier entries with positive sign. Divide by r!.
    basis = {}
    count = 0
    for first in combinations(range(q), l):
        for second in combinations(range(q), p):
            count += 1
            free = sorted(set(range(q)).difference(first, second))
            v = {}
            for pair in combinations(free, r):
                a = tuple(sorted(first+pair))
                b = tuple(sorted(second+pair))
                v[a,b] = 1
            while v:
                key = min(v)
                if key not in basis:
                    basis[key] = v
                    break
                w = basis[key]
                u = {k: w[key]*v.get(k, 0)-v[key]*w.get(k, 0)
                     for k in v.keys() | w.keys()}
                content = gcd(*u.values()) or 1
                v = {k: t//content for k, t in u.items() if t}
    return count, len(basis)


def test_regroup():
    stats = Counter()
    for q in range(1, 9):
        for l in range(q):
            for p in range(q):
                for r in range(1, q-max(l,p)+1):
                    if l+p+r > q+1:
                        continue
                    dim, result = rank(q, l, p, r)
                    if l+p+r <= q:
                        assert result == dim
                        stats['injective'] += 1
                        stats['columns'] += dim
                    else:
                        assert result < dim
                        stats['loss one past bound'] += 1
    print('exterior pair powers', dict(sorted(stats.items())))


@cache
def character(n, profile, alt):
    if not profile:
        return {(0,)*n: 1}
    d = profile[0]
    k = profile.count(d)
    part = character(n, profile[k:], alt)
    choices = combinations if alt else combinations_with_replacement
    a = Counter()
    for selected in choices(tuples(d, n), k):
        u = tuple(map(sum, zip(*selected)))
        for v, c in part.items():
            a[tuple(x+y for x, y in zip(u, v))] += c
    return a


@cache
def alternant(n):
    return [(perm, (-1)**sum(perm[i]>perm[j] for i,j in combinations(range(n),2)))
            for perm in permutations(range(n))]


def coeff(profile, shape, alt):
    weights = character(len(shape), profile, alt)
    return sum(sign*weights.get(tuple(x+j-i for i,(x,j) in enumerate(zip(shape,perm))),0)
               for perm,sign in alternant(len(shape)))


def test_duality():
    stats = Counter()
    for n in range(2,5):
        for q in range(2,6):
            for beta in combinations_with_replacement(range(1, q+1), n):
                if len(set(beta)) == n:
                    continue
                comp = tuple(q-x for x in reversed(beta))
                for shape in parts(sum(beta), n, q):
                    dual = tuple(q-x for x in reversed(shape))
                    c = coeff(beta, shape, q%2)
                    assert c >= 0 and c == coeff(comp, dual, 0)
                    stats['odd' if q%2 else 'even'] += 1
                    stats['positive'] += c>0
                    if q%2:
                        stats['twist matters'] += c!=coeff(comp,dual,1)
            character.cache_clear()
    print('complementary weight characters', dict(sorted(stats.items())))


if __name__ == "__main__":
    test_regroup()
    test_duality()
