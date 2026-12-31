"""Exact finite certificates and regression tests for Cubic.md.

Run with Python 3.8 or later. No third-party packages or data files.
The small certificate is checked by both multiset counting and Newton's
recursion. The larger regression uses multiset counting only.
"""
from collections import Counter, defaultdict
from itertools import permutations
from math import comb

# Project (i, j, k) to (i, j), with k recovered from the total degree.
CUBICS = tuple((i, j) for i in range(4) for j in range(4 - i))
DELTA = (2, 1, 0)
PERMS = tuple(permutations(range(3)))


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))


def weights(limit):
    """Coefficients of the product of ten geometric series."""
    layers = [defaultdict(int) for _ in range(limit + 1)]
    layers[0][0, 0] = 1
    for i, j in CUBICS:
        # Ascending n permits repetition of the current monomial.
        for n in range(1, limit + 1):
            for (x, y), mult in layers[n - 1].items():
                layers[n][x + i, y + j] += mult
    for n, layer in enumerate(layers):
        assert sum(layer.values()) == comb(n + 9, 9)
    return layers


def verify_newton(layers, limit):
    """Independently compute n h_n = sum_{i=1}^n p_i h_{n-i}."""
    known = [{(0, 0): 1}]
    for n in range(1, limit + 1):
        layer = Counter()
        for i in range(1, n + 1):
            for x, y in CUBICS:
                for (a, b), mult in known[n - i].items():
                    layer[a + i * x, b + i * y] += mult
        assert all(value % n == 0 for value in layer.values())
        known.append({key: value // n for key, value in layer.items()})
        assert known[n] == layers[n]
    return known


def alternant(layers, n, lam):
    """Weight entries for lam + delta - perm(delta), lexicographic perm."""
    assert sum(lam) == 3 * n and min(lam) >= 0
    return tuple(layers[n].get((lam[0] + 2 - DELTA[p[0]],
                                lam[1] + 1 - DELTA[p[1]]), 0)
                 for p in PERMS)


def multiplicity(layers, r, s, n):
    """Multiplicity of SL3 type (r,s) in Sym^n(Sym^3 E)."""
    assert r >= 0 and s >= 0 and (r + 2 * s) % 3 == 0
    offset = n - (r + 2 * s) // 3
    if offset < 0:
        return 0
    shape = r + s + offset, s + offset, offset
    entries = alternant(layers, n, shape)
    value = sum(sign(p) * x for p, x in zip(PERMS, entries))
    assert value >= 0
    return value


def numerator(layers, r, s, j):
    values = tuple(multiplicity(layers, r, s, j - k) for k in (0, 4, 6, 10))
    a, b, c, d = values
    return values, a - b - c + d


def bound(r, s):
    assert (4 * r + 5 * s) % 3 == 0
    return (4 * r + 5 * s) // 3


def certificate(layers):
    independent = verify_newton(layers, 12)
    print('Newton recursion agrees with all weight tables through degree 12.')
    print('Invariant calculation in lexicographic permutation order')
    print('signs', tuple(sign(p) for p in PERMS))
    for n in (4, 6):
        row = alternant(layers, n, (n,) * 3)
        assert row == alternant(independent, n, (n,) * 3)
        value = multiplicity(layers, 0, 0, n)
        assert value == 1
        print('n =', n, 'weights', row, 'multiplicity', value)
    print(' r  s  L-j   j   M(j)  M(j-4)  M(j-6)  M(j-10)   q(j)')
    cases = [
        (0, ((6, 0), (0, 3), (2, 2), (4, 1), (5, 2),
             (7, 1), (1, 4), (9, 0), (3, 3), (1, 1), (3, 0))),
        (1, ((3, 0), (1, 4), (2, 5))),
        (3, ((0, 9),)),
    ]
    for gap, pairs in cases:
        for r, s in pairs:
            j = bound(r, s) - gap
            values, q = numerator(layers, r, s, j)
            assert (values, q) == numerator(independent, r, s, j)
            exceptional = gap == 0 and (r, s) in ((1, 1), (3, 0))
            assert q == int(not exceptional)
            print('%2d %2d %4d %3d %6d %7d %7d %8d %6d'
                  % ((r, s, gap, j) + values + (q,)))


def character(lam, point):
    """Jacobi-Trudi at (1,1,1), (1,omega,omega^2) or (1,1,-1)."""
    def h(i):
        if i < 0:
            return 0
        if point == 'unit':
            return comb(i + 2, 2)
        if point == 'cycle':
            return int(i % 3 == 0)
        assert point == 'swap'
        return i // 2 + 1
    total = 0
    for p in PERMS:
        term = sign(p)
        for i in range(3):
            term *= h(lam[i] - i + p[i])
        total += term
    return total


def factor(lam, p):
    total = (character(lam, 'unit') + 8 * character(lam, 'cycle')
             + 9 * (-1) ** p * character(lam, 'swap'))
    assert total >= 0 and total % 18 == 0
    return total // 18


def shapes(total):
    for z in range(total // 3 + 1):
        for y in range(z, (total - z) // 2 + 1):
            yield total - y - z, y, z


def regression(layers):
    limit = len(layers) - 1
    counts = Counter()
    for b in range(3, 13):
        for lam in shapes(3 * b):
            counts['initial shapes'] += 1
            r, s = lam[0] - lam[1], lam[1] - lam[2]
            L = bound(r, s)
            K = lam[0] - 2 * lam[2]
            assert L == b + K <= limit
            M = [multiplicity(layers, r, s, j) for j in range(limit + 1)]
            q = [numerator(layers, r, s, j)[1] for j in range(limit + 1)]
            assert min(q) >= 0 and not any(q[L + 1:])
            assert q[L] == int((r, s) not in ((1, 1), (3, 0)))
            for p in (0, 1):
                d = factor(lam, p)
                parity = (b + p) % 2
                assert sum(q[parity::2]) == d
                H = K if K % 2 == p else K - (1 if r else 3)
                assert H % 2 == p
                assert not any(q[j] for j in range(parity, limit + 1, 2)
                               if j > b + H)
                if H >= 10:
                    assert q[b + H] == 1
                    assert b + H + 2 <= limit
                for c in range(p, limit - b - 11, 2):
                    n = b + c
                    step = M[n + 12] - M[n]
                    assert 0 <= step <= d
                    assert d - step == q[n + 10] + sum(q[n + 14::2])
                    counts['steps'] += 1
                    if c > H - 10:
                        assert step == d
                        counts['past parity cutoff'] += 1
                    elif c == H - 10:
                        assert step == d - 1
                        counts['last parity shortfalls'] += 1
                        if c == K - 10:
                            counts['last overall shortfalls'] += 1
    example = tuple(multiplicity(layers, 12, 0, n) for n in (6, 18, 30))
    assert example == (1, 9, 18) and factor((12, 0, 0), 0) == 9
    print('Example b = 4, lambda = (12,0,0), d_0 = 9, T_2, T_14, T_26', example)
    print('Regression for b = 3,...,12 and b+c+12 <=', limit)
    for name, value in sorted(counts.items()):
        print(name, value)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    tables = weights(64)
    certificate(tables)
    regression(tables)
