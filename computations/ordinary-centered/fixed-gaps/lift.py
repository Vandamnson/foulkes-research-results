"""Evaluate (22) and (23) at a harmonic source of types (2,2), (2,2)."""
from collections import Counter
from itertools import product, permutations
from math import factorial, prod, comb
from random import Random

prime = 1000003
rng = Random(730)
assert __debug__


def inv(x):
    return pow(x, -1, prime)


def rand():
    return rng.randrange(1, prime)


def mul(a, b):
    out = Counter()
    for x, cx in a.items():
        for y, cy in b.items():
            out[tuple(sorted(x + y))] += cx * cy
    return {k: v for k, v in out.items() if v}


def source():
    # Two squared 2x2 determinants. Replace every degree-two bracket by
    # E times its translated coordinate to obtain a four-site polynomial.
    out = Counter()
    def unit(i, j):
        return (int(i == 0), int(i == 1), int(j == 0), int(j == 1))
    def entry(i, j, k, l):
        x, y = unit(i, k), unit(j, l)
        top = tuple(a+b for a, b in zip(x, y))
        c = Counter({((0,)*4, top): 1})
        for pair in [(x, y), (unit(i, l), unit(j, k))]:
            c[tuple(sorted(pair))] -= 1
        return c
    for v in product((0, 1), repeat=4):
        u = tuple(1-i for i in v)
        for k, x in mul(entry(*v), entry(*u)).items():
            out[k] += (-1)**sum(v) * x
    return {k: v for k, v in out.items() if v}


def ground(q):
    e = (1, 2, 4)[q-1]
    faces = ([tuple(range(q))] * q if q < 3 else
             [tuple(j for j in range(4) if i != j) for i in range(4)])
    terms = Counter({((0,)*q,)*e: 1})
    for face in faces:
        after = Counter()
        for pi in permutations(range(q)):
            sign = (-1)**sum(x > y for i, x in enumerate(pi) for y in pi[i+1:])
            for v, c in terms.items():
                t = [list(x) for x in v]
                for i, k in zip(face, pi):
                    t[i][k] += 1
                after[tuple(map(tuple, t))] += sign*c
        terms = after
    root = Counter()
    for x, c in terms.items():
        root[tuple(sorted(x))] += c
    root = {x: c for x, c in root.items() if c}
    g = {(): 1}
    for _ in range(4//e):
        g = mul(g, root)
    return e, root, g


def change(w, i, k):
    return w[:i] + (w[i]+k,) + w[i+1:]


def test(q):
    e, root, g = ground(q)
    h = 2*min(2*q, 4)
    P = source()
    F = Counter()
    for gslots, gc in g.items():
        for pslots, pc in P.items():
            for pi in permutations(pslots):
                F[tuple(sorted(u+y for u, y in zip(gslots, pi)))] += gc*pc
    F = {k: v*inv(24) % prime for k, v in F.items() if v}
    assert P and F
    def value(poly, point):
        return sum(c*prod(point[k] for k in slots) for slots, c in poly.items()) % prime
    def up_to_two():
        return [(i, t-i) for t in range(3) for i in range(t+1)]
    keys = [u+y+x for y, x in product(up_to_two(), repeat=2)
            for u in product(range(q+3), repeat=q) if sum(u)+sum(y)-sum(x) == q]
    point = {k: rand() for k in keys}
    def translate(a, op, i, j, t):
        # Apply one exponential on the bracket generators.
        z = a.copy()
        for k in keys:
            m = k[j] if op == "R" else min(k[i], k[j])
            for s in range(1, m+1):
                c = comb(k[j], s)
                if op != "R":
                    c *= comb(k[i], s)*factorial(s)
                v = change(change(k, i, s if op == "R" else -s), j, -s)
                z[k] = (z[k]+pow(t, s, prime)*c*a[v]) % prime
        return z
    def pure(a):
        return {k[:-4]: v for k, v in a.items() if not any(k[-4:])}
    def corrected(a):
        z = pure(a)
        D = value(root, z)
        grad = Counter()
        for slots, c in root.items():
            for j, k in enumerate(slots):
                grad[k] += c*prod(z[u] for r, u in enumerate(slots) if r != j)
        p = a
        for i, j in product(range(q), range(2)):
            y = change((0,)*4, j, 1)
            x = change((0,)*4, j+2, 1)
            s = sum(v*k[i]*a[change(k, i, -1)+y] for k, v in grad.items() if k[i])
            t = sum(v*a[change(k, i, 1)+x] for k, v in grad.items())
            p = translate(p, "R", i, q+j, -s*inv(e*D))
            p = translate(p, "L", i, q+2+j, -t*inv(2*e*D))
        return value(F, p) * pow(D, h, prime) % prime
    target = corrected(point)
    assert target
    z = pure(point)
    w = {k[-4:]: rand() for k in point if sum(k[-4:-2]) == sum(k[-2:])}
    w[(0,)*4] = 1
    specialized = {k: z.get(k[:-4], 0)*w.get(k[-4:], 0) % prime for k in point}
    assert value(P, w)
    assert corrected(specialized) == pow(value(root, z), h, prime)*value(g, z)*value(P, w) % prime
    a = point
    for op, i, j in (("J", q, q+3), ("R", 0, q), ("L", q-1, q+2),
                     ("R", q-1, q+1), ("L", 0, q+3)):
        a = translate(a, op, i, j, rand())
        assert corrected(a) == target
    scale = rand()
    assert corrected({k: v*scale % prime for k, v in point.items()}) == target*pow(scale, 4+e*h, prime) % prime
    orders = []
    for op in ("R", "L"):
        params = [(i, q+j+(2 if op == "L" else 0), rand()) for i, j in product(range(q), range(2))]
        vals = []
        for t in range(6):
            z = point
            for i, j, c in params:
                z = translate(z, op, i, j, c*t)
            vals.append(value(F, z))
        k = -1
        while any(vals):
            k += 1
            vals = [(y-x) % prime for x, y in zip(vals, vals[1:])]
        assert k <= h//2
        orders.append(k)
    print("q, e, b =", q, e, 4+e*h, "terms", len(F), "degrees", orders,
          "bound", h//2, "recovery, scaling and shifts passed")


if __name__ == "__main__":
    for gap in (1, 2, 3):
        test(gap)
