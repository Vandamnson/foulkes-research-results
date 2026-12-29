"""Finite arithmetic checks for the excess and support estimates."""
from collections import Counter
from itertools import product
from functools import cache


@cache
def partitions(n, cap):
    if n == 0:
        return [()]
    return [(m,) + tail for m in range(1, min(n, cap) + 1)
            for tail in partitions(n - m, m)]


@cache
def threshold(r, s, maximum):
    if not s:
        return r + 5
    if s == 1:
        return threshold(r, 0, maximum) + r + 20
    return threshold(r, s - 1, maximum + 1) + maximum + 6*s + 2*r + 30


def check_sizes():
    totals = Counter()
    for s in range(11):
        for j in range(s + 2):
            delta = int(j > s)
            ell = 3 + s + delta - j
            for sigma in (0, 1):
                b0 = 3 + s + delta + sigma
                k = 100 + b0
                v = k + s - b0
                assert ell >= 3 and v + sigma + delta == k - 3
                assert v + sigma + ell - 1 == k - j + s - 1
                for repeats in partitions(j, j):
                    d = len(repeats)
                    n = v + sigma + 1 + d + delta + ell
                    assert n == k + s + 1 + delta + d - j
                    receivers = [('outside', 0, 0, -1), ('donor', 1, 0, -1)]
                    if sigma:
                        receivers.append(('h', 2, 1, -1))
                    if delta:
                        receivers.append(('z', 1, 0, -1))
                    if s:
                        receivers.append(('bridge', 2, 1, -1))
                    receivers += [('attached', m, 0, i) for i, m in enumerate(repeats)]
                    for kind, degree, lost, hit in receivers:
                        q = n - bool(degree) - (k - degree)
                        assert 0 <= q <= s + 3
                        other = repeats if hit < 0 else repeats[:hit] + repeats[hit+1:]
                        for marks in product((0, 1), repeat=len(other)):
                            unmarked = marks.count(0)
                            if unmarked > q:
                                continue
                            kept = sum(m - x for m, x in zip(other, marks))
                            assert kept - unmarked == j - d - (degree - 1 if hit >= 0 else 0)
                            support = v + sigma + 1 - lost + q - unmarked
                            assert support - (k-kept) == s - 1
                            totals[kind] += 1
                D = 120
                for e in range(4):
                    Z = D - 1 + e - s + j
                    common = D + 2 - ell
                    assert 0 < common < D
                    assert Z - common == e + delta
                    assert common + ell - 1 == D + 1
                    if Z == common:
                        assert j <= s and Z <= D - 1
    print('mark assignments across attachment partitions (s = 0..10)')
    for key, n in sorted(totals.items()):
        print(f'  {key:9} {n:8d}')


def check_losses():
    checked = 0
    for r in range(2, 14):
        for maximum in (r, r+1, 2*r, 50, 10**7):
            assert threshold(r, 1, maximum) == 2*r + 25
            for s in range(50):
                N = threshold(r, s, maximum)
                for j in range(s+2):
                    delta = int(j > s)
                    ell = 3 + s + delta - j
                    for sigma in (0, 1):
                        b0 = 3 + s + delta + sigma
                        assert N >= b0 + s
                        assert N - j >= max(r + 2, ell + 1)
                        if s:
                            needed = threshold(r, s-1, maximum+1)
                            losses = [r, b0 + s + (s+3), j+2]
                            if s >= 2:
                                losses.append(b0 + s + (s+maximum+1))
                            assert N - max(losses) >= needed
                        checked += 1
    print('threshold and donor checks (s = 0..49)', checked)


if __name__ == '__main__':
    check_sizes()
    check_losses()
