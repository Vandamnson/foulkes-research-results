"""Exact cover vertices. Check direct slices, box inequalities and comparisons."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def solve(matrix, rhs):
    n = len(rhs)
    a = [list(map(F, row)) + [F(b)] for row, b in zip(matrix, rhs)]
    for i in range(n):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return None
        a[i], a[pivot] = a[pivot], a[i]
        a[i] = [x / a[i][i] for x in a[i]]
        for j in range(n):
            if j != i and a[j][i]:
                a[j] = [x - a[j][i] * y for x, y in zip(a[j], a[i])]
    return tuple(row[-1] for row in a)


def cover(r, rows):
    rows = sorted(set(rows))
    eq = [(row, 1) for row in rows]
    eq += [(tuple(int(i == j) for j in range(r)), 0) for i in range(r)]
    best = None
    for active in combinations(eq, r):
        w = solve(*zip(*active))
        if w is None or min(w) < 0 or (best is not None and sum(w) >= best):
            continue
        if all(dot(w, row) >= 1 for row in rows):
            best = sum(w)
    assert best is not None
    return best


def exponents(r, degree):
    if r == 1:
        yield (degree,)
    else:
        for i in range(degree + 1):
            for u in exponents(r - 1, degree - i):
                yield (i,) + u


def direct(boxes, t):
    return [a for a in exponents(len(boxes[0]), t)
            if any(all(c is None or v <= c for v, c in zip(a, b)) for b in boxes)]


def compressed(boxes, t):
    rows = set()
    for b in boxes:
        assert t > sum(x or 0 for x in b)
        for i, cap in enumerate(b):
            if cap is None:
                for q in product(*[((0, x) if x else (0,)) for x in b]):
                    row = list(q)
                    row[i] = t - sum(q)
                    rows.add(tuple(row))
    return rows


def main():
    rng = Random(62592)
    compared = denominator = pairs = 0
    for r in (2, 3):
        for _ in range(12):
            boxes = [tuple(rng.choice([None, 0, 1, 2]) for _ in range(r))
                     for _ in range(rng.randint(1, 3))]
            B = max(sum(v or 0 for v in b) for b in boxes)
            costs = {}
            for t in range(1, 7):
                c = cover(r, direct(boxes, t))
                assert c == F(r, t) or c.denominator <= t ** (r - 1)
                if t <= r and c != 1:
                    assert abs(c - 1) * t ** (r - 1) >= 1
                denominator += 1
                costs[t] = c
                if t > B:
                    assert c == cover(r, compressed(boxes, t))
                    compared += 1
            for t, u in combinations(costs, 2):
                a = t * costs[t]
                assert u * costs[u] <= a
                assert (u - t + 1) * costs[u] <= int(a)
                if u * costs[u] == a:
                    assert a.denominator == 1
                pairs += 1
    print("exact optimal vertices", denominator)
    print("compressed versus direct box slices", compared)
    print("threshold comparisons", pairs)


if __name__ == "__main__":
    main()
