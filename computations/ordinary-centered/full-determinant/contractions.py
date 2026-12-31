"""Evaluate all constructions in Cubics.md directly from the stated cubic forms.

Requires SymPy. No plethysm or representation theory packages are used.
"""
from functools import cache
from itertools import permutations
from sympy import Matrix, diff, expand, hessian, prod, symbols


Z = symbols('z1:14')
X, Y, W, T = (symbols(v + '1:4') for v in 'xywt')
x, y, w = X[:2], Y[:2], W[:2]
fermat = Z[0]**3 + Z[1]**3


def at(poly, point):
    return poly.subs({s: (point[i] if i < len(point) else 0)
                      for i, s in enumerate(Z)})


def diagonal(a, b):
    """Assignment (1) with K = x_1^a x_2^b."""
    return fermat + 3 * sum(Z[i+2]**2 * Z[int(i >= a)] for i in range(a+b))


def D(poly, d, var):
    return expand(at(hessian(poly, Z[:d]) / 6, var).det())


def Q(poly, d, var_w, var_x):
    M = at(hessian(poly, Z[:d]) / 6, var_x)
    b = at(Matrix([diff(poly, a)/3 for a in Z[:d]]), var_w)
    bordered = M.row_join(b).col_join(b.T.row_join(Matrix([[0]])))
    return expand(-bordered.det())


def B(poly, var):
    return expand(hessian(at(poly, var), var).det() / 36)


def J(poly, var):
    f, b = at(poly, var), B(poly, var)
    return expand((diff(f, var[0])*diff(b, var[1]) - diff(f, var[1])*diff(b, var[0]))/3)


@cache
def operators(args):
    factors = []
    for p in permutations(range(len(args))):
        sign = (-1)**sum(a > b for i, a in enumerate(p) for b in p[i+1:])
        factors.append((sign, tuple(arg[i] for arg, i in zip(args, p))))
    return factors


def omega(poly, *args, power=1):
    for _ in range(power):
        poly = expand(sum(sign * diff(poly, *indices)
                          for sign, indices in operators(args)))
    return poly


def first(poly):
    return poly.subs({x[0]: 1, y[0]: 1, x[1]: 0, y[1]: 0})


def tall(h):
    d = h + 2
    if h % 2 == 0:
        t = (h - 4)//2
        f = diagonal(h//2, h//2)
        return omega(D(f, d, x) * at(f, y)**2 * B(f, y)**t, x, y, power=d)
    t = (h - 3)//2
    f = diagonal(t, t+3)
    g = omega(Q(f, d, w, x) * B(f, y)**t, w, x, power=4)
    return omega(g, x, y, power=2*t)


def pair11():
    u = symbols('u')
    f = fermat + Z[2]**3 + u * prod(Z[:3])
    g = prod(at(f, var) for var in (X, Y, W, T))
    for triple in [(X,Y,W), (X,Y,T), (X,W,T), (Y,W,T)]:
        g = omega(g, *triple)
    return expand(g).coeff(u, 1)


def pair12():
    f = fermat + Z[2]**3 + 3 * Z[2] * Z[3]**2
    g = Q(f, 4, W, X) * at(f, Y)
    g = omega(omega(g, W, Y), W, X)
    return omega(g, W, X, Y, power=2)


def pair22():
    f = diagonal(1, 1)
    return omega(D(f, 4, x) * D(f, 4, y), x, y, power=4)


def offset2():
    f, g, h = 3*Z[0]**2*Z[1], diagonal(0, 1), diagonal(2, 0)
    return (first(B(f, x)),
            first(omega(D(g, 3, x) * at(g, y), x, y, power=2)),
            first(omega(D(h, 4, x) * B(h, y), x, y, power=2)))


def offset4():
    g, h = fermat + 6*prod(Z[:3]), diagonal(1, 1)
    return (omega(B(fermat, x) * B(fermat, y), x, y, power=2),
            omega(D(g, 3, x) * J(g, y), x, y, power=3),
            omega(D(h, 4, x) * B(h, y)**2, x, y, power=4))


if __name__ == '__main__':
    a, b, c = (pair11(), pair12(), pair22())
    print('Pairs (1,1) linear coefficient, (1,2), (2,2):', a, b, c)
    assert (abs(a), b, c) == (5184, 576, 96)
    left, right = offset2(), offset4()
    print('Offset 2:', left)
    print('Offset 4:', right)
    assert left == (-1, 12, -6) and right == (-2, 72, 96)
    for h in range(3, 12):
        value = tall(h)
        print('Height', h, 'value', value)
        assert value.is_Integer and value != 0
    print('PASS')
