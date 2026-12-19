"""Check the character bounds by two independent computations.

The centered dimensions use cycle averages. The capped multiplicities and
the profile inputs for the other bounds use multisets and Kostka inversion.
"""
from collections import Counter
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sum-bound"))
from characters import (centered, decompose, interlace, orbits, partitions,
                        plethysm)


@cache
def profile(deg, l, cap, height):
    if deg < 2*l or deg > cap*l:
        return {}
    rows = list(partitions(deg, height))

    def weight(w):
        v = orbits(w, 2, cap)
        return v[l] if l < len(v) else 0

    return decompose(rows, weight)


@cache
def copies(rho, l, cap):
    return profile(sum(rho), l, cap, len(rho)).get(rho, 0)


@cache
def strip(rho, r):
    d = sum(rho)-r
    return tuple(t for t in interlace(rho) if sum(t) == d)


def pair_bound(n, mu):
    # Section 3, including the case with no singleton sites.
    total = edge = 0
    for big in range(4, mu[0]+1, 2):
        for rho in strip(mu, big):
            for e in range(n-1):
                l = n-2-e
                if 2*l <= sum(rho)-e <= (big//2-1)*l:
                    num = sum(copies(t, l, big//2-1) for t in strip(rho, e))
                    total += num
                    if not e:
                        edge += num
    return total, edge


def grid(a, stop, height, end):
    levels = [list(partitions(d, height)) for d in range(stop+1)]
    n = a+1
    diag = plethysm(a, a, levels)
    ms = mt = diag
    count = Counter()
    for r in range(n, end+1):
        source = plethysm(a, r, levels)
        target = plethysm(r, a, levels)
        for rows in levels:
            for mu in rows:
                if not mu:
                    continue
                d = sum(mu)
                c = source[mu]-ms[mu]
                k = target[mu]-mt[mu]
                z = sum(centered(a, t) for t in strip(mu, r))
                assert 0 <= c <= z and 0 <= k
                assert target[mu] >= source[mu]
                count["increments"] += 1
                count["positive_cap"] += (c > 0)
                if r != n:
                    continue
                gain = centered(n, mu)-centered(a, mu)
                loss = sum(centered(a, t) for t in interlace(mu)
                           if d-sum(t) >= n)
                assert target[mu]-source[mu] >= gain-loss
                bound = sum(copies(mu, l, d) for l in range(a))
                extra = copies(mu, a-1, d)
                assert centered(a, mu) <= bound+extra
                markers, edge = pair_bound(n, mu)
                assert gain >= markers >= edge
                count["tails"] += 1
                count["pair_nonzero"] += (markers > 0)
                count["full_support"] += (edge > 0)
                count["extra_nonzero"] += (extra > 0)
                count["beyond_3a"] += (d > 3*a and source[mu] > 0)
                count["negative_first_bound"] += (gain < loss)
        ms, mt = source, target
    print("a=%d b<=%d degree<=%d height<=%d" % (a, end, stop, height),
          dict(sorted(count.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    grid(4, 8, 3, 7)
    grid(5, 12, 4, 8)
    grid(6, 18, 3, 9)
    grid(7, 23, 3, 9)
    grid(8, 26, 2, 11)
