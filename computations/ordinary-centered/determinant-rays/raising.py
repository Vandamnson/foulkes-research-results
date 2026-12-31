"""Certificate by two raising operators. No character extraction."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd

cubes = tuple((3-i-j, j, i) for i in range(4) for j in range(4-i))
targets = {(i, h): cubes.index(tuple(t + (s == h) - (s == h+1)
                                    for s, t in enumerate(z)))
           for i, z in enumerate(cubes) for h in (0, 1) if z[h+1]}


def image(t):
    out = Counter()
    for i, count in Counter(t).items():
        for h in (0, 1):
            if (i, h) in targets:
                a = list(t)
                a[a.index(i)] = targets[i, h]
                out[h, tuple(sorted(a))] += count*cubes[i][h+1]
    return dict(out)


def independent(basis, z):
    while z:
        j = min(z)
        if j not in basis:
            basis[j] = z
            return 1
        y = basis[j]
        r, s = y[j], z[j]
        z = {k: t for k in z.keys() | y.keys()
             if (t := r*z.get(k, 0) - s*y.get(k, 0))}
        div = gcd(*z.values())
        if div > 1:
            z = {k: t//div for k, t in z.items()}
    return 0


@lru_cache(None)
def kernel(r, s, n):
    assert (r+2*s) % 3 == 0
    e = n-(r+2*s)//3
    if e < 0:
        return 0
    basis = {}
    nullity = 0
    for t in combinations_with_replacement(range(10), n):
        if sum(cubes[i][2] for i in t) == e and sum(cubes[i][1] for i in t) == s+e:
            nullity += 1-independent(basis, image(t))
    return nullity


def check():
    for n in (4, 6):
        assert kernel(0, 0, n) == 1
        print("Degree", n, "invariant dimension 1")
    from pathlib import Path
    import re
    rows = re.findall(
        r'^\| \((\d+),(\d+)\) \| (\d+) \| (\d+) \| \((\d+),(\d+),(\d+),(\d+)\) \| (\d+) \|$',
        Path(__file__).with_name('Cubic.md').read_text().replace('$', ''), re.M)
    assert len(rows) == 15
    for row in rows:
        r, s, gap, n, *v, q = map(int, row)
        assert 3*(gap+n) == 4*r+5*s
        assert [kernel(r, s, n-i) for i in (0, 4, 6, 10)] == v
        assert v[0]-v[1]-v[2]+v[3] == q
        print("r s gap", r, s, gap, "multiplicities", v, "numerator", q)


if __name__ == "__main__":
    check()
