"""Two simultaneous systems with odd off-diagonal blocks at a cubic frame."""
from itertools import combinations, combinations_with_replacement
from fractions import Fraction
from pivots import setup, rank, op, eval_q


def independent(i, v, j, ops, other):
    diag, cross = [], []
    for a in combinations(range(3), i):
        for pos in combinations_with_replacement(range(3), 1+i+v-j):
            x = op.site(pos+(3,)*j, a+(3,)*v)
            row = [eval_q(op.der(x, *g)) for g in ops]
            if rank(diag+[row]) > len(diag):
                diag.append(row)
                cross.append([op.der(x, *g) for g in other])
    assert len(diag) == len(ops)
    # Each pivot hits exactly one form at this frame.
    perm = [next(i for i, z in enumerate(row) if z) for row in diag]
    assert all(sum(z != 0 for z in row) == 1 for row in diag)
    scaled = []
    for k in range(len(ops)):
        i = perm.index(k)
        scaled.append([op.combine([(z, Fraction(1, diag[i][k]))]) for z in cross[i]])
    return scaled


def mul(x, y):
    return [[op.combine([(op.times(a, b), 1) for a, b in zip(row, col)])
             for col in zip(*y)] for row in x]


def add(x, y, sign=1):
    return [[op.combine([(a, 1), (b, sign)]) for a, b in zip(r, s)]
            for r, s in zip(x, y)]


def test(D, B, fst, snd):
    x = independent(*fst, D, B)
    y = independent(*snd, B, D)
    n = len(D)+len(B)
    mat = [[{}]*len(D)+row for row in x]+[row+[{}]*len(B) for row in y]
    assert all(len(m) == 1 and m[0][0] for row in mat for p in row for m in p)
    eye = [[op.one if i == j else {} for j in range(n)] for i in range(n)]
    f = power = eye
    orders = []
    for k in range(1, 40):
        power = mul(mat, power)
        count = sum(len(p) for row in power for p in row)
        if not count:
            break
        orders.append(count)
        f = add(f, power, (-1)**k)
    assert orders and mul(add(eye, mat), f) == eye == mul(f, add(eye, mat))
    print("types", fst, snd, "off-diagonal powers", orders, "two inverse identities")


if __name__ == "__main__":
    setup(3)
    test([("D", y, 3) for y in range(3)], [("K", x, 3) for x in range(3)],
         (1, 1, 0), (2, 1, 0))
    test([("A", x) for x in range(3)], [("K", 3, y) for y in range(3)],
         (2, 0, 1), (3, 0, 1))
