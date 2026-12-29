"""Exact tests of the triangular cover and the transpose packing."""
from fractions import Fraction as F
from itertools import product
from covers import cover, compressed, dot


def compare(b, c, t, vertices):
    e = len(b)
    a = [t - b[i] - sum(c[i]) for i in range(e)]
    w = []
    for i in range(e):
        w.append((1 - dot(c[i], w)) * F(1, a[i]))
    if w != sorted(w):
        return False
    p = [None] * e
    for i in reversed(range(e)):
        p[i] = (1 - sum(c[j][i] * p[j] for j in range(i + 1, e))) * F(1, a[i])
    assert min(w) > 0 and min(p) > 0 and dot(p, b) < 1
    assert sum(w) == sum(p)
    boxes = [tuple(c[i]) + (None,) + (0,) * (e - i - 1) + (b[i],) for i in range(e)]
    rows = compressed(boxes, t)
    assert min(dot(row, w + [0]) for row in rows) == 1
    for j in range(e):
        assert a[j] * p[j] + sum(c[i][j] * p[i] for i in range(j + 1, e)) == 1
    if vertices:
        assert cover(e + 1, rows) == sum(w)
    return True


count = 0
for b1, b2, c21 in product(range(4), repeat=3):
    for t in (27, 91):
        count += compare((b1, b2), ((), (c21,)), t, True)
print("enumerated optimal covers with matching packings", count)
count = 0
for b in product(range(3), repeat=3):
    for x, y, z in product(range(3), repeat=3):
        for t in (34, 190):
            count += compare(b, ((), (x,), (y, z)), t, False)
print("three-weight feasible dual pairs", count)
boxes = [(None, 0, 0), (1, None, 1)]
for t in range(9, 101):
    assert cover(3, compressed(boxes, t)) == F(2 * t - 3, t * (t - 2))
print("two-pole example, thresholds 9 through 100")
