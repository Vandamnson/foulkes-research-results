"""Check the exact adjoint and exterior Pieri regrouping, including ties."""
from collections import Counter
from itertools import product
from functools import cache
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"extra-columns"))
from restore import schur, times, power, x, z, yz, dual_z, spectrum
assert __debug__


def product2(a, b):
    # The determinant twist is included for b with negative last part.
    for j in range(min(a[0]-a[1], b[0]-b[1])+1):
        yield (a[0]+b[0]-j, a[1]+b[1]+j)


def dual_pairs(v):
    for i in range(3):
        j = v-i
        if not i >= j >= 0:
            continue
        yield (-j, -i), (int(i >= 1)+int(j >= 1), int(i >= 2)+int(j >= 2))


def vertical(a, w):
    for add in product(range(2), repeat=4):
        if sum(add) == w:
            t = tuple(i+j for i, j in zip(a, add))
            if t == tuple(sorted(t, reverse=True)):
                yield t


@cache
def char(a, b, c):
    return times(schur(x, a), schur(z, b), schur(yz, c))


def test(a, b, c):
    stats = Counter()
    for i, j, v, w in product(range(5), repeat=4):
        if i+j+v+w > 5 or i+j+v+w == 0:
            continue
        base = char(a, b, c)
        direct = times(base, power(z, i, True), power(z, j, True),
                       power(dual_z, v), power(yz, w))
        lists = Counter()
        for neg, conj in dual_pairs(v):
            for A in product2(a, neg):
                assert min(A) >= 0
                for B in product2(b, conj):
                    for B1 in product2(B, (i, 0)):
                        for B2 in product2(B1, (j, 0)):
                            for C in vertical(c, w):
                                lists[A, B2, C] += 1
        by_rule = Counter()
        for key, mult in lists.items():
            for wt, value in char(*key).items():
                by_rule[wt] += mult*value
        assert direct == by_rule
        stats["degrees"] += 1
        stats["lists"] += len(lists)
        stats["repeats"] += sum(m > 1 for m in lists.values())
        stats["weights"] += len(by_rule)
        stats["labels"] += len(spectrum(by_rule))
    print("shapes", a, b, c, dict(stats), flush=True)
    char.cache_clear()


if __name__ == "__main__":
    for data in [((4, 4), (0, 0), (0,)*4), ((6, 4), (2, 0), (2, 1, 0, 0)),
                 ((5, 5), (2, 1), (2, 2, 1, 0)), ((8, 6), (3, 3), (3, 2, 1, 0))]:
        test(*data)
