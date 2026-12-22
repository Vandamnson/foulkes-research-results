"""Compare the simultaneous paths (31) to direct characters on GL(2)^3."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"extra-columns"))
from restore import schur, times, power, x, y, z, yz, dual_z, plus, spectrum
assert __debug__
xy = tuple(plus(a, b) for a in x for b in y)


def pair(a, b):
    for j in range(min(a[0]-a[1], b[0]-b[1])+1):
        yield (a[0]+b[0]-j, a[1]+b[1]+j)


def rect(size):
    for i in range(3):
        j = size-i
        if i >= j >= 0:
            yield (i, j), (int(i >= 1)+int(j >= 1), int(i == 2)+int(j == 2))


def compositions(r, d):
    if r == 1:
        yield (d,)
    else:
        for i in range(d+1):
            for tail in compositions(r-1, d-i):
                yield (i,)+tail


def vertical(a, w):
    for add in product(range(2), repeat=4):
        if sum(add) == w:
            t = tuple(i+j for i, j in zip(a, add))
            if t == tuple(sorted(t, reverse=True)):
                yield t


def singleton(a, letter, r, s):
    for b in pair(a, letter):
        for c in pair(b, (r, 0)):
            yield from pair(c, (s, 0))


@cache
def char(a, b, c, d):
    return times(schur(x, a), schur(y, b), schur(z, c), schur(yz, d))


def test(a, b, c, d, cutoff):
    stats = Counter()
    base = char(a, b, c, d)
    for degree in range(cutoff+1):
        for i, j, r, s, v, u, w in compositions(7, degree):
            direct = times(base, power(z, i, True), power(z, j, True), power(y, r, True),
                           power(y, s, True), power(dual_z, v), power(xy, u), power(yz, w))
            recv = Counter()
            for gamma, gt in rect(v):
                for mu, mt in rect(u):
                    for lam in pair(a, (-gamma[1], -gamma[0])):
                        assert min(lam) >= 0
                        for A in pair(lam, mu):
                            assert lam in pair(A, (-mu[1], -mu[0])) and a in pair(lam, gamma)
                            for B in singleton(b, mt, r, s):
                                for C in singleton(c, gt, i, j):
                                    for D in vertical(d, w):
                                        recv[A, B, C, D] += 1
            out = Counter()
            for key, mult in recv.items():
                assert sum(map(sum, key))-sum(map(sum, (a, b, c, d))) == i+j+r+s+2*u+w
                for wt, value in char(*key).items():
                    out[wt] += mult*value
            assert direct == out
            stats["degrees"] += 1
            stats["both_X"] += int(v > 0 and u > 0)
            stats["three_pairs"] += int(v > 0 and u > 0 and w > 0)
            stats["paths"] += sum(recv.values())
            stats["repeats"] += sum(m > 1 for m in recv.values())
            stats["weights"] += len(out)
            stats["labels"] += len(spectrum(out)) if out else 0
            stats["zero"] += int(not out)
    print("shapes", a, b, c, d, "cut", cutoff, dict(stats), flush=True)
    char.cache_clear()


if __name__ == "__main__":
    test((4, 4), (0, 0), (0, 0), (0,)*4, 5)
    test((6, 4), (1, 0), (1, 1), (1, 0, 0, 0), 4)
    test((5, 5), (2, 1), (2, 0), (2, 1, 0, 0), 4)
    test((7, 5), (2, 2), (1, 0), (2, 2, 1, 0), 4)
