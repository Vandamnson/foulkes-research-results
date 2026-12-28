"""Check the pencil identity by lower bounds on two ranks over the rationals."""
from itertools import combinations, combinations_with_replacement
from math import comb
assert __debug__
P = 1000003


def rank(columns):
    pivots = {}
    for v in columns:
        while v:
            i = max(v)
            if i not in pivots:
                r = pow(v[i], -1, P)
                pivots[i] = {j: r*c % P for j, c in v.items()}
                break
            z = v[i]
            for j, c in pivots[i].items():
                a = (v.get(j, 0)-z*c) % P
                if a:
                    v[j] = a
                else:
                    v.pop(j, None)
    return len(pivots)


def test(n, B, k, p):
    S = n+B-1

    def basis(l):
        for a in combinations(range(n), l):
            for b in combinations_with_replacement(range(S+1), p+k-l):
                yield a, b

    def contraction(pair, t):
        a, b = pair
        for i, u in enumerate(a):
            yield (a[:i]+a[i+1:], tuple(sorted(b+(t+u,)))), (-1)**i

    def stacked():
        for z in basis(k):
            yield {(t, j): c % P for t in (0, B) for j, c in contraction(z, t)}

    def second():
        if p < 2:
            return
        for z in basis(k+2):
            v = {}
            for b, x in contraction(z, B):
                for a, y in contraction(b, 0):
                    v[a] = (v.get(a, 0)+x*y) % P
            yield {a: y for a, y in v.items() if y}

    dim = comb(n, k)*comb(S+p, p)
    a, b = rank(stacked()), rank(second())
    assert a+b == dim
    return dim, b


if __name__ == "__main__":
    count = dimension = joint = nonzero = 0
    for n in range(2, 7):
        for B in (1, 2, 3):
            for k in range(1, n+1):
                for p in range(1, 4):
                    d, b = test(n, B, k, p)
                    count += 1
                    dimension += d
                    joint += b
                    nonzero += int(b > 0)
    print("instances", count, "nonzero joint kernels", nonzero)
    print("total dimension", dimension, "joint kernel dimensions", joint)
