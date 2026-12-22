"""Exact differences in three boundary regimes using the unsplit character."""
from math import comb
from functools import cache
from collections import Counter
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"deficit-strips"))
from levels import N, series
assert __debug__


def finite(j, n, f, h):
    y = tuple(n-2-x for x in reversed(h[:j]))
    mu = h[j:]
    R = n-sum(y)-sum(mu)
    r = y[0] if j == 1 else 0
    D = max(len(mu), sum(sorted(list(range(len(mu)))+
                                [i+(j == 1) for i in range(j)])[-2:]))
    e = min(R-D-1, f-j+1-R-r)
    old = min(R-2*max(j, len(mu))-2, f-j+1-R-r)
    if e < 0:
        return None
    H = j+N(mu)+N(y)+comb(R, 2)+r
    hooks = list(range(2, R+1))
    for part in [mu, y]:
        for i, count in enumerate(part):
            for z in range(count):
                hooks.append(count-z+sum(x > z for x in part[i+1:]))
    values = [1]+[0]*e
    for k in hooks:
        for i in range(k, e+1):
            values[i] += values[i-k]
    return H, values, old


def sweep():
    for j, n, f, max_l, max_r, max_mu, end in [
            (1, 9, 10, 3, 6, 5, 30), (1, 11, 10, 3, 7, 5, 42),
            (3, 10, 9, 2, 6, 4, 28), (3, 12, 12, 2, 6, 4, 46),
            (5, 16, 15, 1, 7, 2, 76)]:
        # New n and f, old n-1 and f+1, at the same second row.
        @cache
        def get(l, old):
            return series(n-old, f+old, j, l, j, end-j+max_mu)

        def shapes(length, cap, budget, low=1):
            if not length:
                yield ()
                return
            for k in range(low, min(cap, budget)+1):
                for tail in shapes(length-1, k, budget-k, low):
                    yield (k,)+tail

        counts = Counter()
        for y in shapes(j, n-3, max_r):
            for l in range(max_l+1):
                for mu in shapes(l, n-2-y[0], max_mu):
                    h = tuple(n-2-x for x in y[::-1])+mu
                    result = finite(j, n, f, h)
                    if not result:
                        continue
                    H, expected, old_e = result
                    hi = min(end, ((n-1)*(f+1)-sum(h))//2, H+len(expected)-1)
                    if not len(h) <= H <= hi:
                        continue
                    counts["shapes"] += 1
                    counts["new shapes"] += old_e < 0
                    prev = tuple(x-1 for x in y)
                    for B in range(len(h), hi+1):
                        x = get(l, 0)(mu, y, B)
                        z = get(l, 1)(mu, prev, B)
                        assert min(x, z) >= 0
                        assert x-z == (expected[B-H] if B >= H else 0), (h, n, f, B, x-z, H, expected)
                        counts["steps"] += 1
                        counts["positive"] += B >= H
                        counts["new positive"] += B >= H and B-H > old_e
        assert counts['new positive'] > 0
        print("finite j n f", j, n, f, dict(counts), flush=True)
        get.cache_clear()


def test(a, gap, d, h, reference):
    b = a+gap
    assert tuple(sorted(h, reverse=True)) == h and h[0] <= a-2 and len(h) > d
    lo = len(h)

    def beta(j, n):
        return tuple(n-2-x for x in reversed(h[:j]))

    def threshold(j, n):
        y = beta(j, n)
        R = max(0, n-sum(y)-sum(h[j:]))
        return j+N(h[j:])+N(y)+comb(R, 2)+(y[0] if j == 1 else 0)

    prediction = max(threshold(j, b if j > 1 else a+1) for j in range(1, d+1, 2))
    j = reference
    H = threshold(j, b if j > 1 else a+1)
    assert H > lo
    end = min(prediction+6, (a*b-sum(h))//2)
    assert end >= H+1
    values = []
    for n in range(a, b+1):
        mu = h[j:]
        value = series(n, a+b-n, j, len(mu), j, end-j+sum(mu))
        row = [value(mu, beta(j, n), B) for B in range(lo, end+1)]
        assert min(row) >= 0
        if values:
            step = [x-y for x, y in zip(row, values[-1])]
            target, expected, _ = finite(j, n, a+b-n, h)
            assert target == threshold(j, n)
            for i, v in enumerate(expected):
                if target+i <= end:
                    assert step[target+i-lo] == v
            assert all((x == 0 if B < target else
                        x == 1 if B == target else x > 0)
                       for B, x in enumerate(step, lo))
        values.append(row)
        value = None
    gains = [y-x for x, y in zip(values[0], values[-1])]
    assert all(x == 0 for x in gains[:H-lo])
    assert gains[H-lo] == 1 and all(x > 0 for x in gains[H-lo:])
    actual = lo+next(i for i, x in enumerate(gains) if x)
    assert actual == H
    print("a b d", a, b, d, "h", h, "j", j, "B", lo, end,
          "prediction", prediction, "actual", actual, "step indices", [threshold(j, n) for n in range(a+1, b+1)],
          "first gains", gains[H-lo:H-lo+7], flush=True)


if __name__ == "__main__":
    sweep()
    for case in [(19, 1, 3, (15, 4, 3, 1), 1), (21, 2, 3, (16, 4, 2, 1), 1),
                 (16, 1, 4, (14, 14, 13, 2, 1), 3), (17, 2, 4, (15, 15, 14, 1, 1), 3),
                 (22, 1, 5, (20, 20, 20, 20, 20, 1), 5),
                 (17, 1, 5, (15, 15, 15, 15, 14, 1), 5)]:
        test(*case)
