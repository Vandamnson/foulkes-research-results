"""Plane counts and exact rectangular multiplicities by Jacobi-Trudi."""
from math import comb, prod
from itertools import permutations
from fractions import Fraction
from quartics import powers, sign


def plane_test(p):
    mixed = {m for m in powers(p) if max(m) <= p-2 and len(set(m)) > 1}
    assert len(mixed) % 3 == 0 and len(mixed) >= p-1
    special = {(p-2, 2, 0), (2, 0, p-2), (0, p-2, 2)}
    assert special <= mixed
    for a in special:
        for b in special-{a}:
            assert sum(abs(i-j) for i, j in zip(a, b)) >= 4
    for h in range(1, p+1):
        q, s = divmod(h-1, 3)
        assert 3*(q+bool(s)) <= len(mixed)
    if p >= 5:
        assert sum((j+1)//2 for j in range(p+1)) > 6


def dimension(h, w, D):
    dim = prod(Fraction(w+j-i, j-i)
               for i in range(h) for j in range(h, D))
    assert dim.denominator == 1
    return int(dim)


def rectangle(p, h, w):
    # Evaluate s_(w^h) on degree-p monomials at x=(B^M,B,1).
    # B is larger than the full dimension, preventing carries in the result.
    deg = p*h*w
    M = deg+1
    dim = dimension(h, w, comb(p+2, 2))
    bits = dim.bit_length()
    complete = [1]+[0]*(w+h-1)
    for a, b, _ in powers(p):
        shift = bits*(a*M+b)
        for j in range(1, len(complete)):
            complete[j] += complete[j-1] << shift
    def entry(i, j):
        idx = w+j-i
        return complete[idx] if idx >= 0 else 0
    partial = {0: 1}
    for i in range(h):
        next_step = {}
        for mask, old in partial.items():
            for j in range(h):
                if mask & (1 << j):
                    continue
                sg = (-1)**((mask >> (j+1)).bit_count())
                key = mask | (1 << j)
                next_step[key] = next_step.get(key, 0)+sg*old*entry(i, j)
        partial = next_step
    res = partial[(1 << h)-1]
    assert res > 0
    mask = (1 << bits)-1

    def weight(a, b, c):
        if min(a, b, c) < 0 or a+b+c != deg:
            return 0
        return (res >> ((a*M+b)*bits)) & mask

    assert sum(weight(*v) for v in powers(deg)) == dim
    counts = []
    for u, v in [(0, 0), (3, 0), (0, 3), (3, 3)]:
        assert (deg-u-2*v) % 3 == 0
        c = (deg-u-2*v)//3
        lam = (u+v+c, v+c, c)
        count = sum(sign(pi)*weight(*(x+pi[i]-i for i, x in enumerate(lam)))
                    for pi in permutations(range(3)))
        assert count >= 0
        counts.append(count)
    print("p h w", p, h, w, "dimension", dim, "four multiplicities", *counts)
    return min(counts) > 0


if __name__ == "__main__":
    for p in range(4, 65):
        plane_test(p)
    print("plane counts and off-diagonal test through degree 64")
    for h in range(1, 5):
        assert any(rectangle(4, h, w) for w in (3, 6, 9, 12))
