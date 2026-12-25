"""Contractions at a nonscalar quadratic, determinant evaluation and finite counts."""
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import prod
import operators as op

op.d = op.w = 3
P = ((2, 1, 0), (1, 2, 1), (0, 1, 3))
adj = ((5, -3, 1), (-3, 6, -2), (1, -2, 3))
det = 7
for i, j in product(range(3), repeat=2):
    assert sum(adj[i][k]*P[k][j] for k in range(3)) == det*(i == j)


def ev(f):
    out = []
    for m, coeff in f.items():
        terms = []
        for item in m:
            odd, pos, rows = item
            if rows:
                terms.append(item)
            else:
                i, j = pos
                coeff *= P[i][j]
        out.append(({tuple(terms): 1}, coeff))
    return op.combine(out)


ids = list(product(range(3), range(2)))
T = {(i, a): op.combine((op.site((i, j, k), (a,)), adj[j][k])
                        for j, k in product(range(3), repeat=2))
     for i, a in ids}


def B(f, ix):
    return ev(op.der(f, 'K', *ix))


def project(f, order):
    for ix in order:
        f = op.combine([(f, 5*det), (op.times(T[ix], B(f, ix)), -1)])
    return f


for ix, iy in product(ids, repeat=2):
    assert B(T[ix], iy) == ({(): 5*det} if ix == iy else {})
for mon in combinations_with_replacement(range(3), 4):
    q = op.site(mon, (0, 1))
    f = project(q, ids)
    assert all(not B(f, ix) for ix in ids)
    assert f == project(q, ids[::-1])
    assert f[next(iter(q))] == (5*det)**6
    assert all(not op.der(f, 'D', i, 1-i) for i in range(2))
print("36 duality entries and 15 quartic projections at det(P)=7")

# Evaluate the actual alternating tensors, discarding mixed monomials.
perms = list(permutations(range(3)))


def diag(p, q):
    out = [0, 0, 0]
    for steps, values, k in [(2, p, 0), (4, q, 1)]:
        for t in product(perms, repeat=steps):
            if all(len(set(xs)) == 1 for xs in zip(*t)):
                out[k] += prod(map(op.parity, t))*prod(values[i] for i in t[0])
    for t in product(perms, repeat=4):
        if t[0][2] != t[1][2] or t[2][2] != t[3][2]:
            continue
        if any(v[:2] != t[0][:2] for v in t):
            continue
        out[2] += prod(map(op.parity, t))*p[t[0][2]]*p[t[2][2]]*q[t[0][0]]*q[t[0][1]]
    assert out == [6*prod(p), 6*prod(q), 2*sum(
        p[i]**2*prod(q[j] for j in range(3) if j != i) for i in range(3))]
    return out


ratios = set()
for x in range(1, 13):
    A, C, D = diag([x, 1, 1], [1, 1, 1])
    ratios.add(Fraction(D**3, A**2*C**2))
assert len(ratios) == 12
print("12 distinct ratios by alternating tensor enumeration")


def parts(n, cap):
    if not n:
        yield ()
    for v in range(min(n, cap), 0, -1):
        for tail in parts(n-v, v):
            yield (2*v,)+tail


tested = 0
for e in range(12):
    for beta in parts(e, e):
        E = 2*e
        B1 = max(beta, default=0)
        for g in (1, 2, 7, 34, 135):
            lo = 3*g+50+2*E+3*B1
            for a in range(lo, lo+44, 2):
                c = a+g+2
                h = (a+3*g+6+E)//2
                X = (a-3*g-42-2*E-3*B1)//2
                assert c % 2 == 0 and a >= 3+h+len(beta)
                assert (a-3)*c+2*h-E == a*(a+g)
                assert X == a-h-e-3*(B1//2)-18
                assert (X-h) % 3 == 0 and 4 <= X <= h
                choices = [m for m in range(X//2+1) if (X-2*m) % 3 == 0]
                assert len(choices) >= 1+(a-lo)//12
                tested += 1
print(tested, "shape, threshold and independent multiplier counts")
