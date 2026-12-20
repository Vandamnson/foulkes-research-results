"""Work modulo a prime to test (11)-(13), including the simultaneous shifts."""
from collections import Counter
from itertools import combinations_with_replacement as words
from math import prod
from random import Random

assert __debug__
M = 1000003
rng = Random(1559)


def rand():
    return rng.randrange(1, M)


def merge(*parts):
    return tuple(sorted(sum(parts, ())))


def eliminate(matrix):
    n = len(matrix)
    a = [list(row) + [int(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    k, det = 0, 1
    for j in range(n):
        i = next((i for i in range(k, n) if a[i][j] % M), None)
        if i is None:
            continue
        if i != k:
            det *= -1
            a[k], a[i] = a[i], a[k]
        det = det * a[k][j] % M
        scale = pow(a[k][j], -1, M)
        a[k] = [v * scale % M for v in a[k]]
        for i in range(n):
            if i != k and a[i][j]:
                a[i] = [(v - a[i][j] * w) % M for v, w in zip(a[i], a[k])]
        k += 1
    return k, det if k == n else 0, [row[n:] for row in a]


def gradient(p, ground):
    # Log derivative divided by the determinant weight.
    if p == 2:
        a, b, c, d = [ground[u] for u in words(range(2), 3)]
        disc = a*a*d*d - 6*a*b*c*d + 4*a*c**3 + 4*b**3*d - 3*b*b*c*c
        deriv = [2*a*d*d - 6*b*c*d + 4*c**3, -6*a*c*d + 12*b*b*d - 6*b*c*c,
                 -6*a*b*d + 12*a*c*c - 6*b*b*c, 2*a*a*d - 6*a*b*c + 4*b**3]
        return {v: t * pow(6*disc, -1, M) % M
                for v, t in zip(words(range(2), 3), deriv)}
    # Middle catalecticant determinant for degrees four and six.
    half = list(words(range(p), (p+1)//2))
    u = len(half) * (p+1) // p
    _, det, inverse = eliminate([[ground[merge(x, y)] for y in half] for x in half])
    assert det
    result = Counter()
    for i, x in enumerate(half):
        for j, y in enumerate(half):
            result[merge(x, y)] += inverse[j][i] * pow(u, -1, M) % M
    return result


def degree(values):
    d = -1
    while any(values):
        values = [(y - x) % M for x, y in zip(values, values[1:])]
        d += 1
    return d


def test(p):
    n = p + 3
    tails = list(range(p, p+n))
    d = p+1
    data = {v: rand() for v in words(range(p+n), d)
            if sum(i >= p for i in v) <= 2}
    g = gradient(p, data)
    first = list(words(range(p), d-1))
    # Project a linear first-layer expression by the logarithmic derivative.
    lift = [[(f.count(k)+1)*g[merge(f, (k,))] % M for f in first] for k in range(p)]
    for k in range(p):
        for h in range(p):
            assert sum(v*data[merge(f, (h,))] for v, f in zip(lift[k], first)) % M == (h == k)
    projected = [[((a == b) - sum(data[merge(a, (h,))]*lift[h][i]
                                  for h in range(p))) % M
                  for i, b in enumerate(first)] for a in first]
    rank = eliminate(projected)[0]
    assert rank == len(first) - p

    def shift(values):
        return {i: [sum(v*values[merge(f, (i,))] for v, f in zip(row, first)) % M
                    for row in lift] for i in tails}

    def translate(values, moves, z):
        out = {}
        for v, val in values.items():
            for j, i in enumerate(v):
                if i >= p:
                    val += z * sum(moves[i][h] * values[merge(v[:j], v[j+1:], (h,))]
                                   for h in range(p))
            if v[-2] >= p:
                i, j = v[-2:]
                val += z*z*sum(moves[i][h]*moves[j][k]*values[merge(v[:-2], (h, k))]
                               for h in range(p) for k in range(p))
            out[v] = val % M
        return out

    random = {i: [rand() for _ in range(p)] for i in tails}
    after = translate(data, random, 1)
    old, new = shift(data), shift(after)
    assert all(new[i][k] == (old[i][k]+random[i][k]) % M
               for i in tails for k in range(p))
    centered = translate(data, old, -1)
    assert centered == translate(after, new, -1)
    assert all(not any(x) for x in shift(centered).values())

    # A determinant of weight (2^n) versus a product of diagonal entries.
    determinants, raw = [], []
    for z in range(2*n+1):
        trial = translate(data, random, z)
        a = [[trial[merge((0,)*(d-2), (i, j))] for j in tails] for i in tails]
        determinants.append(eliminate(a)[1])
        raw.append(prod(a[i][i] for i in range(n)) % M)
    assert degree(determinants) == 2*p and degree(raw) == 2*n
    print("p", p, "first rank", rank, "brackets", len(data),
          "highest degree", degree(determinants), "diagonal product degree", degree(raw))


if __name__ == "__main__":
    for p in (2, 3, 5):
        test(p)
