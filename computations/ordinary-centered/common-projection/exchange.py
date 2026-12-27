"""Check cancellation between receivers for actual leading polynomials.

At a=9 the first-coordinate elementary products of length two have
orders five. Retain all three products. Use integer Taylor
coefficients at full frames, including the quadratic coefficient.
"""
from itertools import permutations
from math import gcd, prod
from random import Random

assert __debug__
a, r = 9, 5
m, d = a-2, a-1
step = 1 << m
one = {0: 1}


def add(f, g):
    out = f.copy()
    for i, v in g.items():
        out[i] = out.get(i, 0)+v
    return {i: v for i, v in out.items() if v}


def mul(f, g):
    # Low m bits encode squarefree variables, higher bits the order
    # in the scalar Taylor variable (retained through order two).
    out = {}
    for i, x in f.items():
        for j, y in g.items():
            if i+j < 3*step and not i & j & (step-1):
                out[i+j] = out.get(i+j, 0)+x*y
    return {i: v for i, v in out.items() if v}


def receiver(c, w, i):
    donors = [j for j in range(d) if i != j]
    T = {0: 1, **{1 << j: -1 for j in range(m)}}
    e = [one]+[{} for _ in range(r)]
    for j, u in enumerate(donors):
        A = {0: w[u]-w[i], step: -1,
             **{1 << k: w[v]-w[u] for k, v in enumerate(donors)}}
        value = mul(A, {0: c[u], 1 << j: c[i]})
        for k in range(min(j+1, r), 0, -1):
            e[k] = add(e[k], mul(e[k-1], value))
    pre = one
    for _ in range(a-r):
        pre = mul(pre, T)
    result = []
    for k in range(3):
        H = mul(mul(e[k], e[r-k]), pre)
        # Clear denominator a-r+1 and use the coefficient of the
        # Taylor square, which already includes the factorial.
        result.append((a-r+1)*H.get(2*step-1, 0) -
                      (a-r+2)*w[i]*H.get(3*step-1, 0))
    return result


def determinant(G, size):
    return sum((-1)**sum(u > v for i, u in enumerate(p) for v in p[i+1:]) *
               prod(G[j][p[j]] for j in range(size)) for p in permutations(range(size)))


def matrices(seed):
    rng = Random(seed)
    self = [[0]*3 for _ in range(3)]
    cross = [[0]*3 for _ in range(3)]
    for trial in range(4):
        c = [rng.randrange(-3, 4) for _ in range(d)]
        w = [rng.randrange(-3, 4) for _ in range(d)]
        assert sum(c)  # For an invertible full frame with transverse zero sums.
        v = [receiver(c, w, i) for i in range(d)]
        for j in range(3):
            for k in range(3):
                both = sum(x[j]*x[k] for x in v)
                self[j][k] += both
                cross[j][k] += sum(x[j] for x in v)*sum(x[k] for x in v)-both
    common = gcd(*(v for M in (self, cross) for row in M for v in row))
    return tuple([[v//common for v in row] for row in M] for M in (self, cross))


if __name__ == "__main__":
    A, B = matrices(145)
    print("a r d =", a, r, d, "frames = 4")
    print("diagonal sum", A)
    print("ordered cross sum", B)
    assert B[2][2] < 0 < B[0][0]
    for name, G in [("diagonal", A), ("cross", B),
                    ("total", [[u+v for u, v in zip(row, other)] for row, other in zip(A, B)])]:
        minors = [determinant(G, i) for i in range(1, 4)]
        print(name, "leading minors", *minors)
        if name != "cross":
            assert min(minors) > 0
