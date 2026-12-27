"""Check collision derivatives and the leading terms using the original cofactors."""
from itertools import combinations
from math import comb
from fractions import Fraction as Q
from frames import jets, vector, p

assert __debug__


def det(cols):
    rows = [list(map(Q, col)) for col in cols]
    v = 1
    for i in range(len(rows)):
        pivot = next((k for k in range(i, len(rows)) if rows[k][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            v = -v
            rows[pivot], rows[i] = rows[i], rows[pivot]
        v *= rows[i][i]
        for k in range(i+1, len(rows)):
            if rows[k][i]:
                c = rows[k][i]/rows[i][i]
                rows[k] = [x-c*y for x, y in zip(rows[k], rows[i])]
    assert v.denominator == 1
    return int(v)


def values(a, t):
    # x=e and z has first coordinate zero. Other columns have b_j=j+1
    # with the identity as their transverse matrix.
    m = a-2
    y = [1+i for i in range(m)]
    w = [[1]+[t*i for i in y], [1]+[-t*i for i in y]]
    w += [[j+1]+[int(i == j) for i in range(m)] for j in range(m)]
    q = [(-1)**i*v[0]*det(w[:i]+w[i+1:]) for i, v in enumerate(w)]
    assert sum(q) == 0
    out = []
    for k in range(1, (a+1)//2):
        r = a-2*k
        total = 0
        for i, j in combinations(range(a), 2):
            e = [1]+[0]*r
            for l, v in enumerate(q):
                if l not in (i, j):
                    e = [1]+[x+y*v for x, y in zip(e[1:], e)]
            total += (q[i]*q[j])**k*e[r]
        out.append(total)
    return out, q


def check_order(a):
    # Each cofactor is affine in t because the two varying columns
    # move in opposite directions. Interpolate through degree a.
    table = [values(a, t)[0] for t in range(a+1)]
    q = values(a, 0)[1]
    assert q[0] == 1 and q[1] == -1
    for k, vals in enumerate(zip(*table), 1):
        f = list(vals)
        coefficients = []
        for t in range(a+1):
            coefficients.append(Q(f[0]))
            f = [Q(y-x, t+1) for x, y in zip(f, f[1:])]
        # From Newton basis to ordinary powers.
        ordinary = []
        for j in range(a, -1, -1):
            new = [0]*(len(ordinary)+1)
            for l, c in enumerate(ordinary):
                new[l] -= j*c
                new[l+1] += c
            new[0] += coefficients[j]
            ordinary = new
        r = a-2*k
        assert not any(ordinary[:r]) and ordinary[r]
        print("a", a, "k", k, "order", r, "coefficient", ordinary[r])


def collision(a):
    d = a-1
    w = [[1]+[0]*(d-1)] + [[1]+[int(i == j) for i in range(d-1)] for j in range(d-1)]
    w += [[a*a+1]+[j+1 for j in range(d-1)]]
    q = jets(w, w[0])
    mask = (1 << a)-2
    coeff = [vector(q, k).get(mask, 0) for k in range(1, (a+1)//2)]
    assert coeff[0] and not any(coeff[2:])
    assert (comb(a, 2)*coeff[1]+2*comb(a-2, 2)*coeff[0]) % p == 0
    print("collision", a, coeff, "combination", 0)


if __name__ == "__main__":
    for a in (5, 7, 9, 11, 13):
        check_order(a)
        collision(a)
