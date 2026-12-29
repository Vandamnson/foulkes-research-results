"""Finite monomial tests for the enlarged spaces and their contractions."""
from itertools import combinations_with_replacement as multisets, permutations, product


def admissible(indices, q, block):
    # First q variables are dual numbers, then one square-zero ideal
    # on the entire block of variables, then polynomial variables.
    return (all(indices.count(i) <= 1 for i in range(q))
            and sum(q <= i < q+block for i in indices) <= 1)


def rank(a, p):
    pivots = {}
    for v in a:
        for i in range(len(v)):
            if v[i] % p == 0:
                continue
            if i in pivots:
                v = [(x-v[i]*y) % p for x, y in zip(v, pivots[i])]
            else:
                inv = pow(v[i], -1, p)
                pivots[i] = [inv*x % p for x in v]
                break
    return len(pivots)


def check(g, extra, block, free):
    n = g+extra+block+free
    q = g+extra
    bases = [[m for m in multisets(range(n), e) if admissible(m, q, block)]
             for e in range(5+g)]
    counts = [0, 0, 0]
    p = 3
    for i in range(n):
        for tail in product(range(p), repeat=n-1-i):
            x = (0,)*i + (1,) + tail
            counts[0] += 1
            if any(x[j]*x[k] % p for j, k in bases[2]):
                continue
            jac = [[(x[j]*(k == u)+x[k]*(j == u)) % p for u in range(n)]
                   for j, k in bases[2]]
            if rank(jac, p) == n-1:
                counts[1] += 1
                assert i < q and not any(tail)
            else:
                counts[2] += 1
                assert q <= i < q+block
    assert counts[1:] == [q, (p**block-1)//(p-1)]

    ordered = 0
    for labels in permutations(range(q), g):
        ordered += 1
        keep = [i for i in range(n) if i not in labels]
        relabel = dict(zip(keep, range(g, n)))
        for e in range(5):
            contracted = {
                tuple(relabel[i] for i in m if i in relabel)
                for m in bases[e+g] if all(i in m for i in labels)
            }
            residual = {m for m in bases[e] if all(i >= g for i in m)}
            assert contracted == residual
    print(g, extra, block, free, *counts, ordered)


if __name__ == "__main__":
    print("added old_dual block free projective reduced other_zeros ordered_lists")
    for g, extra, block, free in product((1, 2, 3), (0, 1, 2), (0, 2), (0, 1)):
        if 1 <= extra+block+free <= 4:
            check(g, extra, block, free)
