"""Finite exact checks of the contractions in Sections 2–3."""
from itertools import product
from fractions import Fraction as F


def words(r, n):
    return list(product(range(r), repeat=n))


def sample(w, seed):
    # Integer real and imaginary parts. Equal on every permutation of w.
    x = sum((i + 1) ** 2 for i in w)
    y = sum((i + 1) ** 3 for i in w)
    return ((seed + x * x + 3 * y) % 13 - 6, (seed * y + 5 * x) % 11 - 5)


def marginal(r, d, tensor):
    # Unnormalized matrix, in the ordered tensor basis.
    out = {}
    for i, j in words(r, 2):
        real = imag = 0
        for w in words(r, d - 1):
            a, b = tensor[(i,) + w]
            c, h = tensor[(j,) + w]
            real += a * c + b * h
            imag += b * c - a * h
        out[i, j] = (real, imag)
    return out


def combined(r, d, e, tensor):
    out = {ij: (0, 0) for ij in words(r, 2)}
    for v in words(r, d - e):
        value = {u: tensor[u + v] for u in words(r, e)}
        for ij, (a, b) in marginal(r, e, value).items():
            x, y = out[ij]
            out[ij] = (x + a, y + b)
    return out


count = mixtures = 0
for r in range(2, 5):
    for d in range(1, 7):
        for seed in (1, 5, 9):
            v = {w: sample(w, seed) for w in words(r, d)}
            original = marginal(r, d, v)
            assert sum(original[i, i][0] for i in range(r)) > 0
            total = {ij: [F(0), F(0)] for ij in original}
            for e in range(1, d + 1):
                part = combined(r, d, e, v)
                assert original == part
                count += 1
                q = F(2 * d, (d + 1) * e) * F(e, d)
                for ij in part:
                    for j in (0, 1):
                        total[ij][j] += e * q * part[ij][j]
            for ij in original:
                assert tuple(total[ij]) == tuple(d * x for x in original[ij])
            mixtures += 1
print("one-factor identities", count)
print("rational mixtures", mixtures)


def binary_coefficient(edges, target):
    # Each bracket is [u v c] with the same center c=(0,0,1).
    # Only x and y occur on the ordinary columns. Track the y exponent.
    poly = {(0,) * len(target): 1}
    for u, v in edges:
        nxt = {}
        for w, val in poly.items():
            for label, sign in ((v, 1), (u, -1)):
                if w[label] == target[label]:
                    continue
                key = tuple(x + (i == label) for i, x in enumerate(w))
                nxt[key] = nxt.get(key, 0) + sign * val
        poly = nxt
    return poly.get(target, 0)


# Start with ordinary inputs x^2 y and x y^2. Split the former,
# using its contractions xy, x^2, xy on three different columns.
base = [(0, 1)] * 3
replacement = [(0, 3)] * 2 + [(1, 3), (1, 4)] + [(2, 4)] * 2
a = binary_coefficient(base, (1, 2))
b = binary_coefficient(replacement, (1, 0, 1, 2, 2))
assert (a, b) == (-3, 4)
assert len(replacement) == 2 * len(base)
for copies in range(1, 5):
    for n in range(1, 4):
        edges = []
        target = ()
        for graph, val, k in ((base, (1, 2), copies),
                              (replacement, (1, 0, 1, 2, 2), n)):
            for _ in range(k):
                edges += [(u + len(target), v + len(target)) for u, v in graph]
                target += val
        assert binary_coefficient(edges, target) == a ** copies * b ** n
print("ordinary degree 3 to 2, common center, coefficients", a, b)
print("joint products", 12)
