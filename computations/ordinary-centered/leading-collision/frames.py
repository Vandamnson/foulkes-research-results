"""Probe the actual map modulo determinant relations on the vectors (13).
Arithmetic in a prime field with a chosen square root of -1 suffices for rank.
"""
from itertools import combinations
from math import isqrt
from random import Random

assert __debug__
p = 10009
assert all(p % j for j in range(2, isqrt(p)+1))
imag = next(i for i in range(p) if i*i % p == p-1)


def determinant(cols):
    mat = [list(row) for row in cols]
    d = 1
    for k in range(len(cols)):
        j = next((t for t in range(k, len(cols)) if mat[t][k] % p), None)
        if j is None:
            return 0
        if j != k:
            d = -d
            mat[j], mat[k] = mat[k], mat[j]
        d = d*mat[k][k] % p
        inv = pow(mat[k][k], -1, p)
        for j in range(k+1, len(cols)):
            f = inv*mat[j][k] % p
            mat[j] = [(b-f*a) % p for a, b in zip(mat[k], mat[j])]
    return d


def multiply(f, g):
    h = {}
    for i, a in f.items():
        for j, b in g.items():
            if i & j:
                continue
            k = i | j
            h[k] = h.get(k, 0)+a*b
    return {k: v % p for k, v in h.items() if v % p}


def jets(w, u):
    # q_i when all old columns v_j become v_j+t_j*u, with t_j^2=0.
    q = []
    for i, v in enumerate(w):
        sign = (-1)**i
        cols = w[:i]+w[i+1:]
        h = {0: sign*determinant(cols)}
        for j in range(len(w)):
            if i != j:
                k = j-(j > i)
                h[1 << j] = sign*determinant(cols[:k]+[u]+cols[k+1:])
        q.append(multiply(h, {0: v[0], 1 << i: u[0]}))
    assert all(sum(v.get(k, 0) for v in q) % p == 0 for k in set().union(*q))
    return q


def vector(q, k):
    # Coefficient of two k-th powers and r singles on different indices.
    a, r = len(q), len(q)-2*k
    if k == 1:
        value = {0: a*(a-1)//2}
        for b in q:
            value = multiply(value, b)
        return value
    state = {(0, 0): {0: 1}}
    for j, b in enumerate(q):
        power = b
        for _ in range(k-1):
            power = multiply(power, b)
        new = {}
        for (h, l), f in state.items():
            for x, y, z in ((0, 0, None), (1, 0, power), (0, 1, b)):
                if h+x > 2 or l+y > r or r+2-h-x-l-y > a-j-1:
                    continue
                acc = new.setdefault((h+x, l+y), {})
                for mask, v in (f if z is None else multiply(f, z)).items():
                    acc[mask] = (acc.get(mask, 0)+v) % p
        state = new
    return state[2, r]


def row(a, rng):
    # A functional on E/jJ, since the a+1 arguments sum to zero.
    w = [[rng.randrange(1, p) for _ in range(a-1)] for _ in range(a)]
    w.append([(-sum(v)) % p for v in zip(*w)])
    assert all(sum(c) % p == 0 for c in zip(*w))
    ks = range(1, (a+1)//2)
    result = [0]*len(ks)
    mask = (1 << a)-1
    for j, u in enumerate(w):
        q = jets(w[:j]+w[j+1:], u)
        for col, k in enumerate(ks):
            f = vector(q, k)
            g = f.get(mask, 0)
            omit = sum(f.get(mask ^ (1 << j), 0) for j in range(a))
            result[col] += (-1)**j*(g+imag*(g-omit))
    return [v % p for v in result]


if __name__ == "__main__":
    print("prime", p, "square root", imag)
    for a in (5, 7, 9):
        rng = Random(1909+a)
        matrix = [row(a, rng) for _ in range((a-1)//2)]
        scalar = determinant(matrix)
        print("a", a, "rows", matrix, "determinant", scalar)
        assert scalar
