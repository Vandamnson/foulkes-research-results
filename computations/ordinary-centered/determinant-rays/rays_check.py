"""Exact small tests for Proof.md. These are not tests of the asymptotic limit."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"weight-faces"))
from direct import mons, schur
from math import comb


def shifted(shape, c):
    return tuple(k + c for k in shape)


def moment_slice():
    for a in range(3, 10):
        coordinates = set(mons(a, a))
        tangent = {tuple(int(index == i) * (a - 1) + int(index == j) for index in range(a))
                   for i in range(a) for j in range(a)}
        normal = coordinates - tangent
        assert len(tangent) == a * a
        assert len(normal) == comb(2 * a - 1, a) - a * a
        assert all(max(m) <= a - 2 for m in normal)
        assert (1,) * a in normal
        if a >= 4:
            assert all(tuple(1 + (i == k) - (j == k) for k in range(a)) in normal
                       for i in range(a) for j in range(a))
    print("Tangent and stabilizer monomials verified for ranks 3 to 9", flush=True)


def finite():
    ray_shapes = ((4, 4, 4), (8, 2, 2), (7, 4, 1))
    series = {shape: [] for shape in ray_shapes}
    count = 0
    for c in range(0, 19, 2):
        a, b = 3, 4
        S = schur(a, a, b)
        SC = schur(a, a, b + c)
        TC = schur(a, b + c, a)
        for shape, s in S.items():
            assert SC[shifted(shape, c)] == s
            assert TC[shifted(shape, c)] >= s
            count += 1
        for shape in series:
            series[shape].append(TC[shifted(shape, c)])
    print("Exact determinant shifts at a=3, b=4, c=0,2,...,18", count)
    for shape, seq in series.items():
        print("Target at", shape, seq)
    tail = 0
    for a in range(2, 5):
        for b in range(a+1, 7):
            S, T = schur(a, a, b), schur(a, b, a)
            for shape in set(S) | set(T):
                if sum(shape[1:]) <= a:
                    assert S.get(shape, 0) == T.get(shape, 0)
                    tail += 1
    print("Small fixed-tail equality checks", tail)


if __name__ == "__main__":
    moment_slice()
    finite()
