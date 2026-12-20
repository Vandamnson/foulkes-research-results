"""Residual incidence on labeled partitions. Include a modified common image."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "square-correction"))
from incidence import attach, count, dot, mates, null, partitions, rank, table


def run(a):
    m = a*a
    p = tuple(range(m, m+a))
    e = tuple(tuple(range(i, i+a)) for i in range(0, m, a))
    z0 = e+(p,)
    square = list(partitions(tuple(range(m)), a))
    inputs = list(partitions(tuple(range(m+a)), a+1))
    key = {z: table(z, e) for z in square}
    reps = {v: z for z, v in key.items()}
    orbits = sorted(reps)
    h = len(orbits)
    mat = [count((key[z] for z in mates(reps[t])), orbits) for t in orbits]
    weights = count(key.values(), orbits)
    val = sum(mat[0])
    eig = {}
    for v in range(-val, val+1):
        ker = null([[x-v*(i == j) for j, x in enumerate(r)]
                    for i, r in enumerate(mat)], h)
        if ker:
            assert len(ker) == 1
            eig[v], = ker
    assert len(eig) == h and 0 not in eig
    assert eig[val] == [1]*h
    # There are h spectral idempotents and dim End(M) = h.
    def pair(u, v):
        return sum(x*y*w for x, y, w in zip(u, v, weights))
    assert all(pair(eig[i], eig[j]) == 0 for i, j in combinations(eig, 2))
    idx = {x: table(x, z0, a) for x in inputs}
    pointed = {v: x for x, v in idx.items()}
    names = sorted(pointed)
    k = len(names)
    w = count(idx.values(), names)
    marked = [count((table(pointed[t], z0, i) for i in range(a+1)), names)
              for t in names]
    targets = list(partitions(tuple(range(m+a)), a))
    transversal = {table(z, z0, a): z for z in targets}
    actual = [count((idx[x] for x in mates(z)), names) for z in transversal.values()]
    assert not null(actual+marked, k)
    print("a", a, "actual square eigenvalues", list(eig), "actual marked kernel zero")

    # New common image at the square = constants. Next = all its products.
    # Each orbit fixes a marked distinguished block and an arbitrary square
    # partition on the remaining labels. Compute pairings with pointed vectors.
    def double_mark(b, z):
        cols = tuple(map(set, z0))
        rows = [tuple(len(c.intersection(r)) for c in cols) for r in (b,)+z]
        return min((tuple(rows[0][i] for i in o),
                    tuple(sorted(tuple(r[i] for i in o) for r in rows[1:])))
                   for q in permutations(range(a)) for o in [(a,)+q])

    double = {}
    for z in targets:
        for b in z:
            other = tuple(r for r in z if r != b)
            double[double_mark(b, other)] = (b, other)
    columns = {v: [] for v in eig}
    only_p = {v: [] for v in eig}
    oi = {t: j for j, t in enumerate(orbits)}
    for code, (b, z) in double.items():
        labels = sum(z, ())
        rows = [Counter() for _ in orbits]
        for x in partitions(tuple(sorted(labels)), a):
            rows[oi[table(x, z)]].update(idx[y] for y in attach(b, x))
        assert sum(sum(c.values()) for c in rows) == len(square)*factorial(a)
        for v, vec in eig.items():
            col = [dot(vec, [r[t] for r in rows]) for t in names]
            columns[v].append(col)
            if code[0][0] == a:
                only_p[v].append(col)
    restriction = [count((idx[x] for x in attach(p, reps[t])), names) for t in orbits]
    def apply(f):
        return [dot(row, f) for row in restriction]

    def error(v):
        # E_P on an invariant square vector. Each image has a unique preimage.
        u = [v[oi[tuple(sorted(r[1:] for r in t))]]
             if all(r[0] == 1 for r in t) else 0 for t in names]
        return [(a+1)*x-dot(r, u) for r, x in zip(marked, u)]

    blocks = sorted(set(eig)-{val})
    hist = Counter()
    partial = 0
    for size in range(1, len(blocks)+1):
        for keep in combinations(blocks, size):
            remove = [v for v in eig if v not in keep]
            constraints = sum((columns[v] for v in remove), [])
            # Quotient dual and its restriction to the square.
            fs = null(constraints+marked, k)
            ts = [apply(f) for f in fs]
            assert all(not pair(t, eig[v]) for v in remove for t in ts)
            small = columns[val]+sum((only_p[v] for v in remove if v != val), [])
            short = null(small+marked, k)
            partial += int(len(short) > len(fs))
            # Primal test by membership modulo the orbit-averaged image.
            image = [[x/n for x, n in zip(c, w)] for c in constraints]
            residual = null(image, k)
            matrix = [[dot(r, error(eig[v])) for v in keep] for r in residual]
            bs = null(matrix, len(keep))
            assert len(bs)+rank(ts) == len(keep)
            assert all(not dot(b, [pair(t, eig[v]) for v in keep])
                       for b in bs for t in ts)
            # Solve for a combination nonzero on every surviving type.
            assert all(any(b[i] for b in bs) for i in range(len(keep)))
            hist[(len(keep), len(fs), rank(ts), len(bs))] += 1
    print(" modified image, marked pair orbits", len(double),
          "quotients", sum(hist.values()), "one-subset overcounts", partial)
    for key in sorted(hist):
        print("  (kept, functions, restrictions, solutions)", key, "count", hist[key])


if __name__ == "__main__":
    for order in (2, 3):
        run(order)
