"""Exact pair-module ranks and comparison with full site relations."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "moment-deformation"))
from layers import lists, distinct


def insert(row, basis):
    while row:
        col = min(row)
        if col not in basis:
            basis[col] = row
            return
        w = basis[col]
        t = gcd(row[col], w[col])
        a, b = w[col]//t, row[col]//t
        out = {j: a*x for j, x in row.items()}
        for j, x in w.items():
            out[j] = out.get(j, 0)-b*x
        g = gcd(*out.values())
        row = {j: x//g for j, x in out.items() if x}


@cache
def weak(total, h):
    if h == 1:
        return ((total,),)
    return tuple((i,)+v for i in range(total+1) for v in weak(total-i, h-1))


@cache
def size_character(degrees, h):
    if not degrees:
        return Counter({(0,)*h: 1})
    out = Counter()
    for w, c in size_character(degrees[1:], h).items():
        for u in weak(degrees[0], h):
            out[tuple(x+y for x, y in zip(w, u))] += c
    return out


def pairs(degrees, h):
    """All two-minor multiples on each pair including slot zero."""
    dims = size_character(degrees, h).copy()
    minors = tuple(combinations(range(h), 2))
    bases = defaultdict(dict)
    r = degrees[0]
    for i in range(1, len(degrees)):
        smaller = list(degrees)
        smaller[0] -= 2
        smaller[i] -= 2
        for v in product(*(weak(d, h) for d in smaller)):
            for edges in combinations_with_replacement(minors, 2):
                row = Counter()
                for flips in product(range(2), repeat=2):
                    w = [list(z) for z in v]
                    for edge, flip in zip(edges, flips):
                        w[0][edge[flip]] += 1
                        w[i][edge[1-flip]] += 1
                    row[tuple(map(tuple, w))] += (-1)**sum(flips)
                wt = tuple(map(sum, zip(*w)))
                insert({c: x for c, x in row.items() if x}, bases[wt])
    for w, mat in bases.items():
        dims[w] -= len(mat)
    expected = size_character((sum(degrees)-len(degrees)+1,)+(1,)*(len(degrees)-1), h)
    if r == 2:
        assert dims.total() == 21 and expected.total() == 20
    else:
        assert dims == expected
    print(degrees, h, 'ambient quotient predicted',
          size_character(degrees, h).total(), dims.total(), expected.total())


def profile_id(word):
    degrees = tuple(sorted((sum(v) for v in word), reverse=True))
    return len(word), -sum(x*x for x in degrees), degrees


def full(a, wt):
    # Direct reduction of the site rows before eliminating high generators.
    d = sum(wt)
    words = list(lists(wt))
    basis = {}
    dims = Counter()
    for w in words:
        if all(sum(z) >= 2 for z in w):
            dims[profile_id(w)] += 1
        if len(w) > a:
            vec = {(profile_id(p), p): x for p, x in distinct(w, d).items()}
            insert(vec, basis)
    for profile, _ in basis:
        dims[profile] -= 1
    n = 0
    for (_, _, degrees), count in dims.items():
        assert count >= 0
        if degrees[0] > a:
            assert count == 0
        if degrees[0] != a:
            continue
        l = len(degrees)-degrees.count(a)
        predicted = (d-l,)+tuple(Counter(x for x in degrees if x < a).values())
        assert count == size_character(predicted, len(wt))[wt], (a, wt, degrees)
        n += 1
    return n


def weights(d, h, bound=None):
    if h == 0:
        if not d:
            yield ()
        return
    for i in range(min(d, d if bound is None else bound), -1, -1):
        for v in weights(d-i, h-1, i):
            yield (i,)+v


if __name__ == '__main__':
    for v, h in [((2, 2, 2), 2), ((3, 2, 2, 2, 2, 2), 2),
                 ((3, 3, 2, 2), 3), ((4, 2, 3, 4, 2), 2), ((5, 3, 3), 3)]:
        pairs(v, h)
    for a, h, top in [(3, 3, 9), (4, 3, 9), (4, 2, 11), (5, 2, 11)]:
        rows = sum(full(a, w) for d in range(a, top+1) for w in weights(d, h))
        print('site reduction a height last-degree profile-weights', a, h, top, rows)
        distinct.cache_clear()
