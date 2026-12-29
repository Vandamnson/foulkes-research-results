"""Direct comparison of substitution and the planar formula of Section 1.

Square-zero masks record differentiated labels. The inputs are power
sums p_b and the products p_d p_(b-d) with 2 <= d <= b/2.
"""
from collections import Counter
from math import prod
from random import Random


def mult(A, B):
    c = Counter()
    for i, x in A.items():
        for j, y in B.items():
            if not i & j:
                c[i | j] += x*y
    return {i: s for i, s in c.items() if s}


def coeff(arguments, b, r):
    powers = arguments
    sums = {}
    for i in range(2, b+1):
        powers = [mult(f, g) for f, g in zip(arguments, powers)]
        values = Counter()
        for h in powers:
            values.update(h)
        sums[i] = values
    full = (1 << b)-1-(1 << r)
    return [sums[b][full]] + [
        mult(sums[d], sums[b-d]).get(full, 0) for d in range(2, b//2+1)]


def detcols(W, columns):
    A = [[row[i] for i in columns] for row in W]
    n = len(A)
    sign = prev = 1
    for k in range(n-1):
        if not A[k][k]:
            i = next((i for i in range(k+1, n) if A[i][k]), None)
            if i is None:
                return 0
            A[k], A[i] = A[i], A[k]
            sign *= -1
        for i in range(k+1, n):
            for j in range(k+1, n):
                num = A[k][k]*A[i][j]-A[i][k]*A[k][j]
                assert num % prev == 0
                A[i][j] = num//prev
        prev = A[k][k]
    return sign*A[-1][-1]


rng = Random(1907)
for b in (4, 6, 8, 10):
    W = [[rng.randint(1, 7) for j in range(b)] for i in range(b-2)]
    labels = list(range(b))
    x = W[0]

    def bracket(i, j):
        if i == j:
            return 0
        order = [i, j]+[l for l in labels if l not in (i, j)]
        inv = sum(a > c for p, a in enumerate(order) for c in order[p+1:])
        return x[i]*x[j]*(-1)**inv*detcols(W, order[2:])

    planar = [[bracket(i, j) for j in labels] for i in labels]
    assert all(not sum(row) for row in planar)
    total = [0]*(b//2)
    for r in labels:
        old = [i for i in labels if i != r]
        left, right = [], []
        for t, i in enumerate(old):
            cols = [j for j in old if i != j]
            cofac = {0: (-1)**t*detcols(W, cols)}
            for a, j in enumerate(cols):
                replaced = cols.copy()
                replaced[a] = r
                cofac[1 << j] = (-1)**t*detcols(W, replaced)
            left.append(mult(cofac, {0: x[i], 1 << i: x[r]}))
            scaled = {1 << j: planar[i][j] for j in old}
            scaled[0] = sum(scaled.values())
            right.append(mult({0: 1, 1 << i: 1}, scaled))
        orig = coeff(left, b, r)
        assert [v*prod(x) for v in orig] == coeff(right, b, r)
        total = [u+v for u, v in zip(total, orig)]
    assert not total[0] and (b == 4 or any(total))
    print('degree', b, 'receiver identities', b*len(total),
          'nonzero after averaging', sum(bool(v) for v in total))
