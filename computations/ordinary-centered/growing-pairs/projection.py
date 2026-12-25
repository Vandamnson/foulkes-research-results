"""Expand sections 5-6 with two moving columns, and compute exact dual norms.
Polynomial arithmetic and determinant ordering reused from wide-sites/projection.py.
"""
from collections import Counter
from fractions import Fraction
from math import comb
from itertools import permutations

I = {(0, 0): 1}


def add(a, b, s=1):
    for i, v in b.items():
        a[i] = a.get(i, 0)+s*v
        if not a[i]:
            del a[i]
    return a


def mul(a, b):
    out = {}
    for (i, j), c in a.items():
        for (u, v), e in b.items():
            ix = i+u, j+v
            out[ix] = out.get(ix, 0)+c*e
    return {k: c for k, c in out.items() if c}


def determinant(columns):
    # Reorder the columns by support. The final normalization removes the sign.
    states = {0: I}
    # Group intersecting supports, then prune unfillable rows.
    left = columns[:]
    seen = set()
    ordered = []
    while left:
        pos = min(range(len(left)), key=lambda i: (
            len(set(left[i])-seen), len(left[i])))
        col = left.pop(pos)
        seen.update(col)
        ordered.append(col)
    future = [0]
    for col in reversed(ordered):
        future.append(future[-1] | sum(1 << i for i in col))
    full = (1 << len(columns))-1
    assert future.pop() == full
    for col in ordered:
        required = full ^ future.pop()
        nxt = {}
        for mask, p in states.items():
            for i, q in col.items():
                if mask >> i & 1 or required & ~(mask | (1 << i)):
                    continue
                s = (-1)**((mask >> i).bit_count())
                add(nxt.setdefault(mask | (1 << i), {}), mul(p, q), s)
        states = {m: v for m, v in nxt.items() if v}
    return states[(1 << len(columns))-1]


def expansion(col):
    # z0=x0+X*x1, z1=x1+Y*x0, and all remaining columns fixed
    r, s = col.count(0), col.count(1)
    tail = tuple(i for i in col if i >= 2)
    for i in range(r+1):
        for j in range(s+1):
            t = (0,)*(r-i+j)+(1,)*(s-j+i)+tail
            yield t, {(i, j): comb(r, i)*comb(s, j)}


def matrix(cols, pivots):
    mat = []
    keep = {t: i for i, t in enumerate(cols) if i >= pivots}
    for c in cols:
        vec = {}
        for t, f in expansion(c):
            if t in keep:
                add(vec.setdefault(keep[t], {}), f)
            if pivots:
                # Rescale the three derivative rows by d^2,d,1.
                for l in set(t):
                    u = list(t)
                    u.remove(l)
                    if len(set(u)) != 1:
                        continue
                    p = u[0]+1
                    for h, a in enumerate((p*p, -p, 1)):
                        add(vec.setdefault(3*l+h, {}), f, t.count(l)*a)
        mat.append({i: z for i, z in vec.items() if z})
    return determinant(mat)


def det(A):
    x = {}
    for pi in permutations(range(3)):
        sign = (-1)**sum(pi[i] > pi[j] for i in range(3) for j in range(i+1, 3))
        y = I
        for i, j in enumerate(pi):
            y = mul(y, A[i][j])
        add(x, y, sign)
    return x


def test(d, H, E, L, balanced):
    q = [tuple(sorted((h,)*d+(l,))) for h in range(d) for l in range(d)]
    a = [(h,)*(d-1) for h in range(d)]
    b = a+([(0,)*(d-2)+(1,)] if d % 2 else [])
    t = matrix(a, 0)
    B = mul(mul(t, t), mul(matrix(b, 0), matrix(q, 3*d)))
    assert abs(B[0, 0]) == 2**d*(d+1)**3
    degrees = Counter(l for c in q+a+a+b for l in c)
    Q = []
    for h in range(d):
        row = [{}, {}, {}]
        for t, f in expansion((h,)*d):
            if len(set(t)) == 1:
                for j in range(3):
                    add(row[j], f, (1+t[0])**j)
        Q.append(row)
    C = I
    for n in range(H):
        h, j = n%d, (n+1)%d
        x, y, z = Q[h]
        i, k, _ = Q[j]
        D = det([[x, {}, add({}, z, -1)], [{}, x, y], [{}, i, k]])
        C = mul(C, mul(D, mul(x, x)))
        degrees[h] += 4*d
        degrees[j] += d
    for n in range(E):
        hs = [(n+j)%d for j in range(3)]
        C = mul(C, det([Q[h] for h in hs]))
        for h in hs:
            degrees[h] += d
    phi = mul(B, C)
    assert phi[0, 0]
    sq = []
    for length in (0, L):
        a, b = [degrees[h]+length*(d-1) for h in (0, 1)]
        sq.append(sum(Fraction(v*v, comb(a, i)*comb(b, j)*phi[0, 0]**2)
                      for (i, j), v in phi.items() if i+j))
    assert 0 < sq[1] < sq[0] and sq[1] < Fraction(1, 1000)
    if balanced:
        assert a == b
        ratio = sum(Fraction((-1)**i*v, comb(a, i)*phi[0, 0])
                    for (i, j), v in phi.items() if i == j)
        assert abs(1-ratio) < Fraction(1, 10)
        print("balanced d", d, "column degree", a, "determinant ratio %.9f" % ratio)
    else:
        print("d", d, "H", H, "E", E, "L", L, "terms", len(phi),
              "squared errors %.6g -> %.6g" % tuple(sq))


if __name__ == "__main__":
    for d in (6, 7, 8, 9, 10, 12):
        test(d, d+1, 2*d-1, 32*d*d, False)
        if d % 2 == 0:
            test(d, 2*d, d, 32*d*d, True)
