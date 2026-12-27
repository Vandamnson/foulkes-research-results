"""Test the formula using determinants on a simplex frame.
A moment is specified by its X indices, auxiliary indices and h exponent.
A polynomial key records a squarefree set, a Taylor order and a loss of T factors.
"""
from collections import defaultdict
from fractions import Fraction as Q
from math import factorial as fac, perm

assert __debug__


def atom(v, mask=0, order=0, loss=0):
    return {(mask, order, loss): v} if v else {}


def add(*polys):
    out = defaultdict(int)
    for f in polys:
        for k, v in f.items():
            out[k] += v
    return {k: v for k, v in out.items() if v}


def mul(*polys):
    out = atom(1)
    for f in polys:
        tmp = defaultdict(int)
        for (i, e, c), x in out.items():
            for (j, h, d), y in f.items():
                if i & j == 0 and e+h <= 2:
                    tmp[i | j, e+h, c+d] += x*y
        out = {k: v for k, v in tmp.items() if v}
    return out


def moments(blocks, rows, total=None):
    result = atom(1)
    for x, b, k in blocks:
        assert len(x) == len(b)+k > 0
        if total is not None and len(x) == k == 1:
            value = total[x[0]]
        else:
            value = add(*(mul(*(X[l] for l in x), *(B[l] for l in b), *([h]*k))
                          for X, B, h in rows))
        result = mul(result, value)
    return result


def null(rows):
    x, b, h = rows[0]
    return ([0]*len(x), [0]*len(b), 0)


def compact(rows, shift, i, t, blocks):
    # T itself has been removed from each of the nominal T factors.
    # Keep just the loss if we take a term without T.
    X, B, h = rows[i]
    others = [(1 << j, row) for j, row in enumerate(rows) if j != i]
    M = add(atom(shift), atom(h, loss=1), atom(1, order=1, loss=1),
            *(atom(-v, mask, loss=1) for mask, (_, _, v) in others))
    new = []
    for mask, (Y, C, l) in others:
        y = [add(atom(v), atom(w, mask)) for v, w in zip(Y, X)]
        b = [add(atom(v), atom(-w, loss=1),
                 *(atom(D[k], n, loss=1) for n, (_, D, _) in others))
             for k, (v, w) in enumerate(zip(C, B))]
        u = add(atom(l), atom(-h, loss=1), atom(-1, order=1, loss=1),
                *(atom(v, n, loss=1) for n, (_, _, v) in others))
        new.append((y, b, u))
    total = [add(atom(sum(y[k]*v for y, _, v in rows)), atom(w, order=1))
             for k, w in enumerate(X)]
    return mul(*([M]*t), moments(blocks, new, total))


def evaluate(poly, a):
    out = [Q(0)]*3
    for (mask, e, loss), v in poly.items():
        j = mask.bit_count()
        if loss <= 2+j:
            out[e] += Q(v*(-1)**j*2, perm(a, loss)*fac(2+j-loss))
    return out


def det(columns):
    mat = [list(col) for col in columns]
    assert all(len(row) == len(mat) for row in mat)
    sign, previous = 1, 1
    for j in range(len(mat)-1):
        if not mat[j][j]:
            k = next((k for k in range(j+1, len(mat)) if mat[k][j]), None)
            if k is None:
                return 0
            mat[j], mat[k] = mat[k], mat[j]
            sign *= -1
        pivot = mat[j][j]
        for k in range(j+1, len(mat)):
            for l in range(j+1, len(mat)):
                n = mat[k][l]*pivot-mat[k][j]*mat[j][l]
                assert n % previous == 0
                mat[k][l] = n//previous
        previous = pivot
    return sign*mat[-1][-1]


def minor(cols, moved, epsilon):
    # Multilinearity leaves at most one replacement by the common vector.
    f = atom(det(cols))
    for j, mask in moved:
        c = det(cols[:j]+[epsilon]+cols[j+1:])
        f = add(f, atom(c, mask=mask or 0, order=int(mask is None)))
    return f


def literal(w, h, i, t, blocks, k, p):
    # Differentiate actual homogeneous products of minors.
    d = len(w)
    a, m = d+1, d-1
    r = t+sum(e for _, _, e in blocks)
    z = [sum(w[j][l]*h[j] for j in range(d)) for l in range(d)]
    rem = [j for j in range(d) if j != i]
    cols = [w[j][:-1] for j in rem]
    moved = [(j, 1 << j) for j in range(m)]
    u = w[i][:-1]
    base = minor(cols, moved, u)
    big = minor([w[j] for j in rem]+[z], moved+[(m, None)], w[i])
    bcols = [[int(j == m-p+l) for j in range(m)] for l in range(p)]
    values = []
    for j in range(m):
        x = [add(atom(cols[j][l]), atom(u[l], 1 << j)) for l in range(k)]
        rest = [(l, mask) for l, mask in moved if l != j]
        def replace(col, changes):
            return minor(cols[:j]+[col]+cols[j+1:], changes, u)
        values.append((x, [replace(col, rest) for col in bcols],
                       replace(z[:-1], rest+[(j, None)])))
    weight = sum(len(b) for _, b, _ in blocks)
    total = mul(*([base]*(a-r-weight)), *([big]*t), moments(blocks, values))
    return [Q((-1)**(i+m)*total.get(((1 << m)-1, e, 0), 0), fac(a)//2)
            for e in range(3)]


def moment(n, neg=0, idx=0):
    return ((idx,)*n, (0,)*neg, n-neg)


if __name__ == '__main__':
    from random import Random
    rng = Random(381)
    for a in [5, 7, 9]:
        d, m = a-1, a-2
        w = [[-1]*m+[1]]+[[int(l == j) for l in range(d)] for j in range(m)]
        assert det([v[:-1] for v in w[1:]]) == 1
        trials = [(3, []), (2, [moment(1)]), (1, [moment(2)]),
                  (0, [moment(1), moment(2, idx=1)]),
                  (0, [moment(3)]), (1, [moment(3, 1)]),
                  (0, [moment(2, 1), moment(2, idx=1)])]
        if a >= 7:
            trials.extend([(0, [moment(2, 1), moment(4)]), (2, [moment(4, 1)]),
                           (1, [moment(3, 2), moment(1)])])
        count = nz = 0
        for t, blocks in trials:
            k, p = 2, 1
            shift = rng.randint(1, 9)
            rows = [(v[:k], [int(j == m)], rng.randint(-8, 8)) for j, v in enumerate(w)]
            h = [l+shift for _, _, l in rows]
            assert all(sum(x[l] for x, _, _ in rows) == 0 for l in range(k))
            assert all(sum(x[l]*b[0] for x, b, _ in rows) == 0 for l in range(k))
            for i in range(d):
                lhs = literal(w, h, i, t, blocks, k, p)
                rhs = evaluate(compact(rows, shift, i, t, blocks), a)
                assert lhs == rhs, (a, i, t, blocks, lhs, rhs)
                count += len(lhs)
                nz += sum(bool(x) for x in lhs)
        print('a', a, 'direct coefficients', count, 'nonzero', nz)
