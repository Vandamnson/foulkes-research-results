"""Recompute the finite matrix using ordinary function values modulo
10009. Check the symbolic rows by enumerating placements and
interpolating ordinary evaluations over Q on small parameters.
"""
from itertools import combinations, product
from math import comb, factorial as fac, prod
from pathlib import Path
from random import Random
from fractions import Fraction as Q
from sympy import Matrix, Rational
import coefficients as sym

assert __debug__
MOD = 10009


def weights(n, power):
    # Extract [t^power] from values at 0,...,n by Lagrange interpolation.
    out = []
    for i in range(n+1):
        p = [1]
        denom = 1
        for j in range(n+1):
            if i == j:
                continue
            p = [a-b*j for a, b in zip([0]+p, p+[0])]
            denom *= i-j
        out.append(Q(p[power], denom))
    return out


def mod(q):
    return q.numerator*pow(q.denominator, -1, MOD) % MOD


def exceptional():
    lines = Path(__file__).with_name('moments.txt').read_text().splitlines()
    wanted = Matrix([list(map(int, s.split())) for s in lines[1:11]])
    assert wanted.det() == int(lines[11].split()[1])
    tcoef = list(map(mod, weights(14, 7)))
    first, second = weights(5, 1), weights(5, 2)
    rng = Random(751)
    rows = []
    for row in range(10):
        X = [[rng.randrange(-3, 4) for j in range(3)] for i in range(8)]
        X[7][1:] = [-sum(v[j] for v in X[:7]) for j in (1, 2)]
        w = [rng.randrange(-5, 6) for j in range(8)]
        acc = [0]*10
        for i in range(8):
            dcoef = [mod(5*y-6*w[i]*z) for y, z in zip(first, second)]
            others = [j for j in range(8) if i != j]
            for flags in product((0, 1), repeat=7):
                sign = (-1)**(7-sum(flags))
                for t in range(1, 15):
                    T = 1-t*sum(flags)
                    if T == 0:
                        continue
                    h = sum(t*f*w[j] for j, f in zip(others, flags))-w[i]
                    E = sign*pow(T, 4, MOD)*tcoef[t] % MOD
                    terms = [(w[j]*T+h, X[j][0]+t*f*X[i][0],
                              X[j][1]+t*f*X[i][1], X[j][2]+t*f*X[i][2])
                             for j, f in zip(others, flags)]
                    for ell, deriv in enumerate(dcoef):
                        # Aggregate the ordered-pair sum at these numerical inputs.
                        x = x2 = x3 = su = sv = u1 = v1 = u2 = v2 = 0
                        u3 = v3 = uv = uv1 = uv2 = uv3 = 0
                        for ww, c, u, v in terms:
                            f = ww-ell
                            c, u, v = c*f, u*f, v*f
                            b = c*c
                            a = c*b
                            x += c
                            x2 += b
                            x3 += a
                            su += u
                            sv += v
                            u1 += u*c
                            v1 += v*c
                            u2 += u*b
                            v2 += v*b
                            u3 += u*a
                            v3 += v*a
                            uv += u*v
                            uv1 += u*v*c
                            uv2 += u*v*b
                            uv3 += u*v*a
                        A = x*x2-x3
                        values = (x*uv2-uv3, u2*v1-uv3, sv*(x*u2-u3),
                                  v2*u1-uv3, x2*uv1-uv3, sv*(x2*u1-u3),
                                  su*(x*v2-v3), su*(x2*v1-v3), A*su*sv, A*uv)
                        scalar = E*deriv % MOD
                        for j, val in enumerate(values):
                            acc[j] += scalar*val
        acc = [v % MOD for v in acc]
        assert acc == [int(x) % MOD for x in wanted.row(row)]
        rows.append(acc)
    assert Matrix(rows).det() % MOD == 8548
    print('10 by 10 evaluations identical modulo', MOD, 'determinant residue', 8548)


def placement(z, h, g, e, k, a, b):
    n, A = z+h, h+g-1
    ans = [0]*(2 if e == 1 else 6)
    L, R = weights(A+z+2*e, h), weights(z+e, k)
    for sites in combinations(range(n), z):
        other = [i for i in range(n) if i not in sites]
        for choice in product((0, 1), repeat=h):
            sign = (-1)**(h-sum(choice))
            for t, lc in enumerate(L):
                q = [0]*n
                for j, bit in zip(other, choice):
                    q[j] = t*bit
                T = 1-sum(q)
                for u, rc in enumerate(R):
                    v = [1+u*(q[0]+T*int(j==0)) for j in range(n)]
                    scale = sign*lc*rc*T**A*prod(v[j] for j in sites)
                    x = [(int(j==a)-q[j])*v[j] for j in range(n)]
                    y = [(int(j==b)-q[j])*v[j] for j in range(n)]
                    X, Y = sum(x[i] for i in sites), sum(y[i] for i in sites)
                    values = [sum(x), X] if e == 1 else [
                        sum(x)*sum(y), sum(x)*Y, X*sum(y), X*Y,
                        sum(x[i]*y[i] for i in sites), sum(x[i]*y[i] for i in other)]
                    for j, val in enumerate(values):
                        ans[j] += scale*val
    denom = comb(n, z)*(-1)**h*(fac(A)//fac(A-h))
    return [Rational(v/denom) for v in ans]


if __name__ == '__main__':
    for z, h, g, e in [(1, 1, 2, 1), (3, 2, 4, 1), (1, 2, 1, 2),
                       (2, 2, 1, 2), (3, 3, 2, 2)]:
        tests = [(0, 0, None), (1, 0, None)] if e == 1 else [
            tuple(map(int, w)) for w in ('000', '001', '100', '101', '110', '200')]
        for k, a, b in tests:
            ref = [v.subs({sym.z:z, sym.h:h, sym.g:g}) for v in sym.row(k, a, b)]
            assert placement(z, h, g, e, k, a, b) == ref
        print('z h g e', z, h, g, e, 'entries', len(tests)*len(ref))
    exceptional()
