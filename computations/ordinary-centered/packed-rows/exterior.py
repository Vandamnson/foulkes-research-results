"""Exterior splitting, repeated colors and a check of the empty minor maps."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, factorial


def sign(word):
    return (-1)**sum(x > y for i, x in enumerate(word) for y in word[i+1:])


def divide(word, sizes):
    if not sizes:
        assert not word
        yield ()
        return
    for part in combinations(word, sizes[0]):
        rest = tuple(v for v in word if v not in part)
        for tail in divide(rest, sizes[1:]):
            yield (part,)+tail


def flat(parts):
    return tuple(x for p in parts for x in p)


def check(n, k, q, t, b):
    # Section 2 of Counts. Regroup q equal even pieces symmetrically.
    h = k*q+t
    supports = set()
    num = 0
    for y in combinations(range(n), h):
        for colors in combinations_with_replacement(range(b), q):
            image = Counter()
            for parts in divide(y, (k,)*q+(t,)):
                mon = tuple(sorted(zip(colors, parts[:-1]))), parts[-1]
                image[mon] += sign(flat(parts))
            assert image and all(image.values())
            assert supports.isdisjoint(image)
            supports.update(image)
            norm = sum(mult*sign(flat([w for _, w in blocks]+[tail]))
                       for (blocks, tail), mult in image.items())
            assert norm == factorial(h)//(factorial(k)**q*factorial(t))
            num += 1
    assert num == comb(n, h)*comb(b+q-1, q)
    print("h k q t colors", h, k, q, t, b, "independent", num, "terms", len(supports))


def mixed():
    # Mixed parity pieces with equal and unequal sizes, separately tagged.
    sizes = (2, 1, 1)
    wsizes = (0, 1, 1)
    support = set()
    num = 0
    for y in combinations(range(6), sum(sizes)):
        for w in combinations_with_replacement(range(4), sum(wsizes)):
            image = Counter()
            for parts in divide(y, sizes):
                for ww in permutations(w):
                    image[tuple(zip(range(3), parts, ((), (ww[0],), (ww[1],))))] += sign(flat(parts))
            assert support.isdisjoint(image)
            support.update(image)
            assert sum(mult*sign(flat([p for _, p, _ in mon]))
                       for mon, mult in image.items()) == 24
            num += 1
    print("mixed pieces", sizes, "independent", num, "terms", len(support))


def pivots():
    for d in range(4, 33):
        # At the Fermat form the A and C pivot matrices are identity.
        assert all((len(set((i,)*(d-2)+(j,))) == 1) == (i == j)
                   for i in range(d) for j in range(d))
        assert (d-1) >= 3
        assert comb(2*d-3, d-2)-d >= comb(2*d-5, d-3)
    print("Fermat pivot evaluations and dimensions through d=32")


if __name__ == "__main__":
    for case in [(6, 2, 2, 0, 4), (7, 2, 2, 1, 3), (6, 2, 3, 0, 3),
                 (9, 4, 2, 1, 3)]:
        check(*case)
    mixed()
    pivots()
