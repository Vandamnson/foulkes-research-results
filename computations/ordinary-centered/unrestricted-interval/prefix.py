"""Partial scalar expansions, empty-orbit pairing, and the retained levels."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-interval"))
from characters import weights, partitions, evaluate, multiply
assert __debug__


def complete(L, F, n, x):
    seq = [1]+[0]*n
    for i in range(L, F+1):
        for r in range(1, n+1):
            seq[r] += seq[r-1]*x**i
    return seq


def symmetric_levels(L, F, n, x):
    # Two subset weights in a single orbit.
    return [Counter({(i, r-i): v[i]*v[r-i] for i in range(r+1)})
            for v in [complete(L, F, n, x)] for r in range(n+1)]


def cauchy(L, n, x):
    ans = []
    for r in range(n+1):
        row = Counter()
        for shape in partitions(r, 2):
            value = evaluate(shape+(0,)*(L-1), tuple(x**j for j in range(L+1)))
            for w, c in weights(shape).items():
                row[w] += value*c
        ans.append(row)
    return ans


def check():
    stats = Counter()
    for x in (Q(1, 3), Q(4, 5), Q(31, 32)):
        for L in range(1, 13):
            v = complete(0, L, 32, x)
            for r in range(33):
                ratio = v[r-1]/v[r] if r else 0
                assert ratio == (1-x**r)/(1-x**(r+L))
                saved = x**r*(1-x**L)/(1-x**(r+L))
                assert 1-ratio == saved > 0
                assert x**r*(1-x**L) <= saved <= x**r
                stats["paired ratios including zero"] += 1
                stats["ratio differs from infinite prefix"] += saved != x**r
    for L, F, x in product((1, 2, 3, 4), (5, 7), (Q(2, 3), Q(5, 6))):
        n = 7
        low = cauchy(L, n, x)
        assert low == symmetric_levels(0, L, n, x)
        for cap in (F, F+1, F+3):
            high = symmetric_levels(L+1, cap, n, x)
            full = symmetric_levels(0, cap, n, x)
            for r in range(n+1):
                rec = Counter()
                for u in range(r+1):
                    rec.update(multiply(low[u], high[r-u]))
                assert rec == full[r]
                stats["two-weight prefix reconstructions"] += 1
            # Pair lowering the count by one while changing only the high cap.
            small = complete(0, L, n, x)
            rest = complete(L+1, cap, n, x)
            new = complete(0, F, n, x)
            old = complete(0, cap, n, x)
            kept = complete(L+1, F, n, x)
            for r in range(1, n+1):
                result = sum(small[k]*kept[r-k]-(small[k-1]*rest[r-k] if k else 0)
                             for k in range(r+1))
                assert result == new[r]-old[r-1]
                stats["differences across caps"] += 1
                stats["negative finite differences"] += result < 0
    for key, value in sorted(stats.items()):
        print(key, value)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    check()
