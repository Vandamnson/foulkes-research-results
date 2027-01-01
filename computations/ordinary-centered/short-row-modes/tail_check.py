"""Small exact checks for Tail.md. Use Python 3 and its standard library.

These test local identities only. In particular they do not test the
evaluation theorem, which is an independent input.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial
from random import Random

if not __debug__:
    raise RuntimeError("run with assertions enabled")

rng = Random(174712)


def shapes(n, upper=None):
    if not n:
        yield ()
        return
    for i in range(min(n, upper or n), 0, -1):
        for tail in shapes(n - i, i):
            yield (i,) + tail


def subshapes(shape):
    if not shape:
        yield ()
        return
    for i in range(shape[0] + 1):
        for tail in subshapes(shape[1:]):
            if not tail or i >= tail[0]:
                yield (i,) + tail


def completions(shape, sub):
    if shape == sub:
        yield ()
        return
    for i, (x, y) in enumerate(zip(shape, sub)):
        if x == y or (i and sub[i - 1] == y):
            continue
        new = sub[:i] + (y + 1,) + sub[i + 1:]
        for rest in completions(shape, new):
            yield ((i, y),) + rest


def skew_checks():
    count = tab = swaps = 0
    for n in range(1, 10):
        for shape in shapes(n):
            for sub in subshapes(shape):
                if shape == sub:
                    continue
                count += 1
                orders = set(completions(shape, sub))
                tab += len(orders)
                minimal = {(i, y) for i, (x, y) in enumerate(zip(shape, sub))
                           if x > y and (not i or sub[i - 1] > y)}

                assert {word[0] for word in orders} == minimal
                start = next(iter(orders))
                stack = [start]
                seen = {start}
                while stack:
                    word = stack.pop()
                    for i in range(len(word) - 1):
                        x, y = word[i:i + 2]
                        new = word[:i] + (y, x) + word[i + 2:]
                        if new in orders:
                            distance = (x[1] - x[0]) - (y[1] - y[0])
                            assert distance ** 2 > 1
                            swaps += 1
                            if new not in seen:
                                seen.add(new)
                                stack.append(new)
                assert seen == orders

                # Transpose the skew shape, fill by position down each column.
                cells = {(j, i): j - sub[i] + 1
                         for i, end in enumerate(shape)
                         for j in range(sub[i], end)}
                content = Counter()
                for j, i in sorted(cells, key=lambda p: (p[0], -p[1])):
                    x = cells[j, i]
                    assert cells.get((j - 1, i), 0) < x
                    assert cells.get((j, i - 1), 0) <= x
                    content[x] += 1
                    if x > 1:
                        assert content[x - 1] >= content[x]
                for i, row in enumerate(sorted(
                        (a - b for a, b in zip(shape, sub)), reverse=True), 1):
                    assert sum(v >= i for v in content.values()) == row
    print("skew pairs, tableaux, directed edges", count, tab, swaps)


def mm(a, b):
    return [[sum(x * y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]


def tr(a):
    return list(zip(*a))


def det(a):
    if not a:
        return 1
    return sum((-1)**i * x * det([row[:i] + row[i + 1:]
                for row in a[1:]]) for i, x in enumerate(a[0]) if x)


def inverse(a):
    n = len(a)
    work = [[Q(x) for x in row] + [Q(i == j) for j in range(n)]
            for i, row in enumerate(a)]
    for i in range(n):
        p = next(k for k in range(i, n) if work[k][i])
        work[i], work[p] = work[p], work[i]
        v = work[i][i]
        work[i] = [x / v for x in work[i]]
        for j in range(n):
            if i == j:
                continue
            work[j] = [x - work[j][i] * y for x, y in zip(work[j], work[i])]
    return [row[n:] for row in work]


def pf(a):
    if not a:
        return 1
    return sum((-1)**(i + 1) * a[0][i] *
               pf([row[1:i] + row[i + 1:] for row in a[1:i] + a[i + 1:]])
               for i in range(1, len(a)))


def candidate(a, b, c, z, k):
    m = mm(mm(b, inverse(a)), c)
    d = [[m[i][j] - m[j][i] for j in range(k)] for i in range(k)]
    if k % 2:
        for i, row in enumerate(d):
            row.append(z[i][0])
        d.append([-z[i][0] for i in range(k)] + [0])
    return det(a) * pf(d)


def matrix_checks():
    count = nonzero = 0
    for n in range(1, 7):
        def random_matrix():
            return [[rng.randint(-3, 3) for _ in range(n)] for _ in range(n)]

        def symmetric():
            x = random_matrix()
            return [[x[i][j] + x[j][i] for i in range(n)] for j in range(n)]

        for k in range(n + 1):
            exists = False
            for _ in range(4):
                a = symmetric()
                while not det(a):
                    a = symmetric()
                b, c = symmetric(), symmetric()
                z = [[rng.randint(-4, 4)] for _ in range(n)]
                r = random_matrix()
                l = [[r[i][j] if i > j else int(i == j) * (i + 2)
                      for j in range(n)] for i in range(n)]

                def cong(x):
                    return mm(mm(l, x), tr(l))

                v = candidate(a, b, c, z, k)
                exists |= (v != 0)
                assert v.denominator == 1
                assert candidate(cong(a), cong(b), cong(c), mm(l, z), k) == (
                    v * det(l)**2 * factorial(k + 1))

                # Each rank-one line in A gives an affine polynomial.
                vals = []
                for t in range(1, 6):
                    new = [[a[i][j] + t * z[i][0] * z[j][0]
                            for j in range(n)] for i in range(n)]
                    if det(new):
                        vals.append((candidate(new, b, c, z, k) - v) / t)
                assert len(set(vals)) == 1
                count += 1
            assert exists
            nonzero += 1
    print("matrix evaluations, nonzero shapes", count, nonzero)


def mode_checks():
    count = 0
    for h in range(3, 14):
        for g in range(1, h):
            for d in range(17, 29):
                t = d - g
                for v in range(7):
                    for u in range(t + v + 1):
                        old = comb(h - g - 1 + t + v - u, h - g - 1)
                        new = comb(h - 1 + d + v - u, h - 1)

                        need = (h + 1 if u + v == 1 else
                                4 if (u, v) in {(0, 2), (2, 0)} else
                                int(u == v == 1))
                        assert new - old >= need
                        count += 1
    print("mode dimensions", count)


def operators(word, family):
    """Basis words have h ground entries then one Z and one Y."""
    h = len(word) - 2
    z, y = h, h + 1
    if family == "A":
        for i in range(h):
            if word[z]:
                w = list(word)
                w[z] -= 1
                w[i] += 1
                yield i, tuple(w), word[z]
    if family == "B":
        for i in range(h):
            if word[i] and word[y]:
                w = list(word)
                w[y] -= 1
                w[i] -= 1
                yield i, tuple(w), word[i] * word[y]
    if family == "C" and word[y] and word[z]:
        w = list(word)
        w[y] -= 1
        w[z] -= 1
        yield 0, tuple(w), word[y] * word[z]


def act(point, family, params):
    # Exponential action, truncating only on total Z and Y.
    def step(vec):
        return {word: sum((c * params[i] * vec[w]
                           for i, w, c in operators(word, family)), Q(0))
                for word in vec}
    term = {word: Q(x) for word, x in point.items()}
    result = term.copy()
    k = 0
    while any(term.values()):
        k += 1
        term = {w: x / k for w, x in step(term).items()}
        for w in result:
            result[w] += term[w]
    return result


def compositions(n, h):
    if h == 1:
        yield (n,)
        return
    for i in range(n + 1):
        for rest in compositions(n-i, h-1):
            yield (i,) + rest


def slice_test(h=3, d=17):
    def mon(i, degree, z, y):
        return tuple(degree * (j == i) for j in range(h)) + (z, y)

    norm = {w + (z, y): Q(rng.randint(-5, 5))
            for z, y in product(range(5), repeat=2) if z + y <= 4
            for w in compositions(d + y - z, h)}
    for i in range(h):
        norm[mon(i, d-1, 1, 0)] = 0
        norm[mon(i, d+1, 0, 1)] = 0
        norm[mon(i, d, 0, 0)] = i+7
    norm[mon(0, d, 1, 1)] = 0

    def normalize(p):
        a = []
        b = []
        for i in range(h):
            a.append([p[tuple((k == i) * (d-1) + (k == j)
                               for k in range(h)) + (0, 0)]
                      for j in range(h)])
            b.append([Q(-p[mon(i, d+1, 0, 1)], (d+1) * p[mon(i, d, 0, 0)])])
        x = mm(inverse(a), [[-p[mon(i, d-1, 1, 0)]] for i in range(h)])
        q = act(p, "A", [v for v, in x])
        q = act(q, "B", [v for v, in b])
        return act(q, "C", [-q[mon(0, d, 1, 1)] / q[mon(0, d, 0, 0)]])

    for order in ("ABC", "CBA", "ABACB"):
        p = norm
        for kind in order:
            p = act(p, kind, [Q(rng.randint(-4, 4), 5) for _ in range(h)])
        assert normalize(p) == norm
    print("orbit normalization coordinates checked", len(norm) * 3)


if __name__ == "__main__":
    skew_checks()
    matrix_checks()
    mode_checks()
    slice_test()
