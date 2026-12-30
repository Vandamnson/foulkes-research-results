"""Labelled exterior signs and the primitive insertion, tested over the integers."""
from collections import defaultdict
from functools import cache
from itertools import combinations

assert __debug__


def test(q, s, extra):
    # q even lets a signed partition of the q letters supply the small-site volume.
    assert q % 2 == 0 and q % s == 0 and q-2 > s
    c, r, u = q-2, q-2, q-1
    X, Y = (1 << c)-1, (1 << (c+1))-1
    Z = (1 << q)-1

    def neg(n):
        return (-1)**n

    def sign(x, i):
        return neg((x & ((1 << i)-1)).bit_count())

    @cache
    def normalize(raw):
        odd = [m for m in raw if m.bit_count() % 2]
        if len(set(odd)) != len(odd):
            return None, 0
        inv = sum(v > w for k, v in enumerate(odd) for w in odd[k+1:])
        return tuple(sorted(raw)), neg(inv)

    def apply(f, op, parity=1):
        out = defaultdict(int)
        for sites, a in f.items():
            left = 1
            for j, m in enumerate(sites):
                hit = op(m)
                if hit is not None:
                    new, b = hit
                    row = sites[:j]+((new,) if new else ())+sites[j+1:]
                    row, d = normalize(row)
                    if d:
                        out[row] += left*a*b*d
                left *= neg(parity*m.bit_count())
        return {k: a for k, a in out.items() if a}

    def D(f, i):
        return apply(f, lambda m: (m ^ (1 << i), sign(m, i))
                     if m.bit_count() > s and m >> i & 1 else None)

    def raise_to(f, i, j):
        return apply(f, lambda m: ((m ^ (1 << j)) | 1 << i,
                                    sign(m, j)*sign(m ^ (1 << j), i))
                     if m >> j & 1 and not (m >> i & 1) else None, 0)

    def blocks(nums):
        if not nums:
            yield (), 1
            return
        for tail in combinations(nums[1:], s-1):
            block = (nums[0],)+tail
            rem = tuple(i for i in nums if i not in block)
            sig = neg(sum(i > j for i in block for j in rem))
            for others, d in blocks(rem):
                yield (sum(1 << i for i in block),)+others, sig*d

    G = {}
    for raw, d in blocks(tuple(range(q))):
        key, a = normalize(raw+(X,)*extra)
        assert a and key not in G
        G[key] = a*d
    for j in (r, u):
        assert not D(G, j)
        for i in range(j):
            assert not raise_to(G, i, j)
    p = q//s
    W = apply(G, lambda m: (m | 1 << r, sign(m, r))
              if m.bit_count() == s and not (m >> r & 1) else None)
    assert D(W, r) == {k: (p-1)*v for k, v in G.items()}
    assert not D(W, u)

    P = G
    for i in range(c):
        P = D(P, i)
    assert P
    assert all(not D(P, i) for i in range(q))
    A = {}
    for sites, v in W.items():
        key, a = normalize((Y,)+sites)
        assert a and key not in A
        A[key] = a*v
    for i in (r,)+tuple(range(c)):
        A = D(A, i)
    coeff = apply(A, lambda m: (0, 1) if m == Y else None)
    assert coeff == {k: neg(c+1)*(p-1)*v for k, v in P.items()}
    assert all(not D(A, i) for i in range(q))
    assert all(not raise_to(A, i, u) for i in range(u))
    assert all(Z not in k and all(m.bit_count() <= s+1 for m in k if m >> u & 1)
               for k in A)
    print(q, s, extra, len(G), len(P), len(A), len(coeff))


print("q s extra terms-G terms-P terms-A terms-after-dY")
for args in [(6, 2, 3), (6, 3, 6), (8, 2, 2), (8, 4, 4)]:
    test(*args)
