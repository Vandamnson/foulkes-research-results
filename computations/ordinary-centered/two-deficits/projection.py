"""Test the ordered degree loss of the projector in Section 3."""
from collections import Counter
from math import comb
from recovery import rank


def shift(p, ops):
    a = Counter()
    for u, x in p.items():
        for i, j, c in ops:
            if u[j]:
                v = list(u)
                v[i] += 1
                v[j] -= 1
                a[tuple(v)] += x*c*u[j]
    return Counter({v: y for v, y in a.items() if y})


# Polynomial coordinates a,b,c,d,e,f in the upper triangle of a symmetric
# three by three matrix, in the order 11,12,13,22,23,33.
L = [[(0, 2, 1), (1, 4, 1), (2, 5, 2)], [(1, 2, 1), (3, 4, 1), (4, 5, 2)]]
R = [[(2, 0, 2), (4, 1, 1), (5, 2, 1)], [(2, 1, 1), (4, 3, 2), (5, 4, 1)]]


def laplace(p):
    a = shift(shift(p, L[0]), R[0])
    a.update(shift(shift(p, L[1]), R[1]))
    return a


def multiply(p, q):
    a = Counter()
    for v, x in p.items():
        for w, y in q.items():
            a[tuple(i+j for i, j in zip(v, w))] += x*y
    return a


def delta(m):
    return {(m-i, 2*i, 0, m-i, 0, 0): (-1)**i*comb(m, i) for i in range(m+1)}


det = {(1, 0, 0, 1, 0, 1): 1, (0, 2, 0, 0, 0, 1): -1,
       (0, 0, 2, 1, 0, 0): -1, (1, 0, 0, 0, 2, 0): -1, (0, 1, 1, 0, 1, 0): 2}

for j in range(1, 6):
    m = 2*j+1
    p = multiply(delta(m), {(0, 0, 0, 0, 0, j): 1})
    q = delta(m-j)
    for i in range(j):
        q = multiply(q, det)
    assert not shift(q, L[0]) and not shift(q, L[1])
    # p is a nonzero multiple of q modulo the image of the self-adjoint
    # operator T. This identifies its orthogonal projection up to scale.
    basis = []
    r = p
    for i in range(j):
        r = laplace(r)
        basis.append(r)
    assert rank(basis) == j
    assert rank(basis+[p]) == rank(basis+[q]) == rank(basis+[p, q]) == j+1
    assert m-j >= m-2*j
    print('W degree', 2*j, 'input power', m, 'retained', m-j,
          'determinant power', j, 'rank before quotient', j+1)
