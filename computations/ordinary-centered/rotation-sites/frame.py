"""A frame on traceless cubics and an exact Jacobian by interpolation."""
from fractions import Fraction as Q
from itertools import product
from math import comb

idx = range(3)


def det(rows):
    if not rows:
        return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in rows[1:]])
               for i, x in enumerate(rows[0]))


def invariants(q):
    a, b, c, d, e, f, g = q
    D = {(0, 0, 0): a, (0, 0, 1): b, (0, 0, 2): c,
         (0, 1, 1): d, (0, 1, 2): e, (1, 1, 1): f, (1, 1, 2): g,
         (0, 2, 2): -a-d, (1, 2, 2): -b-f, (2, 2, 2): -c-g}
    t = {(i, j, k): D[tuple(sorted([i, j, k]))] for i, j, k in product(idx, repeat=3)}
    assert all(sum(t[i, j, j] for j in idx) == 0 for i in idx)
    A = [[sum(t[i, k, l]*t[j, k, l] for k, l in product(idx, repeat=2))
          for j in idx] for i in idx]
    v = [sum(t[i, j, k]*A[j][k] for j, k in product(idx, repeat=2)) for i in idx]
    w = [sum(A[i][j]*v[j] for j in idx) for i in idx]
    u = [sum(A[i][j]*w[j] for j in idx) for i in idx]
    values = (sum(A[i][i] for i in idx), sum(x*x for row in A for x in row),
              det(A), sum(x*x for x in w), det([v, w, u]))
    return values, [v, w, u]


def jacobian(q, step):
    # [x]p(x) = sum_{i=1}^d (-1)^(i+1) binom(d,i) (p(i)-p(0))/i.
    base = invariants(q)[0]
    result = []
    for j in range(4):
        table = [invariants([s+i*step*(j == r) for r, s in enumerate(q)])[0]
                 for i in range(11)]
        row = []
        for r, d in enumerate([2, 4, 6, 10]):
            val = sum((-1)**(i+1)*comb(d, i)*Q(table[i][r]-base[r], step*i)
                      for i in range(1, d+1))
            assert val.denominator == 1
            row.append(int(val))
        result.append(row)
    return result


if __name__ == "__main__":
    q = (1, 1, 0, 1, 1, 0, 0)
    values, frame = invariants(q)
    assert values == (28, 338, 380, 23604, -139816)
    J = jacobian(q, 1)
    assert J == jacobian(q, -1) and det(J) == 40267008
    print("frame", frame, "invariants", values)
    print("Jacobian by coordinate", J, "determinant", det(J))
    for M in range(253):
        for l in range(200*(M+1), 200*(M+1)+28):
            m = l//28
            for l0 in {0, M, M//2}:
                y = 2*((l-l0)//4)
                x = l-l0-y
                assert x >= 7*m+21*(l0+M)+14
                assert y*3 >= l and 20*(y//20) <= y
                assert (y//20+1)*60 >= l
    print("degree estimates at the proposed onset through tail size 252")
