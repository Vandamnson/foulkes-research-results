"""Check both rows of (4) by a symmetric-product DP versus ordinary cycle extraction."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
base = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(base / "mixed-center"))
from mixed import direct, corrections, mixed

assert __debug__


def splits(n, r):
    if r == 0:
        if n == 0:
            yield ()
    elif r == 1:
        yield (n,)
    else:
        for first in range(n + 1):
            for tail in splits(n - first, r - 1):
                yield (first,) + tail


@cache
def powers(n, e, l, r, v):
    # Multiply one geometric series per bracket, including the empty one.
    table = [Counter() for _ in range(n + 1)]
    table[0][(0,) * (l + r)] = 1
    for j in range(max(0, -e), v + 1):
        for u, x in product(splits(j + e, l), splits(j, r)):
            for count in range(1, n + 1):
                for w, mult in table[count - 1].items():
                    if sum(w[l:]) + j <= v:
                        table[count][tuple(a + b for a, b in zip(w, u + x))] += mult
    return table[n]


def from_brackets(n, e, y, x):
    assert sum(y) - sum(x) == e * n
    if not y and not x:
        return 1
    table = powers(n, e, len(y), len(x), sum(x))
    return sum(sign * table[tuple(a + b for a, b in zip(y + x, dy + dx))]
               for dy, dx, sign in corrections(len(y), len(x)))


def deviations(lam, c):
    return (tuple(c - i for i in reversed(lam) if i < c),
            tuple(i - c for i in lam if i > c))


def check():
    stats = Counter()
    for a, b in [(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5)]:
        q = b - a
        for lam in splits(a * b, a):
            if tuple(sorted(lam, reverse=True)) != lam:
                continue
            trim = tuple(x for x in lam if x)
            S, T = direct(a, b, trim), direct(b, a, trim)
            stats["ordinary pairs"] += 1
            for c in range(2, b + 4, 2):
                gamma, theta = deviations(lam + (0,) * q, c)
                D = c - a
                assert gamma[:q] == (c,) * q
                if sum(theta) > 6 or sum(gamma) > 13 or len(gamma) + len(theta) > 5:
                    continue
                for val, n, e, y in ((T, b, D, gamma), (S, a, D - q, gamma[q:])):
                    got = from_brackets(n, e, y, theta)
                    assert got == val, (a, b, lam, c, n, e, got, val)
                    stats["bracket extractions"] += 1
                    stats["e " + ("negative" if e < 0 else "positive" if e else "zero")] += 1
                    stats["no deficit letters"] += not y
                    stats["no excess letters"] += not theta
                    stats["positive coefficient"] += val > 0
            powers.cache_clear()
    for k in sorted(stats):
        print(k, stats[k])


def witnesses():
    # In this example the source is independent of q once a is fixed.
    n = 0
    for a in (4, 5, 6, 7, 8):
        for v in range(2, a + 1, 2):
            for k in range(min(2, v // 2 - 1) + 1):
                t = (v - k,) + (1,) * k
                m = mixed(a, 0, 1, t, t)
                assert m > 0
                n += 1
                print("a, v, k =", a, v, k, "source =", m)
    print("positive sources checked", n)


if __name__ == "__main__":
    check()
    witnesses()
