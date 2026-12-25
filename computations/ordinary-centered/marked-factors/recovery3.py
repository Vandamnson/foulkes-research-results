"""Signed orbit rank with three old letters and one new letter."""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "two-deficits"))
from recovery import rank, sign

# 0,1,2 old, 3 new, 4 additional. Two remaining polynomial columns,
# G(z) = z0*(z0+z1), and an optional independent cubic.
old = (0, 1, 2)
z, w = 3, 4
all_old = old+(w,)
H = [p+(z, w) for p in permutations(old)]
K = [p+(w,) for p in permutations(old+(z,))]


def rename(x, p):
    return tuple(sorted(p[i] for i in x))


def columns(E, aux, j):
    qlist = list(combinations_with_replacement(all_old, 3)) if j else [()]
    for move, x, q in product(range(2+aux), all_old, qlist):
        auxlist = [(z,)] if move == 2 else ([(i,) for i in old] if aux else [()])
        for a in auxlist:
            rest = tuple((E if i == w else 4+j)-((x,)+a+q).count(i) for i in all_old)
            if min(rest) < 0:
                continue
            for counts in product(*(range(n+1) for n in rest)):
                u = tuple(i for i, c in zip(all_old, counts) for _ in range(c))
                v = tuple(i for i, n, c in zip(all_old, rest, counts) for _ in range(n-c))
                # Choose one representative for each nonzero signed orbit.
                data = (a, q, u, v)
                labels = [(p[x],)+tuple(rename(t, p) for t in data) for p in H]
                if labels[0] != min(labels) or len(set(labels)) < 6:
                    continue
                J, R = Counter(), Counter()
                if move < 2 or x != w:
                    result = [u, v, a]
                    result[move] = (x,) if move == 2 else result[move]+(x,)
                    for p in H:
                        R[(1,)+tuple(rename(y, p) for y in [q]+result)] += sign(p)
                for extra in (0, 1):
                    target = [u+(z,), v]
                    target[extra] += (z,)
                    if move < 2:
                        target[move] += (z,)
                    for p in K:
                        pair = (p[z], p[x])
                        key = (0, tuple(sorted(pair)))+tuple(
                            rename(y, p) for y in [q+(z,)*j, a]+target)
                        J[key] += sign(p)*sign(pair)
                yield J, R


for E, aux, j in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 1, 1), (1, 0, 1)]:
    pairs = list(columns(E, aux, j))
    M = rank(A for A, B in pairs)
    N = rank(B for A, B in pairs)
    joint = rank(dict(A) | dict(B) for A, B in pairs)
    print("E aux cubic", E, aux, j, "columns", len(pairs), "signed", M,
          "recovered", N, "stacked", joint)
    assert joint == M and 0 < N <= M < len(pairs)
