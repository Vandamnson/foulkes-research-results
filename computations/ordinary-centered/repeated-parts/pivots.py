"""Test a pivot switch on actual relations with no singleton site."""
from itertools import combinations
from math import prod
from sympy import Matrix, Poly, cancel, symbols, expand, zeros

z = symbols('z')


def order(f):
    a, b = cancel(f).as_numer_denom()
    assert a != 0
    return min(i for i, in Poly(a, z).monoms()) - min(i for i, in Poly(b, z).monoms())


def coordinates(C, P):
    p, b = C.shape
    free = [i for i in range(b) if i not in P]
    block = C[:, P].inv()
    assert C[:, P].det().subs(z, 0) != 0
    X = zeros(b, b-p)
    for j, i in enumerate(free):
        X[i, j] = 1
    for j, i in enumerate(P):
        X[i, :] = (-block*C[:, free])[j, :]
    assert (C*X).applyfunc(cancel) == zeros(p, b-p)
    return X.applyfunc(cancel), free


def run(p, b, r):
    # Anchor the first p-1 columns. The remaining n variables Z_i are
    # maximal minors times X_i. On C X^t = 0, sum Z_i = 0.
    n = b-p+1
    q = M = n+1
    assert M <= 2*(b-p) and b >= 2*p
    Z = symbols('v0:'+str(n))
    powers = [None, 0] + [sum(x**k for x in Z) for k in range(2, M+1)]
    E = [1]
    for k in range(1, M+1):
        E.append(expand(sum((-1)**(i-1)*E[k-i]*powers[i]
                            for i in range(1, k+1))/k))
    # Newton's e_{n+1}, with p_1 replaced by zero.
    F = E[-1]
    mons = Poly(F, *Z).monoms()
    assert F and all(1 not in a and sum(a) == M for a in mons)
    sub = {Z[0]: -sum(Z[1:])}
    assert expand(F.subs(sub)) == 0
    for x in Z:
        assert expand((F.diff(x) + prod(Z)).subs(sub)) == 0

    C = Matrix(p, b, lambda i, j: (j+2)**i)
    P = list(range(p))
    J = list(range(p, 2*p-r))
    # Retain the first r old columns. Choose an old free monomial
    # where the last site, outside J, receives the pivot X letter.
    new = P[:r] + J
    for i in range(r):
        for j in J:
            C[i, j] *= z
    for cols in combinations(range(b), p):
        assert C[:, list(cols)].det().subs(z, 1) != 0
    A, oldfree = coordinates(C, P)
    B, newfree = coordinates(C, new)
    assert (A*B[oldfree, :] - B).applyfunc(cancel) == zeros(b, b-p)
    assert (B*A[newfree, :] - A).applyfunc(cancel) == zeros(b, b-p)

    # Multiply F by the first C entry to power q at each non-anchor:
    # then every site difference is q, and u=(p-r)*M.
    sites = list(range(p-1, b))
    D = [C[:, P[:-1]+[j]].det() for j in sites]
    filler = prod(C[0, j]**q for j in sites)
    cof = Matrix([(-1)**(i+p-1)*C[[h for h in range(p) if h != i], P[:-1]].det()
                  for i in range(p)])
    grad = (cof.T*C)
    assert list(grad[:, P[:-1]]) == [0]*(p-1)
    assert list(grad[:, sites]) == D
    # The restricted gradient is -filler * product Z_i * grad.
    # Its polynomial order is additive on the factors. Work with the
    # monomials of the leading coefficient in the new free coordinates.
    def cost(R):
        return order(filler) + sum(order(c) for c in D) + sum(
            min(order(f) for f in R[j, :] if f != 0) for j in sites)
    old = cost(A) + order(grad[0, p-1])
    assert cost(A) == cost(B)
    neworder = cost(B) + min(order(grad[0, i]) for i in new if grad[0, i] != 0)
    assert neworder <= old <= (q+2)*len(J)
    mat = (C[:, new].inv()*C[:, P]).applyfunc(cancel)
    assert all(order(f) >= 0 for f in mat if f != 0)
    assert (grad[:, new]*mat - grad[:, P]).applyfunc(cancel) == zeros(1, p)
    # Product of nonzero linear factors: a leading monomial missing p
    # free sites would survive a specialization killing those sites.
    for absent in combinations(range(b-p), p):
        assert any(all(j in absent or B[i, j] == 0
                       for j in range(b-p)) for i in sites)
    bound = M-b+2*p-2
    u = (p-r)*M
    assert any(sum(x != 0 for x in a) <= p+bound and
               sum(sorted(a, reverse=True)[r:]) <= 2*bound+u+2*(p-r)
               for a in mons)
    print('p b r M terms old new cap:', p, b, r, M, len(mons), old,
          neworder, (q+2)*len(J))


if __name__ == '__main__':
    for data in [(2, 4, 1), (2, 5, 1), (3, 6, 2), (3, 6, 1),
                 (3, 7, 2), (4, 8, 2), (4, 8, 3)]:
        run(*data)
