"""Check the interpolation calculation by direct squarefree Taylor products."""
from random import Random

from direct import P, basis, frame, inverse_vandermonde, matrix

assert __debug__


def multiply(f, g, limit):
    out = {}
    for i, x in f.items():
        for j, y in g.items():
            if i+j < 3*limit and not (i & j & (limit-1)):
                out[i+j] = (out.get(i+j, 0)+x*y) % P
    return out


def squarefree(a, r, X, w, i, basis_list):
    bit = 1 << (a-2)
    M = lambda f, g: multiply(f, g, bit)
    one = {0: 1}
    donors = [k for k in range(a-1) if k != i]
    T = {0: 1, **{1 << k: -1 for k in range(len(donors))}}
    pre = one
    for _ in range(a-r):
        pre = M(pre, T)
    letters = []
    for j, u in enumerate(donors):
        # The derivative in w_i is -1 in this scalar factor.
        A = {0: w[u]-w[i], bit: -1,
             **{1 << k: w[v]-w[u] for k, v in enumerate(donors)}}
        letters.append([M(A, {0: X[u][t], 1 << j: X[i][t]}) for t in range(2)])
    cache = {}

    def moment(c, d):
        if (c, d) not in cache:
            out = {}
            for row in letters:
                f = one
                for t in [0]*c+[1]*d:
                    f = M(f, row[t])
                for k, v in f.items():
                    out[k] = (out.get(k, 0)+v) % P
            cache[c, d] = out
        return cache[c, d]

    for u, v, parts in basis_list:
        h = pre
        for c, d in [(1, 0)]*u+[(0, 1)]*v+list(parts):
            h = M(h, moment(c, d))
        x = 2*(a-r+1)*h.get(2*bit-1, 0)
        y = -2*(a-r+2)*h.get(3*bit-1, 0)
        yield x+w[i]*y, y


def check(a, r, active):
    rng = Random(65+a)
    labels = basis(r)
    X, w = frame(a, active, rng)
    slow = [[0, 0] for _ in labels]
    for i in range(a-1):
        for t, (u, v) in enumerate(squarefree(a, r, X, w, i, labels)):
            slow[t][0] += u
            slow[t][1] += v
    fast = matrix(a, r, X, w, labels, inverse_vandermonde(r))
    assert (fast.T == [[x % P, y % P] for x, y in slow]).all()
    print("a r active =", a, r, active, "entries matched =", fast.size)


if __name__ == "__main__":
    check(7, 5, 6)
    check(9, 5, 4)
    check(9, 7, 6)
