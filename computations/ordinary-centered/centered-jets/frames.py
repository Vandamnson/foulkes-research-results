"""Compute the vanishing spaces directly and compare with the shifted slot weights."""
from itertools import product
from math import comb, prod
from functools import lru_cache
import sympy as sp

assert __debug__


@lru_cache(None)
def weak(total, size):
    if size == 1:
        return ((total,),)
    return tuple((i,) + t for i in range(total + 1) for t in weak(total - i, size - 1))


@lru_cache(None)
def kostka(shape, weight):
    if not weight:
        return int(not any(shape))
    if sum(weight) != sum(shape):
        return 0
    return sum(kostka(nu, weight[:-1]) for nu in
               product(*(range(low, top + 1) for top, low in zip(shape, shape[1:] + (0,))))
               if sum(nu) == sum(shape) - weight[-1])


def predicted(m, d):
    e = d - sum(m)
    c = tuple(t + e for t in m)
    if min(c) < 0:
        return 0
    h = len(m) - 1
    if e <= 0:
        return prod(comb(t + h - 1, h - 1) for t in c)
    result = 0
    for shape in weak(d, h):
        if tuple(sorted(shape, reverse=True)) != shape:
            continue
        nu = tuple(t + e for t in shape)
        result += kostka(nu, c) * kostka_dimension(shape)
    return result


def kostka_dimension(shape):
    h = len(shape)
    pairs = [(i, j) for i in range(h) for j in range(i+1, h)]
    return prod(shape[i]-shape[j]+j-i for i, j in pairs) // prod(j-i for i, j in pairs)


def direct(m, d):
    # Keep the first h sites independent. The first h tests are monomial.
    # To test the final site replace site h by minus the sum of the others.
    h = len(m) - 1
    exps = [v for v in weak(d, h*h)
            if all(sum(v[j*h:(j+1)*h]) >= m[j] for j in range(h))]
    if not exps or m[-1] == 0:
        return len(exps)
    z = sp.symbols('z:' + str(h*h))
    y = z[:-h] + tuple(-sum(z[j::h]) for j in range(h))
    rows = {}
    entries = {}
    for i, v in enumerate(exps):
        for q, a in sp.Poly(prod(x**t for x, t in zip(y, v)), *z).terms():
            if sum(q[-h:]) < m[-1]:
                entries[rows.setdefault(q, len(rows)), i] = a
    return len(exps) - sp.SparseMatrix(len(rows), len(exps), entries).to_DM().rank()


for m, values in [((1, 2, 2), (2, 3, 4, 5, 6, 8)), ((0, 1, 2), (2, 3, 4, 6)),
                  ((1, 1, 1, 1), (2, 3, 4, 5)), ((0, 1, 1, 2), (3, 4, 5)),
                  ((1, 1, 2, 2), (4, 5, 6))]:
    for d in values:
        dim = direct(m, d)
        assert dim == predicted(m, d), (m, d, dim, predicted(m, d))
        print('orders', m, 'degree', d, 'excess', d-sum(m), 'dimension', dim)

x = sp.Matrix(2, 3, sp.symbols('x:6'))
p = [(-1)**j * x[:, [k for k in range(3) if k != j]].det() for j in range(3)]
y = sp.Matrix(2, 3, sp.symbols('y:6'))
P = dict(zip(y, x*sp.diag(*p)))
det = y[:, :2].det()


def phi(m, g):
    return sp.cancel(g.xreplace(P) / prod(t**u for t, u in zip(p, m)))


for m, g in [((2, 1, 2), det*y[0, 0]*y[1, 2]),
             ((1, 1, 1), y[0, 0]*y[1, 1]*y[1, 2]),
             ((1, 1, 1), y[0, 0]*y[1, 1]*y[0, 2]**2)]:
    G = phi(m, g)
    assert sp.denom(G) == 1
    e = sp.Poly(g, *y).total_degree() - sum(m)
    centered = {y[r, 2]: -y[r, 0]-y[r, 1] for r in range(2)}
    assert sp.cancel((G.xreplace(dict(zip(x, y)))-det**e*g).xreplace(centered)) == 0
    for i, j in product(range(3), repeat=2):
        if i == j:
            continue
        new = tuple(u - (i == k) + (j == k) for k, u in enumerate(m))
        Lg = m[j]*g + sum(y[t,j]*(sp.diff(g, y[t,i])-sp.diff(g, y[t,j])) for t in range(2))
        EG = sum(x[t,j]*sp.diff(G, x[t,i]) for t in range(2))
        assert sp.expand(phi(new, Lg) - EG) == 0
    print('inverse and six labeled transfers at excess', e, 'verified')
