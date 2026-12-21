"""Actual character checks for the multiset bound and rectangle multiplication."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import decompose, orbits, partitions


@cache
def full(n, d):
    # We restrict to weights of length at most four. All dominating
    # partitions have at most the same length, so inversion stays exact.
    shapes = list(partitions(n*d, min(n, 4)))
    def value(w):
        coeff = orbits(w, d, d)
        return coeff[n]
    return decompose(shapes, value)


def dim(w, n):
    w = w+(0,)*(n-len(w))
    return prod(Q(w[i]-w[j]+j-i, j-i) for i, j in combinations(range(n), 2))


def top(a, rect, h):
    return tuple(x+(rect if i < h else 0) for i, x in
                 enumerate(a+(0,)*max(0, h-len(a))))


if __name__ == "__main__":
    source = Counter()
    for n in range(2, 8):
        for d in range(2, 8):
            if n*d > 25:
                continue
            for w, s in full(n, d).items():
                for t in range(2, len(w)+1):
                    w0 = w[1:t]
                    multisets = sum(orbits(w0, 1, sum(w0))[:n+1])
                    lower = dim(w[t:], n)
                    assert 0 <= s <= lower*multisets
                    source["bounds"] += 1
                    source["positive"] += s > 0
                    source["tail"] += s > 0 and t < len(w)
                    source["largeP"] += s > 0 and prod(1+Q(i, n) for i in w0) >= n
    products = Counter()
    for d in (2, 3, 4, 5):
        for i in range(1, 5):
            for mult in range(1, 5):
                sites = mult*i
                if (sites+1)*d > 26:
                    continue
                rect = (d*mult,)*i
                if full(sites, d)[rect] == 0:
                    products["absent"] += 1
                    continue
                for n in range(1, 26//d-sites+1):
                    new = full(sites+n, d)
                    for w, old in full(n, d).items():
                        if not old:
                            continue
                        up = top(w, d*mult, i)
                        assert new[up] >= old
                        products["injections"] += 1
                        products["nontrivial"] += i > 1
                        products["strict"] += new[up] > old
    raised = 0
    for i in (1, 2, 3, 4):
        for mult in (1, 2, 3, 4):
            for d in (2, 3, 4):
                n = mult*i
                if n*(d+2) > 26:
                    continue
                a = full(n, d)[(d*mult,)*i]
                b = full(n, d+2)[((d+2)*mult,)*i]
                assert b >= a
                raised += a > 0
    assert all(source.values()) and min(products.values()) > 0
    print("Multiset bounds, positive sources, positive with lower rows, positive above threshold:",
          *(source[x] for x in ("bounds", "positive", "tail", "largeP")))
    print("Positive-source injections, height above one, strict gains, missing rectangles skipped:",
          *(products[x] for x in ("injections", "nontrivial", "strict", "absent")))
    print("Degree raises by two with positive initial multiplicity:", raised)
