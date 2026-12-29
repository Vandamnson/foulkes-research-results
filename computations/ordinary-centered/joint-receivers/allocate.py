"""Construct the column allocations on explicit maximum-profile candidates."""
from collections import Counter
from math import isqrt


def split(total, slots):
    v, r = divmod(total, slots)
    assert v >= 1
    return [v + 1] * r + [v] * (slots - r)


def distribute(capacities, m):
    assert len(capacities) <= m <= sum(capacities)
    extra = m - len(capacities)
    answer = []
    for cap in capacities:
        assigned = min(extra, cap - 1)
        answer.append(1 + assigned)
        extra -= assigned
    assert extra == 0
    return answer


def allocate(d, g, m, w):
    r, k = len(d), sum(d)
    b0 = 4 * (w + 3)
    assert r < 5 * w and d[0] - d[1] <= 1
    assert (k - b0) % m == 0 and k >= 32 * w
    remain = d.copy()
    if r >= 2 * m:
        case = "ordinary"
        t = 2 * m * (r // (2 * m))
        groups = [list(range(0, t, 2)), list(range(1, t, 2))]
        for i in range(t):
            remain[i] -= 1
        b1 = t
    elif 12 * d[1] < k:
        case = "two paired"
        j = 0
        while 10 * sum(d[1:j:2]) < k:
            j += 2
        groups = [list(range(j)), list(range(j, r - r % 2))]
        for group in groups:
            small = [d[i] for i in group[1::2]]
            assert 10 * sum(small) >= k
            for a, b, price in zip(group[::2], group[1::2], distribute(small, m)):
                remain[a] -= price
                remain[b] -= price
        b1 = 4 * m
    else:
        case = "two anchors"
        groups = [[0], [1]]
        remain[0] -= m
        remain[1] -= m
        b1 = 2 * m

    assert min(remain) >= 0 and sum(remain) == k - b1
    y = k - b0 - b1
    outsiders = r - sum(map(len, groups))
    assert 0 <= outsiders < 2 * m and y % m == 0 and y > 4 * m
    blocks = (outsiders + m - 1) // m
    reserved = [blocks * m, 0]
    if case == "two anchors":
        reserved = [v + m for v in reserved]
    for group, need in zip(groups, reserved):
        assert sum(remain[i] for i in group) > b0 // 2 + 4 * m
        spend = need + b0 // 2
        for i in group:
            x = min(spend, remain[i])
            remain[i] -= x
            spend -= x
        assert spend == 0
    assert sum(remain) == y - sum(reserved)
    assert b1 + 4 * w + y == k - 12
    assert k + g - 1 < 34 * w
    return case


cases = Counter()
for g in (21, 22, 34, 35, 36, 50, 69, 101, 128, 223):
    G = g + 1
    w = G * max(210, 20 * (isqrt(G - 1) + 1))
    m = next(p - 1 for p in range(G + 1, 2 * G + 1)
             if all(p % q for q in range(2, isqrt(p) + 1)))
    k = 32 * w + (4 * (w + 3) - 32 * w) % m
    for r in (2, 3, 11, 12, 13, m, 2 * m - 1, 2 * m, 2 * m + 1, 4 * m - 1, 5 * w - 1):
        cases[allocate(split(k, r), g, m, w)] += 1
    for threshold in (k // 12 - 1, k // 12, k // 12 + 1):
        d = [threshold + 1, threshold] + split(k - 2 * threshold - 1, m)
        assert d == sorted(d, reverse=True)
        cases[allocate(d, g, m, w)] += 1
for case, count in sorted(cases.items()):
    print(case, "allocations", count)
