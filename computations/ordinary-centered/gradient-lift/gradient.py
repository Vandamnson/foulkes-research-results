"""Binary check of the local gradient conditions against actual extraction."""
from collections import Counter
from itertools import product
from math import lcm, gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"square-correction"))
from eliminate import dot, null, rank


def basis(ds, y):
    return [e for e in product(*(range(d+1) for d in ds)) if sum(e) == y]


def change(v, i, r):
    return v[:i]+(v[i]+r,)+v[i+1:]


def lift(c, y):
    k = len(c)
    assert all(d >= i for i, d in enumerate(c, 1))
    g = basis((k,)+tuple(d-1 for d in c), y)
    F = basis(c, y)
    cols = []
    for f in F:
        z = Counter()
        for bits in product((0, 1), repeat=k):
            n = 1
            for i, e in enumerate(bits):
                n *= f[i] if e else c[i]-f[i]
            if n:
                z[(sum(bits),)+tuple(a-b for a, b in zip(f, bits))] += n
        cols.append([z[t] for t in g])
    assert rank(cols) == len(F)
    return g, cols


def local(c, y, display=False):
    g, cols = lift(c, y)
    k = len(c)
    sizes = (k,)+tuple(d-1 for d in c)
    names = [(0, t) for t in g]
    equations = []
    for i in range(1, k+1):
        H = basis(change(change(sizes, 0, -1), i, 1), y)
        names.extend((i, v) for v in H)
        for v in g:
            row = {(0, v): -1}
            if v[0] < k:
                row[i, v] = c[i-1]-v[i]
            if v[0]:
                row[i, change(change(v, 0, -1), i, 1)] = v[i]+1
            equations.append(row)
    for bit in (0, 1):
        for v in basis(change(sizes, 0, -1), y-bit):
            row = {(0, change(v, 0, bit)): -(v[0]+1 if bit else k-v[0])}
            for i in range(1, k+1):
                row[i, change(v, i, bit)] = v[i]+1 if bit else c[i-1]-v[i]
            equations.append(row)
    assert all(key in names for row in equations for key in row)
    mat = [[row.get(key, 0) for key in names] for row in equations]
    sols = null(mat, len(names))
    gs = [v[:len(g)] for v in sols]
    assert rank(gs+cols) == rank(gs)
    print("donors", c, "y", y, "marked", len(g), "local", rank(gs), "lift", len(cols))
    if rank(gs) == len(cols):
        return
    def prim(v):
        m = lcm(*(x.denominator for x in v))
        w = [int(x*m) for x in v]
        d = gcd(*w)
        return [x//d for x in w]
    ann = [prim(t) for t in null(cols, len(g))]
    def score(w):
        return sum(x != 0 for x in w), sum(abs(x) for x in w)
    witness = min((prim(w) for w in sols if any(dot(w[:len(g)], p) for p in ann)), key=score)
    z = min((p for p in ann if dot(witness[:len(g)], p)), key=score)
    assert all(not dot(witness, r) for r in mat)
    assert all(not dot(z, v) for v in cols)
    if display:
        for j in range(k+1):
            print(" ", ["g","f1","f2","f3","f4"][j],
                  [(v, x) for (i, v), x in zip(names, witness) if i == j and x])
        print("  annihilator", [(v, x) for v, x in zip(g, z) if x])
        print("  value", dot(witness[:len(g)], z))
    return witness, z


if __name__ == "__main__":
    for y in range(6):
        local((2, 2, 3, 4), y, y == 3)
