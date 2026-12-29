"""Independent finite tests of the spherical spanning argument over a prime field."""
from collections import Counter
from functools import lru_cache
from math import prod
from random import Random
P = 1000003

def comps(n, D):
    if n == 1:
        yield (D,)
        return
    for x in range(D + 1):
        for y in comps(n - 1, D - x):
            yield ((x,) + y)

def grad(e, s, W):
    # On the unit sphere in the first s coordinates evaluate the
    # gradient of Q^((W-|e|)/2) z^e as a list of sparse polynomials.
    v = []
    n = sum(e)
    for i in range(len(e)):
        row = Counter()
        if e[i]:
            exps = tuple((x - int(i == j) for j, x in enumerate(e)))
            if not any(exps[s:]):
                row[exps[:s]] += e[i]
        if i < s and (not any(e[s:])):
            exps = tuple((x + int(i == j) for j, x in enumerate(e[:s])))
            row[exps] += W - n
        v.append(row)
    return v

def test(r, s, u, W):

    @lru_cache(None)
    def moment(v):
        if any((k % 2 for k in v)):
            return 0
        num = prod((prod(range(1, x, 2)) for x in v))
        den = prod(range(s, s + sum(v), 2))
        return num * pow(den, -1, P) % P

    def vec(forms):
        # Multiply the gradients in ordered positions before integration.
        terms = {0: {(0,) * s: 1}}
        for f in forms:
            result = {}
            for i, D in terms.items():
                for j, R in enumerate(f):
                    nd = Counter()
                    for a, v in D.items():
                        for b, t in R.items():
                            nd[tuple((x + y for x, y in zip(a, b)))] += v * t
                    if nd:
                        result[i * r + j] = nd
            terms = result
        ans = {i: sum((v * moment(h) for h, v in D.items())) % P for i, D in terms.items()}
        return {i: v for i, v in ans.items() if v}

    def forms(degrees):
        for d in degrees:
            for e in comps(r, d):
                if sum(e[s:]) <= 1:
                    yield grad(e, s, W)
    first = list(forms([2]))
    last = list(forms(range(2, 4 * u + 5, 2)))
    # Full rank modulo P certifies full rank over the rationals.
    pivots = {}
    rng = Random(495)
    for _ in range(3000):
        row = vec([rng.choice(first) for _ in range(u - 1)] + [rng.choice(last)])
        while row:
            i = max(row)
            if i not in pivots:
                inv = pow(row[i], -1, P)
                pivots[i] = {j: v * inv % P for j, v in row.items()}
                break
            h = row[i]
            for j, v in pivots[i].items():
                x = (row.get(j, 0) - h * v) % P
                if x:
                    row[j] = x
                else:
                    row.pop(j, None)
        if len(pivots) == r ** u:
            break
    print('sphere', r, s, u, W, 'rank', len(pivots), 'required', r ** u, flush=True)
    assert len(pivots) == r ** u
for r, s, u in [(2, 1, 2), (2, 2, 2), (3, 1, 4), (3, 2, 4), (3, 3, 4), (4, 3, 2), (4, 4, 2), (2, 2, 6)]:
    test(r, s, u, 120)
