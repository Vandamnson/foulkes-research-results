"""Exact rational-function certificate for (4) in Z.md. Run with Python 3 and SymPy."""
from functools import lru_cache
from math import prod

from sympy.polys.domains import QQ
from sympy.polys.fields import field


K, t = field("t", QQ)


@lru_cache(None)
def nonnegative(x):
    """Decide uniformly on t >= 0, refusing any ambiguous comparison."""
    x = K(x)
    assert x.denom == 1
    if not x:
        return True
    coefficients = x.numer.coeffs()
    if min(coefficients) >= 0:
        return True
    assert max(coefficients) <= 0 and x.numer.get((0,), 0) < 0
    return False


def combination(*terms):
    out = {}
    for coefficient, vector in terms:
        for pattern, value in vector.items():
            out[pattern] = out.get(pattern, K.zero) + coefficient * value
    return {pattern: value for pattern, value in out.items() if value}


@lru_cache(None)
def step(k, direction, pattern):
    """Molev (2.6)-(2.7). The changed row has length k."""
    lower, row, upper = pattern[k-2:k+1]
    other = upper if direction == 1 else lower
    out = {}
    for i, x in enumerate(row):
        y = x + K(direction)
        if not (nonnegative(upper[i]-y) and nonnegative(y-upper[i+1])):
            continue
        if i and not nonnegative(lower[i-1]-y):
            continue
        if i < k-1 and not nonnegative(y-lower[i]):
            continue
        numerator = prod(x-i-a+j for j,a in enumerate(other))
        denominator = prod(x-i-a+j for j,a in enumerate(row) if j != i)
        new = row[:i] + (y,) + row[i+1:]
        out[pattern[:k-1]+(new,)+pattern[k:]] = K(-direction)*numerator/denominator
    return out


def root(i, j, vector):
    # Local indices 1,2,3 are global positions 3,4,5, respectively.
    if abs(i-j) == 1:
        return combination(*((value, step(2+min(i,j), j-i, pattern))
                             for pattern, value in vector.items()))
    assert {i,j} == {1,3}
    return combination((1, root(i,2,root(2,j,vector))),
                       (-1, root(2,j,root(i,2,vector))))


def apply(vector, *word):
    for pair in reversed(word):
        i, j = divmod(pair, 10)
        vector = root(i,j,vector)
    return vector


def S(vector):
    return combination((-2, vector), (-1, apply(vector,21,12)),
                       (-1, apply(vector,31,13)), (-1, apply(vector,32,23)))


def D(vector):
    return combination((1, apply(vector,21,12)), (-2, apply(vector,32,23)),
                       (1, apply(vector,21,32,13)), (1, apply(vector,31,12,23)))


def check(q):
    p = q*(q+3)-1
    z = K.zero
    pattern = ((-p,), (z,-p-1), (z,z,-p-2),
               (q,z,-q-1,-p-3), (q,q,-q-1,-q-1,-p-4))
    vector = {pattern: K.one}
    assert apply(vector,32,23) == {pattern: K(2)}
    vector = combination((1,D(vector)), (-1,S(vector)))
    vector = combination((1,D(vector)), (1,S(vector)), (2,vector))
    vector = combination((1,S(vector)), (q*(q+1),vector))
    vector = combination((1,S(vector)), ((q+2)*(q+3),vector))
    coefficient = vector[pattern]
    expected = (12*q*(q+1)**4*(q+2)**4*(q+3)
                / ((p+2)*(p+5)*(p+6)))
    assert coefficient == expected
    assert not D(vector)
    assert not combination((1,S(vector)), ((q+1)*(q+2),vector))
    print("q =", q, "terms =", len(vector), "coefficient =", coefficient)


if __name__ == "__main__":
    check(K(1))
    check(K(3))
    check(t+5)
