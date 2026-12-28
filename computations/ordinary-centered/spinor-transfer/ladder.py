"""Modular tests of the spinor operators and their polynomial pullback."""
import sys
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb
from collections import Counter

sys.path.insert(0, "../even-gap-transfer")
from transfer import insert, PRIME


@cache
def pairing(h, j):
    # On the basis dual to plain monomials. Normalize the middle pairing to one.
    return (-1)**(h+j)*comb(2*h, j)*pow(comb(2*h, h), -1, PRIME) % PRIME


@cache
def gamma(h, j, mask):
    if h == j:
        return mask, (-1)**mask.bit_count()
    bit = 1 << (abs(j-h)-1)
    val = (-1)**(mask & (bit-1)).bit_count()
    if j < h:
        val *= 2*pairing(h, j) if mask & bit else 0
    elif mask & bit:
        val = 0
    return mask ^ bit, val % PRIME


def down(h, s, v):
    # One application of the linear matrix. None means pi is the identity.
    w = Counter()
    for (I, mask, alpha), val in v.items():
        for i, a in enumerate(I):
            J = I[:i]+I[i+1:]
            for r in range(max(0, a-2*h), min(a, s or 0)+1):
                b, t = gamma(h, a-r, mask)
                beta = alpha if s is None else tuple(sorted(alpha+(r,)))
                if t:
                    w[J, b, beta] += val*(-1)**i*t
    return {i: t % PRIME for i, t in w.items() if t % PRIME}


def up(h, v):
    w = Counter()
    for (I, mask, alpha), val in v.items():
        for j in range(2*h+1):
            if j in I:
                continue
            b, t = gamma(h, 2*h-j, mask)
            u = pow(pairing(h, j), -1, PRIME)
            sign = (-1)**sum(i < j for i in I)
            w[tuple(sorted(I+(j,))), b, alpha] += val*sign*t*u
    return {i: t % PRIME for i, t in w.items() if t % PRIME}


def commutator(h):
    n = 2*h+1
    count = 0
    for k in range(n+1):
        for I in combinations(range(n), k):
            for mask in range(1 << h):
                a = I, mask, ()
                v = {a: 1}
                f = Counter(down(h, None, up(h, v)))
                f.subtract(up(h, down(h, None, v)))
                f[a] -= n-2*k
                assert all(t % PRIME == 0 for t in f.values())
                count += 1
    return count


def matrices(s, x, d):
    y = x+d
    h = (x+y-1)//2
    assert x+y == 2*h+1
    n = x+y+s
    for e in range(max(0, x-1), x+2):
        cols = comb(n, y)*comb(e+s, s)*(1 << h)
        rows = comb(n, x)*comb(e+d+s, s)*(1 << h)
        if min(cols, rows) > 3600:
            continue
        basis = {}
        for I in combinations(range(n), y):
            for mask in range(1 << h):
                v = {(I, mask, ()): 1}
                for _ in range(d):
                    v = down(h, s, v)
                for alpha in combinations_with_replacement(range(s+1), e):
                    col = {(J, b, tuple(sorted(alpha+beta))): u
                           for (J, b, beta), u in v.items()}
                    insert(basis, col)
        assert len(basis) == min(cols, rows)
        assert e != x or cols == rows
        yield e, cols, rows, len(basis)


def main():
    print("prime", PRIME)
    for h in range(5):
        print("h", h, "commutator vectors", commutator(h))
    total = 0
    print("s x d | degree, columns, rows, rank")
    for s, x, d in [(2, 0, 1), (1, 0, 5), (3, 0, 3), (1, 1, 1), (4, 1, 1),
                    (2, 1, 3), (1, 1, 5), (2, 2, 1), (1, 2, 3), (1, 3, 1)]:
        z = list(matrices(s, x, d))
        assert any(e == x for e, *_ in z)
        print(s, x, d, z)
        total += len(z)
    print("full rank matrices", total)


if __name__ == "__main__":
    main()
