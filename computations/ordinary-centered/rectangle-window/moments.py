"""Solve the simultaneous SU(d) moment equations of Lemma 5 over Q.

In a holomorphic polynomial of degree d*t, averaging and evaluating at the
identity is factorial pairing with det^t divided by its squared norm.
This follows by projecting to the one-dimensional left SU(d)-invariant
space in the matrix algebra. No integration on a numerical grid is used.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import factorial, prod
from restriction import compositions
assert __debug__


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def multiply(left, right):
    out = Counter()
    for a, v in left.items():
        for b, w in right.items():
            out[add(a, b)] += v*w
    return {a: v for a, v in out.items() if v}


@cache
def sym_product(d, n):
    """Columns are products of coefficients in prod_i sum_j g_ij z_j."""
    zero = (0,)*(d*d)
    coord = {}
    for f in product(range(d), repeat=d):
        degree = tuple(f.count(j) for j in range(d))
        mon = tuple(int(j == y) for y in f for j in range(d))
        coord.setdefault(degree, {})[mon] = 1
    keys = sorted(coord)

    def selected(rem, start, poly):
        if sum(rem) == 0:
            yield poly
            return
        for k in range(start, len(keys)):
            r = tuple(a-b for a, b in zip(rem, keys[k]))
            if min(r) >= 0:
                yield from selected(r, k, multiply(poly, coord[keys[k]]))

    return list(selected((n,)*d, 0, {zero: 1}))


def determinant(d):
    for perm in permutations(range(d)):
        mon = tuple(int(j == x) for x in perm for j in range(d))
        sign = (-1)**sum(y > x for i, x in enumerate(perm) for y in perm[:i])
        yield mon, sign


@cache
def weights(d, t):
    det = dict(determinant(d))
    power = {(0,)*(d*d): 1}
    for _ in range(t):
        power = multiply(power, det)
    pair = {k: v*prod(map(factorial, k)) for k, v in power.items()}
    norm = sum(pair[k]*power[k] for k in pair)
    return pair, norm


def solution(rows, width):
    """Gauss-Jordan, setting all free variables to zero."""
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for j, red in pivots.items():
            if row[j]:
                row = [a-row[j]*b for a, b in zip(row, red)]
        j = next((i for i in range(width) if row[i]), width)
        if j == width:
            if row[-1]:
                return None
            continue
        row = [a/row[j] for a in row]
        for k, red in pivots.items():
            if red[j]:
                pivots[k] = [a-red[j]*b for a, b in zip(red, row)]
        pivots[j] = row
    return [pivots[i][-1] if i in pivots else 0 for i in range(width)]


def test(d, m, n, expected=True):
    # Both sides kill rows of unequal degrees by the determinant-one torus.
    # Seek Q of balanced column weights. Then both sides also kill unequal
    # column degrees, so the remaining monomials below test the full identity.
    ground = sym_product(d, n)
    weight, norm = weights(d, m+n)
    rhs = Counter()
    for mono, sign in determinant(d):
        rhs[tuple(m*t for t in mono)] += sign**(m+n)
    rows = []
    for matrix in product(compositions(m, d), repeat=d):
        if any(sum(col) != m for col in zip(*matrix)):
            continue
        f = sum(matrix, ())
        row = [sum(c*weight.get(add(f, g), 0) for g, c in z.items()) for z in ground]
        row.append(Fraction(rhs[f]*norm, factorial(d)))
        rows.append(row)
    coeffs = solution(rows, len(ground))
    assert (coeffs is not None) == expected
    if expected:
        assert all(sum(a*b for a, b in zip(row, coeffs)) == row[-1] for row in rows)
        result = f"solved, {sum(bool(c) for c in coeffs)} terms"
    else:
        result = "inconsistent (outside range)"
    print(f"d={d} m={m} n={n}   equations={len(rows):2d} multipliers={len(ground):2d}   {result}")


if __name__ == "__main__":
    test(2, 3, 1, False)
    for m, n in ((1,2), (2,2), (3,3), (4,5), (5,5), (6,6)):
        test(2, m, n)
    for m in (1,2,3):
        test(3, m, 6)
