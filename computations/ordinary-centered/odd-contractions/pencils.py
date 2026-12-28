"""Construct the skew matrices and invariant four-forms, then check exact ranks."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import comb
import sys
sys.path.insert(0, '../even-gap-transfer')
from transfer import insert, PRIME
from trace import four


def inverse(a):
    return pow(a, -1, PRIME)


def project(n, h, i, k, b, a):
    if i+b != k+a or not (0 <= a <= h):
        return 0
    return comb(n, k)*comb(h, a)*inverse(comb(n+h, i+b)) % PRIME


def skew(n, h):
    ranks = defaultdict(dict)
    for i in range(n+1):
        for b in range(h+1):
            col = {}
            for k in range(max(0, i+b-h), min(n, i+b)+1):
                a = i+b-k
                p = project(n, h, i, k, b, a)
                q = project(n, h, n-k, n-i, b, a)
                coeff = (p-(-1)**(k+i)*comb(n, k)*inverse(comb(n, i))*q) % PRIME
                if coeff:
                    col[k, a] = coeff
            assert insert(ranks[i+b], col), (n, h, i, b)
    return sum(map(len, ranks.values()))


def alternating(n, t):
    @cache
    def entry(I):
        v = sum(t**((j-1)//2)*four(n, j, *I) for j in range(1, n, 2))
        return v.numerator*inverse(v.denominator) % PRIME

    pairs = defaultdict(list)
    for I in combinations(range(n+1), 2):
        pairs[sum(I)].append(I)
    rank = 0
    for h, cols in pairs.items():
        basis = {}
        for I in cols:
            v = {}
            for J in pairs[2*n-h]:
                if set(I).isdisjoint(J):
                    c = entry(tuple(sorted(I+J)))
                    if c:
                        v[J] = (-1)**sum(i > j for i in I for j in J)*c % PRIME
            insert(basis, v)
        rank += len(basis)
    return rank


if __name__ == '__main__':
    counts = Counter()
    print('rank tests modulo', PRIME)
    for n in range(2, 33, 2):
        for h in range(1, 15):
            assert skew(n, h) == (n+1)*(h+1)
            counts['skew matrices'] += 1
    for n in range(4, 33, 2):
        for t in range(1, 10):
            r = alternating(n, t)
            if r == comb(n+1, 2):
                break
        print('n, parameter, rank, dimension', n, t, r, comb(n+1, 2))
        if n == 4:
            assert r == 0
        else:
            assert r == comb(n+1, 2)
            counts['invertible four-form maps'] += 1
    for key, val in sorted(counts.items()):
        print(key, val)
