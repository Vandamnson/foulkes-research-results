"""Check (5) and (6), including singular and full rank pivots, over Z."""
from collections import Counter
from itertools import product
from math import prod
from random import Random


def determinant(rows):
    if not rows:
        return 1
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**j * x * determinant([row[:j]+row[j+1:] for row in rows[1:]])
               for j, x in enumerate(rows[0]) if x)


def vector(x, exponents):
    return [prod(u**d for u, d in zip(x, p)) for p in exponents]


def check_child(root, pivots, rows):
    s = len(pivots)
    square = [[col[j] for col in pivots] for j in rows]
    delta = determinant(square)
    coeffs = []
    for a in range(s):
        cols = pivots[:a]+[root]+pivots[a+1:]
        coeffs.append(determinant([[col[j] for col in cols] for j in rows]))
    exact = [delta*u for u in root]
    interp = [sum(v[i]*c for v, c in zip(pivots, coeffs)) for i in range(len(root))]
    residuals = []
    for i, (a, b) in enumerate(zip(exact, interp)):
        border = [[col[j] for col in pivots+[root]] for j in rows+[i]]
        val = determinant(border)
        assert a-b == val
        if i in rows:
            assert val == 0
        residuals.append(val)
    return bool(delta), list(zip(exact, interp, residuals))


def telescope(triples):
    a, b, residual = zip(*triples)
    direct = prod(a) - prod(b)
    assert direct == sum(prod(a[:j])*residual[j]*prod(b[j+1:]) for j in range(len(a)))
    return direct, prod(a), prod(b)


def check():
    random = Random(20651)
    counts = Counter()
    for rank, limit in ((1, 3), (2, 2), (3, 1)):
        exps = sorted((p for p in product(range(limit+1), repeat=rank) if sum(p) <= limit),
                      key=lambda p: (sum(p), p))
        D = len(exps)

        def draw():
            return vector([random.randrange(-3, 4) for _ in range(rank)], exps)

        for s in range(1, D+1):
            for trial in range(20):
                groups = []
                for i in range(1+trial % 4):
                    root = draw()
                    factors = []
                    for child in range(1+(trial+i) % 3):
                        pivots = [draw() for _ in range(s)]
                        if child and trial % 3 == 0:
                            pivots[-1] = pivots[0]
                        rows = random.sample(range(D), s)
                        nonsingular, table = check_child(root, pivots, rows)
                        counts['singular' if not nonsingular else 'nonsingular'] += 1
                        counts['bordered'] += D
                        factors.append(table[random.randrange(D)])
                    groups.append(telescope(factors))
                    counts['groups'] += 1
                direct = prod(g[0] for g in groups)
                expanded = sum((-1)**sum(bits)*prod(g[b+1] for g, b in zip(groups, bits))
                               for bits in product((0, 1), repeat=len(groups)))
                assert direct == expanded
                if s == D:
                    assert direct == 0
                counts['expressions'] += 1
    assert counts['singular'] and counts['nonsingular']
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == "__main__":
    check()
