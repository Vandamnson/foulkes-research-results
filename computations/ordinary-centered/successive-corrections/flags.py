"""Exact tests of the rank drop, common flags, and opposite filtrations."""
from itertools import permutations, product
from pathlib import Path
from random import Random
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "square-correction"))
from eliminate import dot, lin, null, rank


def sharp(m, delta):
    # One multiplicity. F uses rows j<=i and the product sees rows j<i
    # in square column i, each row repeated delta times.
    rows = list(product(range(1, m+1), range(delta)))
    F = [(t, i) for t in rows for i in range(m) if t[0] <= i+1]
    P = [(t, i) for t in rows for i in range(m) if t[0] < i+1]
    Z = [p for p in product(rows, range(m)) if p not in P]
    extra = (m-1)*delta
    assert len(F)-len(P)-extra == delta
    eqs = []
    for t, i in F:
        for v, j in Z:
            if t == v:
                e = [0]*(m*m)
                e[m*i+j] = 1
                eqs.append(e)
    allowed = null(eqs, m*m)
    assert {k for b in allowed for k, x in enumerate(b) if x} == {
        i*m+j for i in range(m) for j in range(i+1, m)}
    # Coordinate changes in the common subspace removed on both sides.
    rng = Random(93+m)
    cases = 0
    for dim in range(1, m+1):
        for rep in range(8):
            while True:
                H = [[rng.randint(-2, 2) for _ in range(m)] for j in range(dim)]
                if rank(H) == dim:
                    break
            def loss(support):
                return sum(rank([[v[i] if (t, i) in support else 0
                                  for i in range(m)] for v in H]) for t in rows)
            assert loss(F)-loss(P) == dim*delta
            cases += 1
    # Linear span of images under all words of a fixed length.
    reached = set(range(m))
    chain = [len(reached)]
    while reached:
        reached = {i for j in reached for i in range(m)
                   if any(b[i*m+j] for b in allowed)}
        chain.append(len(reached))
    assert chain == list(range(m, -1, -1))
    assert len(chain)-1 == len(rows)//delta
    print("flag m", m, "excess", delta, "tested subspaces", cases,
          "solutions", len(allowed), "successive images", chain)


def rows_independent(rand, n, k):
    out = []
    while len(out) < k:
        v = [rand.randrange(-1, 2) for _ in range(n)]
        if rank(out+[v]) > len(out):
            out.append(v)
    return out


def pieces(rows, coordinate, forbidden):
    n = len(rows[0])
    coeffs = null(([v[k] for v in rows] for k in forbidden), len(rows))
    small, full = [], []
    for c in coeffs:
        v = lin(c, rows, n)
        part = [v[k] for k in coordinate]
        if rank(small+[part]) > len(small):
            small.append(part)
            full.append(v)
    return small, full


def opposite():
    rng = Random(7027)
    # Coordinates 0 and 2 carry the same multiplicity matrix.
    types = (0, 1, 0, 2)
    sizes = (2, 1, 2)
    slots, n = [], 0
    for t in types:
        slots.append(list(range(n, n+sizes[t])))
        n += sizes[t]
    def op(x, z, t, i, j):
        return sum(x[col[i]]*z[col[j]] for col, kind in zip(slots, types) if kind == t)
    total = bases = strict = 0
    for f, k in ((2, 6), (3, 6), (4, 4), (5, 5), (6, 2), (6, 6)):
        F = rows_independent(rng, n, f)
        Z = rows_independent(rng, n, k)
        for order in permutations(range(len(slots))):
            overlap = 0
            for b, c in enumerate(order):
                front = sum((slots[i] for i in order[:b]), [])
                back = sum((slots[i] for i in order[b+1:]), [])
                A, X = pieces(F, slots[c], back)
                B, Y = pieces(Z, slots[c], front)
                # Verify every lifted pair gives the asserted matrix,
                # including all zero blocks and the repeated type.
                for x, z in product(X, Y):
                    for t, size in enumerate(sizes):
                        for i, j in product(range(size), repeat=2):
                            expected = x[slots[c][i]]*z[slots[c][j]] if t == types[c] else 0
                            assert op(x, z, t, i, j) == expected
                relations = null(zip(*(A+B)), len(A)+len(B))
                assert len(relations) == len(A)+len(B)-rank(A+B)
                for rel in relations:
                    x = lin(rel[:len(A)], X, n)
                    z = lin([-b for b in rel[len(A):]], Y, n)
                    v = [x[i] for i in slots[c]]
                    assert v == [z[i] for i in slots[c]] and dot(v, v)
                    assert all(not x[i] for i in back) and all(not z[i] for i in front)
                    bases += 1
                overlap += len(relations)
            assert overlap >= f+k-n > 0
            strict += int(overlap > f+k-n)
            total += 1
    print("opposite orders", total, "lifted projectors", bases, "strict bounds", strict)


def cycle():
    a = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
    b = [[0, 0, 0], [1, 0, 0], [0, -1, 0]]
    def mul(x, y):
        return [[dot(v, w) for w in zip(*y)] for v in x]
    # Compare all coefficients of (x A + y B)^3, including mixed words.
    for k in range(4):
        mats = [mul(mul(*z[:2]), z[2]) for z in product((a, b), repeat=3)
                if z.count(a) == k]
        assert all(not sum(x[i][j] for x in mats) for i, j in product(range(3), repeat=2))
    assert mul(a, b) == [[1, 0, 0], [0, -1, 0], [0, 0, 0]]
    print("cubic pencil zero, product diagonal 1 -1 0")


if __name__ == "__main__":
    for m, d in ((1, 1), (2, 1), (4, 1), (5, 2)):
        sharp(m, d)
    opposite()
    cycle()
