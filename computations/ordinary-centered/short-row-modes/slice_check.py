"""Exact checks of the ordered transformations and the one-column cost.

Use a small degree to enumerate every coordinate. The substitution
identities are polynomial identities independent of the degree threshold
in the later evaluation step.
"""
from fractions import Fraction as Q
from itertools import combinations
from random import Random

from tail_check import compositions, det, inverse, mm

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

rng = Random(301041)
d = 4
I = (0, 1)
J = (2,)
K = I + J
Z = (3, 4)
Y = 5
indices = K + Z + (Y,)
pivots = (0,)*(d-1), (1,)*(d-1), (0,)*(d-2)+(1,)
pure = (0,)*d


def word(letters):
    return tuple(letters.count(i) for i in indices)


def pivot(point):
    return [[point[word(p+(m,))] for m in K] for p in pivots]


def effects(kind):
    if kind == "U":
        return [(j, i, 1) for j in J for i in I]
    if kind == "A":
        return [(j, i, 1) for j in Z for i in K]
    return [(Y, i, -1) for i in (K if kind == "B" else Z)]


def apply(point, kind, parameters):
    moves = effects(kind)
    assert len(parameters) == len(moves)
    state = point.copy()
    result = point.copy()
    # Compute successive terms of exp(T) on each coordinate.
    for n in range(1, 2*d+9):
        new = {}
        for w in point:
            total = Q(0)
            for par, (j, i, shift) in zip(parameters, moves):
                c = w[j]*(w[i] if shift < 0 else 1)
                if not c:
                    continue
                v = list(w)
                v[j] -= 1
                v[i] += shift
                total += par*c*state[tuple(v)]
            new[w] = total / n
            result[w] += new[w]
        if not any(new.values()):
            return result
        state = new
    raise AssertionError("non-nilpotent substitution")


def solve(a, b):
    return [v for (v,) in mm(inverse(a), [[-x] for x in b])]


def normalize(point):
    P = pivot(point)
    D = det(P)
    L = point[word(pure)]
    t = len(I)
    params = solve([row[:t] for row in P[:t]], [row[t] for row in P[:t]])
    q = apply(point, "U", params)
    assert det(pivot(q)) == D and q[word(pure)] == L
    matrix = [[L*(m == i) + d*(i == 0)*q[word(pivots[0]+(m,))]
               for i in K] for m in K]
    assert det(matrix) == (d+1)*L**len(K)
    q = apply(q, "B", solve(matrix, [q[word(pure+(m, Y))] for m in K]))
    q = apply(q, "C", [-q[word(pure+(z, Y))]/L for z in Z])
    parameters = []
    for z in Z:
        parameters.extend(solve(pivot(q), [q[word(p+(z,))] for p in pivots]))
    return apply(q, "A", parameters)


def checks():
    count = 0
    for _ in range(3):
        while True:
            norm = {w+(v,): Q(rng.randint(-5, 5))
                    for v in range(4)
                    for w in compositions(d+v, len(K+Z))
                    if sum(w[z] for z in Z)+v <= 3}
            for p in pivots[:2]:
                norm[word(p+(J[0],))] = Q(0)
            if det(pivot(norm)) and norm[word(pure)]:
                break
        for i in K+Z:
            norm[word(pure+(i, Y))] = Q(0)
        for z in Z:
            for p in pivots:
                norm[word(p+(z,))] = Q(0)
        for order in ("UBCA", "ACBU", "CUABABU", "BAUCBCAA"):
            point = norm.copy()
            for kind in order:
                params = [Q(rng.randint(-3, 3), 5) for _ in effects(kind)]
                point = apply(point, kind, params)
            assert normalize(point) == norm
            # J-scaling commutes with normalization. D has J-weight one.
            scaled = {w: v*2**w[2] for w, v in point.items()}
            assert det(pivot(scaled)) == 2*det(pivot(point))
            assert normalize(scaled) == {w: v*2**w[2] for w, v in norm.items()}
            count += len(norm)
    print("Coordinates recovered, including a second test after J-scaling", count)


def minors():
    # Check det(P) times every minor of P^{-1} V by a block determinant.
    count = 0
    for n in range(2, 6):
        def matrix():
            return [[rng.randint(-4, 4) for _ in range(n)] for _ in range(n)]
        for _ in range(3):
            P = matrix()
            while not det(P):
                P = matrix()
            V = matrix()
            C = mm(inverse(P), V)
            for k in range(1, n+1):
                for rows in combinations(range(n), k):
                    for cols in combinations(range(n), k):
                        left = det(P)*det([[C[i][j] for j in cols] for i in rows])
                        mat = [P[i]+[V[i][j] for j in cols] for i in range(n)]
                        mat += [[-int(i==j) for j in range(n)]+[0]*k for i in rows]
                        assert left.denominator == 1 and left == det(mat)
                        count += 1
    print("Denominator comparisons for alternating columns", count)


if __name__ == "__main__":
    checks()
    minors()
