"""Exact tableau and grouped-position checks for the sampling bound."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod
from random import Random


def partitions(n, top=None):
    if n == 0:
        yield ()
        return
    for r in range(min(n, top or n), 0, -1):
        for a in partitions(n-r, r):
            yield (r,) + a


def children(a):
    for j, r in enumerate(a):
        if j+1 == len(a) or r > a[j+1]:
            yield j, a[:j] + ((r-1,) if r > 1 else ()) + a[j+1:]


@cache
def count(a):
    return sum(count(b) for _, b in children(a)) if a else 1


def test_ratios():
    cases = corners = tails = 0
    for n in range(1, 29):
        for a in partitions(n):
            cases += 1
            b = [x+len(a)-i-1 for i, x in enumerate(a)]
            ratios = []
            sub = dict(children(a))
            for j, x in enumerate(b):
                p = Q(x, n) * prod(1-Q(1, x-y) for y in b if x != y)
                assert p == (Q(count(sub[j]), count(a)) if j in sub else 0)
                ratios.append(p)
                corners += bool(p)
            for t in range(1, len(a)+1):
                assert sum(ratios[-t:]) * n >= sum(a[-t:])
                tails += 1
    print("partitions / removable corners / bottom blocks", cases, corners, tails)


def star(v, i, positions):
    # Negative transposition sum on the natural permutation module.
    result = [0]*len(v)
    for j in positions:
        if j != i:
            for k in range(len(v)):
                result[k] -= v[j if k == i else i if k == j else k]
    return result


def test_variance():
    rng = Random(240122)
    tests = 0
    noncommuting = 0
    for _ in range(150):
        n = rng.randrange(2, 9)
        sizes = [rng.randrange(5) for _ in range(n)]
        if sum(sizes) < 2:
            continue
        B = max(sizes)
        site = [j for j, m in enumerate(sizes) for _ in range(m)]
        N = len(site)
        i = rng.randrange(N)
        u = [rng.randrange(-9, 10) for _ in range(N)]
        full = range(N)
        c = star(u, i, full)
        for m in range(1, n+1):
            energy = trials = 0
            for S in combinations(range(n), m):
                if site[i] not in S:
                    continue
                I = [k for k in full if site[k] in S]
                a = star(u, i, I)
                energy += sum((n*x-m*y)**2 for x, y in zip(a, c))
                trials += 1
                noncommuting += star(c, i, I) != star(a, i, full)
            assert energy <= trials*n*n*6*m*B*B*sum(x*x for x in u)
            tests += 1
    assert noncommuting
    print("conditional second moments / noncommuting draws", tests, noncommuting)


def test_cutoff():
    tested = crossed = 0
    for n in range(2, 24):
        for L in range((n+1)//2, n+1):
            for k in range(1, n//2+1):
                if 2*k > n:
                    continue
                # The exact ratio in Removal section 3. Use 2k/n
                # only in the range where the stated asymptotic holds.
                if 2*(L-k+1) < n:
                    continue
                from math import comb
                assert comb(L, k-1)*n <= 2*k*comb(L, k)
                tested += 1
                crossed += (n-L)*comb(L, k-1)
    print("light-site ratios / cutoff-crossing placements", tested, crossed)


if __name__ == "__main__":
    test_ratios()
    test_variance()
    test_cutoff()
