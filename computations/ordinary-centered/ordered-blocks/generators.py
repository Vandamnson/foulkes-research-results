"""Evaluate the one-marker formula of Direct-blocks.md on small exterior sites."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from fractions import Fraction

assert __debug__


def ordered(q, sites):
    sign = 1
    for j, x in enumerate(sites):
        if (x.bit_count()+q) % 2:
            for y in sites[:j]:
                if y == x:
                    return 0, ()
                if y > x and (y.bit_count()+q) % 2:
                    sign = -sign
    return sign, tuple(sorted(sites))


def clean(poly):
    return {term: c for term, c in poly.items() if c}


@cache
def generator(q, s, w, marker):
    # Move each mean in the ordered product immediately before its
    # matching omega. A mean times its own omega gives the full volume.
    n = w+1
    fixed = sum(1 << j for j in marker)
    other = [j for j in range(q) if j not in marker]
    out = Counter()
    for omissions in product(range(n), repeat=len(other)):
        sites = [fixed]*n
        for i, slot in zip(other, omissions):
            for v in range(n):
                if v != slot:
                    sites[v] |= 1 << i
        if min(x.bit_count() for x in sites) < s:
            continue
        exp = q*w*len(marker)+w*sum(marker)+sum(omissions)
        for j, site in enumerate(sites):
            exp += q*(w-j)*site.bit_count()
            # Reorder exterior letters from letter-major to site-major.
            for i in range(q):
                if site >> i & 1:
                    exp += sum((u >> (i+1)).bit_count() for u in sites[:j])
        sign, key = ordered(q, sites)
        if sign:
            out[key] += sign*(-1)**exp
    return clean(out)


def derivative(q, s, poly, letter):
    out = Counter()
    for sites, c in poly.items():
        exp = 0
        for j, site in enumerate(sites):
            if site.bit_count() > s and site >> letter & 1:
                changed = sites[:j]+(site ^ (1 << letter),)+sites[j+1:]
                delta = (site & ((1 << letter)-1)).bit_count()
                sign, key = ordered(q, changed)
                if sign:
                    out[key] += c*sign*(-1)**(exp+delta)
            exp += q+site.bit_count()
    return clean(out)


def top(q, poly):
    out = Counter()
    full = (1 << q)-1
    for sites, c in poly.items():
        if sites[-1] == full:
            out[sites[:-1]] += c*sites.count(full)
    return clean(out)


def check():
    cases = arrows = normalizations = 0
    for q, s in [(4, 2), (5, 2), (6, 2), (6, 3), (7, 3)]:
        for w in range(1, 4):
            ratios = set()
            for size in range(s):
                for marker in combinations(range(q), size):
                    v = generator(q, s, w, marker)
                    assert v
                    for i in range(q):
                        lhs = derivative(q, s, v, i)
                        if i in marker:
                            small = tuple(j for j in marker if i != j)
                            rhs = {t: (-1)**marker.index(i)*c for t, c
                                   in generator(q, s, w, small).items()}
                            assert lhs == rhs, (q, s, w, marker, i)
                        else:
                            assert not lhs
                        arrows += 1
                    h = top(q, v)
                    if w == 1:
                        assert not h
                    else:
                        old = generator(q, s, w-1, marker)
                        assert set(h) == set(old)
                        ratios.update(Fraction(h[t], old[t]) for t in old)
                    cases += 1
            if w > 1:
                assert len(ratios) == 1 and 0 not in ratios
                normalizations += 1
    print("Nonzero one-marker generators", cases)
    print("Simultaneous contraction identities", arrows)
    print("Top derivatives with a common nonzero ratio", normalizations)


if __name__ == "__main__":
    check()
