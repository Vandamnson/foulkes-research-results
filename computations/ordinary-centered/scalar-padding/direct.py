"""Test the actual frame equation beyond the half-width bound.

Use two letters (coordinates), one occurring once. A product of powers
of sums is expanded using an interpolated shift and squarefree q factors.
This calculation does not impose vanishing scalar sums.
"""
from functools import cache
from math import comb, factorial, isqrt
from random import Random

import numpy as np

assert __debug__
P = 10009
assert all(P % j for j in range(2, isqrt(P)+1))


def partitions(n, limit):
    if n == 0:
        yield ()
    for i in range(min(n, limit), 0, -1):
        for more in partitions(n-i, i):
            yield (i,)+more


def inverse_vandermonde(r):
    # M[l,t] is the coefficient at degree l of the t-th cardinal polynomial.
    M = np.zeros((r+1, r+1), dtype=np.int64)
    for t in range(r+1):
        p = [1]
        for x in range(r+1):
            if x != t:
                inv = pow(t-x, -1, P)
                p = [(v-x*w)*inv % P for v, w in zip([0]+p, p+[0])]
        M[:, t] = p
    return M


def falling(n, k):
    return factorial(n)//factorial(n-k) if 0 <= k <= n else 0


def kernel(a, r, w, i, active, inverse):
    # A is the set of q factors already used to move vector letters.
    # Extract the rest in T^(a-l) (w_i - sum q_j w_j)^l.
    m = a-2
    D = np.zeros((3, 1 << len(active), r+1), dtype=np.int64)
    for A in range(len(D[0])):
        used = {j for k, j in enumerate(active) if (A >> k) & 1}
        free = [x for j, x in enumerate(w) if x and j != i and j not in used]
        e = [1]
        for x in free:
            e = [(v+x*u) % P for v, u in zip(e+[0], [0]+e)]
        n = m-A.bit_count()
        for l in range(r+1):
            for h in range(3):
                D[h, A, l] = sum((-1)**n * comb(l, b)*factorial(b)*v *
                    falling(a-l, n-b)*falling(l-b, h)*pow(w[i], l-b-h, P)
                    for b, v in enumerate(e) if b+h <= l) % P
    return D @ inverse % P


def site(a, r, X, w, i, entries, inverse):
    # The nonzero vectors come first. A zero receiver makes no moves.
    active = [j for j, u in enumerate(X) if j != i and any(u)] if any(X[i]) else []
    K = kernel(a, r, w, i, active, inverse)
    n = 1 << len(active)
    shifts = np.arange(r+1, dtype=np.int64)
    first = [sum(row[t]*z for row, z in zip(X, w)) % P for t in range(2)]
    move = []
    for k in range(len(active)):
        src = np.arange(n)
        src = src[(src & (1 << k)) == 0]
        move.append((src, src+(1 << k)))

    @cache
    def moment(u, v):
        # u ordinary letters and v distinguished letters in this sum.
        assert u+v >= 2 and v in (0, 1)
        vals = np.zeros((1+len(active), r+1), dtype=np.int64)
        for j, (x, y) in enumerate(X):
            if i == j or not (x or y):
                continue
            scalar = np.array([pow(w[j]-int(s), u+v, P) for s in shifts], dtype=np.int64)
            vals[0] += (x**u*y**v % P)*scalar
            if j in active:
                deriv = u*x**(u-1)*y**v*X[i][0] + v*x**u*X[i][1]
                vals[1+active.index(j)] = (deriv % P)*scalar
        return vals % P

    @cache
    def make(word):
        if not word:
            a0 = np.zeros((n, r+1), dtype=np.int64)
            a0[0] = 1
            return a0
        m0 = moment(*word[-1])
        smaller = make(word[:-1])
        result = smaller*m0[0]
        for b, (src, dst) in enumerate(move):
            result[dst] += smaller[src]*m0[1+b]
        return result % P

    @cache
    def jet(word):
        return (K * make(word)[None, :, :]).sum(axis=(1, 2)) % P

    def linear_jet(j, u, h):
        return (falling(u, h)*pow(first[j], u-h, P)*X[i][j]**h % P
                if h <= u else 0)

    out = np.empty((2, len(entries)), dtype=np.int64)
    for col, (u, v, word) in enumerate(entries):
        f = jet(word)
        z = [sum(comb(h, k)*linear_jet(0, u, k)*linear_jet(1, v, h-k)
                 for k in range(h+1)) % P for h in range(3)]
        d1 = (z[0]*int(f[1])+z[1]*int(f[0])) % P
        d2 = (z[0]*int(f[2])+2*z[1]*int(f[1])+z[2]*int(f[0])) % P
        out[:, col] = ((2*(a-r+1)*d1-(a-r+2)*w[i]*d2) % P, -(a-r+2)*d2 % P)
    for fn in (moment, make, jet):
        fn.cache_clear()
    return out


def basis(r):
    return [(part.count(1), int(b == 0),
             tuple((v, 0) for v in part if v >= 2)+(((b, 1),) if b else ()))
            for b in range(r) for part in partitions(r-1-b, r)]


def matrix(a, r, X, w, entries, inverse):
    d = a-1
    n = sum(int(any(u)) for u in X)
    assert len(X) == len(w) == d
    assert all(any(v) for v in X[:n]) and all(not any(x) for x in X[n:])
    assert all(x == 0 for x in w[n:])
    assert all(sum(x[j] for x in X) % P == 0 for j in range(2))
    result = np.zeros((2, len(entries)), dtype=np.int64)
    for i in range(n):
        result += site(a, r, X, w, i, entries, inverse)
    if n < d:
        result += (d-n)*site(a, r, X, w, n, entries, inverse)
    return result % P


def frame(a, n, rng):
    X = [tuple(rng.randrange(1, P) for _ in range(2)) for _ in range(n-1)]
    X.append(tuple(-sum(u[i] for u in X) % P for i in range(2)))
    X += [(0, 0)]*(a-1-n)
    w = [rng.randrange(1, P) for _ in range(n)]+[0]*(a-1-n)
    return X, w


def check(a, r, n):
    print("a r active =", a, r, n)
    inverse = inverse_vandermonde(r)
    entries = basis(r)
    rng = Random(9015+r)
    pivots = {}
    for i in range(1, 2*len(entries)+1):
        X, w = frame(a, n, rng)
        for v in matrix(a, r, X, w, entries, inverse):
            for j in range(len(entries)):
                if not v[j]:
                    continue
                if j in pivots:
                    v = (v-v[j]*pivots[j]) % P
                else:
                    pivots[j] = v*pow(int(v[j]), -1, P) % P
                    break
        if i % 25 == 0 or len(pivots) == len(entries):
            print(i, "frames, rank", len(pivots), "of", len(entries), "mod", P)
        if len(pivots) == len(entries):
            break
    assert len(pivots) == len(entries)


if __name__ == "__main__":
    check(11, 5, 5)
    check(21, 11, 7)
