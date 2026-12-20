"""Infinitesimal ranks and exact tests of the normalization in Sections 3 and 4."""
from itertools import product
from math import factorial
from random import Random

assert __debug__
MOD = 1000003
rng = Random(2842)


def random_value():
    return rng.randrange(1, MOD)


def splits(n, l):
    if l == 1:
        yield (n,)
    else:
        for i in range(n + 1):
            for rest in splits(n - i, l - 1):
                yield (i,) + rest


def change(m, k, d):
    a = list(m)
    a[k] += d
    return tuple(a)


def rank(rows):
    pivots = {}
    for row in rows:
        v = [i % MOD for i in row]
        for j in range(len(v)):
            if v[j]:
                if j not in pivots:
                    c = pow(v[j], -1, MOD)
                    pivots[j] = [(c * x) % MOD for x in v]
                    break
                v = [(a - v[j] * b) % MOD for a, b in zip(v, pivots[j])]
    return len(pivots)


def core(l, r, d):
    start = max(0, -d)
    data = {}
    rows, one_w, one_z = [], [], []
    for j in range(start, start + 7):
        for a, b in product(splits(j + d, l), splits(j, r)):
            data[a + b] = random_value()
    for m in data:
        row = []
        for block in (range(l), range(l, l + r)):
            for a, b in product(block, repeat=2):
                u = change(change(m, a, 1), b, -1)
                row.append(m[b] * data.get(u, 0))
        for a, b in product(range(l), range(l, l + r)):
            u = change(change(m, a, -1), b, -1)
            row.append(m[a] * m[b] * data.get(u, 0))
        rows.append(row)
        if m[0] > 0:
            w = change(m, 0, -1)
            one_w.append([data[change(w, a, 1)] for a in range(l)] +
                         [w[b] * data.get(change(w, b, -1), 0) for b in range(l, l + r)])
        if m[l] > 0:
            z = change(m, l, -1)
            one_z.append([data[change(z, a, 1)] for a in range(l, l + r)] +
                         [z[b] * data.get(change(z, b, -1), 0) for b in range(l)])
    got = rank(rows), rank(one_w), rank(one_z)
    assert got == (l*l + r*r + l*r - (d == 0), l+r, l+r), (l, r, d, got)
    return got


# One letter in each of U, V, W, Z. Index (j, w, z) stands for
# [U^(j+d-w) W^w V^(j-z) Z^z]. Act by evaluation after an exponential.
operators = ("core", "raiseW", "raiseZ", "contractW", "contractZ", "both")


def step(d, key, op):
    j, w, z = key
    u, v = j + d - w, j - z
    return {
        "core": (u * v, (j - 1, w, z)),
        "raiseW": (w, (j, w - 1, z)),
        "raiseZ": (z, (j, w, z - 1)),
        "contractW": (w * v, (j - 1, w - 1, z)),
        "contractZ": (u * z, (j - 1, w, z - 1)),
        "both": (w * z, (j - 1, w - 1, z - 1)),
    }[op]


def translate(h, d, op, x):
    out = {}
    for key, value in h.items():
        total, a, i, t = value, 1, 0, key
        while True:
            c, t = step(d, t, op)
            if c == 0:
                break
            i += 1
            a = a * c * x % MOD
            total += a * h[t] * pow(factorial(i), -1, MOD)
        out[key] = total % MOD
    return out


def normalize(h, d):
    first = max(0, -d) + 1
    for op, key in [("core", (first, 0, 0)), ("W", None),
                    ("Z", None), ("both", (first, 1, 1))]:
        if key is not None:
            c, t = step(d, key, op)
            par = -h[key] * pow(c * h[t], -1, MOD)
            h = translate(h, d, op, par)
            assert h[key] == 0
        else:
            keys = [(j, int(op == "W"), int(op == "Z")) for j in (first, first + 1)]
            def response(t, name):
                c, nxt = step(d, t, name + op)
                return c * h[nxt]
            (a, b), (c, e) = [[response(t, name) for name in ("raise", "contract")]
                               for t in keys]
            x, y = [-h[t] for t in keys]
            inv = pow(a * e - b * c, -1, MOD)
            h = translate(h, d, "raise" + op, (e*x - b*y) * inv)
            h = translate(h, d, "contract" + op, (a*y - c*x) * inv)
            assert all(h[t] == 0 for t in keys)
    return h


def test():
    count = 0
    for l, r in [(1, 1), (1, 2), (2, 1), (2, 2), (3, 2), (2, 3)]:
        ranks = [core(l, r, d) for d in range(-3, 4)]
        print("L, R =", l, r, "core and both response ranks at D = 0, 1", ranks[3:5])
        count += len(ranks)
    print("rank triples checked", count)
    trials = entries = 0
    for d in range(-3, 4):
        for _ in range(4):
            h = {(j, w, z): random_value() for j in range(max(0, -d), 9)
                 for w in range(j + d + 1) for z in range(j + 1)}
            target = normalize(h, d)
            assert normalize(target, d) == target
            names = list(operators) * 2
            rng.shuffle(names)
            for op in names:
                h = translate(h, d, op, random_value())
                assert normalize(h, d) == target
                trials += 1
                entries += len(h)
    print("prime", MOD, "normalized arrays after individual actions", trials,
          "coordinates compared", entries)


if __name__ == "__main__":
    test()
