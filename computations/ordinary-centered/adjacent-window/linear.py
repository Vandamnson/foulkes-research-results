"""Exact moments and the stabilizer on repeated and unequal input masses."""
from fractions import Fraction as Q
from random import Random
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'fixed-window'))
from pivots import rank


def moments(p):
    d = len(p)
    e = [Q(p[0], 2**i) for i in range(d+1)]
    rows = [{(0, 0): p[0]-e[d], (d, d): e[d]}]
    for i in range(2, d+1):
        rows.append({(0, i): p[i-1]-e[i-1], (i-1, i-1): e[i-1]})
    occ = [Q(0)]*(d+1)
    seen = set()
    for j, row in enumerate(rows):
        words = list(row)
        assert set(words[0]).isdisjoint(words[1])
        assert seen.isdisjoint(row)
        seen.update(row)
        assert sum(row.values()) == p[j]
        for w, v in row.items():
            assert v > 0
            for i in w:
                occ[i] += v
    assert occ == [sum(p), *p]


def stabilizer(d):
    # Choose exact rational monomial coefficients, dropping only nonzero
    # normalization factors. Test even the complex block-preserving group.
    # Column 0 is y. The core action fixes y and preserves its complement.
    # The unknowns are a core d-by-d block and a d-by-d row block.
    A = [{(0, 0): 1, (d, d): 1}]
    for i in range(2, d+1):
        A.append({(0, i): 2, (i-1, i-1): 1})
    ops = []
    for i in range(1, d+1):
        for j in range(1, d+1):
            op = {}
            for r, form in enumerate(A):
                for word, c in form.items():
                    if j in word:
                        v = list(word)
                        v[v.index(j)] = i
                        key = (r, *sorted(v))
                        op[key] = op.get(key, 0)+c*word.count(j)
            ops.append(op)
            ops.append({(i-1, *w): c for w, c in A[j-1].items()})
    assert rank(ops) == 2*d*d


if __name__ == "__main__":
    rng = Random(142835)
    n = 0
    for d in range(1, 25):
        stabilizer(d)
        for p in ((1,)*d, tuple(range(1, d+1)), (3,)*(d-1)+(100,)):
            moments(p)
            n += 1
        for _ in range(60):
            p = [rng.randrange(1, 101) for i in range(d)]
            j = p.index(min(p))
            p[0], p[j] = p[j], p[0]
            moments(p)
            n += 1
    print("exact row and core moments", n)
    print("infinitesimal stabilizer after fixing y, ranks 1 to 24, kernel zero")
