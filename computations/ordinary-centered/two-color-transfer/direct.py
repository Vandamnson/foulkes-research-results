"""Direct exact small-gap boundary checks. Requires only Python 3.9+.

For receivers u,v and t-th singleton defect at i, the unprojected transfer
equals the coefficient of all r_j s_j (j old) in

 (x_i-r_i*x_u-s_i*x_v)^t [A B]^(p-t) [A B i]^t
 A=z_u+sum_j r_j z_j, B=z_v+sum_j s_j z_j.

The first minor uses the first two of the three coordinates. This program
expands in the six ordinary A and B coordinates before coefficient extraction.
No binary projection, transvection, or choice of receiver subgroup is used
to compute the coefficients. Closed forms are evaluated only afterwards.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, factorial
from fractions import Fraction


def permutation_sign(items):
    return (-1) ** sum(a > b for a, b in combinations(items, 2))


def multiply(f, g):
    z = defaultdict(int)
    for a, u in f.items():
        for b, v in g.items():
            z[tuple(x+y for x, y in zip(a, b))] += u*v
    return {a: u for a, u in z.items() if u}


def product(factors, n):
    poly = {(0,)*n: 1}
    for f in factors:
        poly = multiply(poly, f)
    return poly


def linear_form(vec):
    return {tuple(int(j == i) for j in range(len(vec))): v
            for i, v in enumerate(vec) if v}


def pair_matrix(vec):
    result = {}
    for a, b, h in permutations(range(3)):
        key = tuple(int(j in (a, b + 3)) for j in range(6))
        if vec[h]:
            result[key] = permutation_sign((a, b, h))*vec[h]
    return result


E1, E2, E3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


@lru_cache(None)
def bare_transfer(p, t, zi):
    return product([pair_matrix(E3)]*(p-t) + [pair_matrix(zi)]*t, 6)


@lru_cache(None)
def positive_part(t, xi, xu, xv):
    # Key (r_i exponent, s_i exponent, second parameter exponent).
    coeffs = {(0, 0, 0): 1}
    for _ in range(t):
        res = defaultdict(int)
        for (r, s, h), v in coeffs.items():
            for dr, ds, weights in ((0, 0, xi), (1, 0, xu), (0, 1, xv)):
                if r+dr > 1 or s+ds > 1:
                    continue
                for dh, scalar in enumerate(weights):
                    if scalar:
                        res[r+dr, s+ds, h+dh] += v*scalar*(-1)**(dr+ds)
        coeffs = dict(res)
    return coeffs


@lru_cache(None)
def polar_coeff(directions):
    return product([linear_form(d) for d in directions], 3)


@lru_cache(None)
def coefficient(alpha, base, directions):
    # Coefficient of prod_j r_j in (base + sum_j r_j direction_j)^alpha.
    value = 0
    for multi, coef in polar_coeff(directions).items():
        for a, h, c in zip(alpha, multi, base):
            if h > a:
                coef = 0
                break
            coef *= factorial(a)//factorial(a-h) * c**(a-h)
        value += coef
    return value


def explicit_input(p, t):
    n = p//2
    if t == 2:
        z = [E3] + 2*[E1, E2, (1, 1, 0)] + (n-4)*[E1] + (n-3)*[E2]
        x = [(0, 0), (1, 0), (1, 0), (-1, 0), (0, 1), (0, 1), (0, -1)]
    else:
        z = [E3, E1, (1, 0, 1)] + [E1]*(n-3) + [E2]*n
        x = [(1, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]
    x += [(0, 0)]*(p-len(x))
    assert len(x) == len(z) == p
    assert all(sum(xi[j]*zi[l] for xi, zi in zip(x, z)) == 0
               for j in range(2) for l in range(3))
    assert all(xa*xb == 0 for xa, xb in x)
    return x, z


def direct(p, t):
    x, z = explicit_input(p, t)
    total = 0
    for u, v in combinations(range(p), 2):
        old = [j for j in range(p) if j != u and j != v]
        for i in old:
            for (r, s, b), val in positive_part(t, x[i], x[u], x[v]).items():
                if b != (1 if t == 2 else 2) or not val:
                    continue
                U = tuple(sorted(z[j] for j in old if j != i or r == 0))
                V = tuple(sorted(z[j] for j in old if j != i or s == 0))
                for a, c in bare_transfer(p, t, z[i]).items():
                    total += val*c*coefficient(a[:3], z[u], U)*coefficient(a[3:], z[v], V)
    return total


def expected(p, t):
    n = p//2
    if t == 2:
        scale = 1
        for d in range(p-3, p+1):
            scale *= d*(d+1)
        return (Fraction(2*(comb(p, 2)+p-3), 36*comb(p, 2))*scale
                * (-1)**(n-2)*comb(p-4, n-2)*factorial(n-2)**4)
    w = comb(p, t) + (-1)**(t-2)*comb(p-2, t-2) - 2*(t == 3) + 9*(t == 4)
    return (-Fraction(t*(t-1), 36*comb(p, t))*w
            * (-1)**n*comb(p, n)*factorial(n)**4)

if __name__ == '__main__':
    for p in [8, 10, 12, 16, 20]:
        for t in range(2, 3 if p == 8 else p+1):
            value = direct(p, t)
            formula = expected(p, t)
            print(f'p={p:2d}, t={t:2d}: {value}')
            assert value != 0 and value == formula, (p, t, value, formula)
