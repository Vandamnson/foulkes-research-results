"""Symbolic identities for zero, one and two marked letters.

Use S for a set of z sites and O for its complement of h sites.
The only nonzero exterior w is w_0=t, with w_receiver=-1.
In row kab, use [t^k] after setting the two coordinates to unit
lists supported at a and b, and their receiver coordinates to -1.
"""
from itertools import product
from sympy import Matrix, Poly, S, factor, ff, prod, rf, symbols

assert __debug__
z, h, g, t, T = symbols('z h g t T')
N = h+z
q = symbols('q0:2')


def row(k, a, b=None):
    n = max(a, b or 0)+1
    ans = [S.Zero]*(2 if b is None else 6)
    for inside in product((0, 1), repeat=n):
        p = sum(inside)
        weight = ff(z, p)*ff(h, n-p)/ff(N, n)
        Q = q[0]*(1-inside[0])
        A = [1+t*(int(i == 0)*T+Q) for i in range(n)]
        # Beyond these n sites A_j=1+t*Q, with Q square-zero.
        base = (1+(z-p)*t*Q)*prod(x for x, c in zip(A, inside) if c)

        def total(i):
            return T*(1+t*int(i == 0))

        def selected(i):
            return inside[i]*A[i]

        if b is None:
            terms = [total(a), selected(a)]
        else:
            diagonal_O = sum(A[i]**2*(int(i == a == b)
                                - q[i]*(int(i == a)+int(i == b)))
                             for i in range(n) if not inside[i])
            terms = [total(a)*total(b), total(a)*selected(b),
                     selected(a)*total(b), selected(a)*selected(b),
                     int(a == b)*selected(a)**2, diagonal_O]
        for j, expr in enumerate(terms):
            for powers, c in Poly(base*expr, t, T, *q[:n]).terms():
                if powers[0] != k or max(powers[2:]) > 1:
                    continue
                u, v = powers[1], sum(powers[2:])
                ans[j] += weight*c*(-1)**v*rf(h+g, u)/rf(g, u+v)
    return [factor(e) for e in ans]


def check(label, mat, proposed):
    actual = factor(mat.det(method='domain-ge'))
    assert factor(actual-proposed) == 0
    print(label, mat.shape, 'determinant')
    print(actual)


if __name__ == '__main__':
    single = Matrix([row(k, 0) for k in (0, 1)])
    check('one', single, h*z*(g+h)*(g+2*N)/(g**2*N**2))
    rows = ('000', '001', '100', '101', '110', '200')
    two = Matrix([row(*map(int, key)) for key in rows])
    check('two with z=1', two[:5, (0, 1, 2, 3, 5)].subs(z, 1),
          -h*(g+h)**3*(h-1)*(g+h+1)*(g+h+3)*(g+2*h+3)**2
          /(g**4*(g+1)**3*(h+1)**5))
    check('two with z>=2', two,
          -h**4*z**4*(g+h)**3*(h-1)*(z-1)*(g+h+1)*(g+N+2)*(g+2*N+1)**2
          *(2*g**2+3*g*N+8*g+8*N+8)/(g**5*(g+1)**4*(g+2)*N**6*(N-1)**3))
