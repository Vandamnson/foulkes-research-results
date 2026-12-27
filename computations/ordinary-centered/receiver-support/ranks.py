"""Calculate the source dimensions and the numerical threshold.

Use the centered symmetric polynomial model at degree a. This check
counts multiplicities. The assertion that the lift attains this
dimension uses the proof.
"""
from itertools import product, permutations
from math import prod

assert __debug__


def character(maxima):
    # Polynomials on centered lists, symmetric in a slots, through degree a.
    # Each non-linear power sum has one generator for each exponent vector.
    stride = [prod(d+1 for d in maxima[:i]) for i in range(len(maxima))]
    table = [0]*prod(d+1 for d in maxima)
    table[0] = 1

    def address(row):
        return sum(v*s for v, s in zip(row, stride))

    for exponent in product(*(range(d+1) for d in maxima)):
        if sum(exponent) < 2:
            continue
        offset = address(exponent)
        for row in product(*(range(e, d+1) for e, d in zip(exponent, maxima))):
            i = address(row)
            table[i] += table[i-offset]

    return lambda row: 0 if min(row) < 0 else table[address(row)]


def schur(shape):
    # Extract the dominant weight after multiplication by the alternant.
    weight = character([n+len(shape)-1-i for i, n in enumerate(shape)])
    return sum((-1)**sum(i > j for t, i in enumerate(perm) for j in perm[t+1:]) *
               weight(tuple(n+perm[i]-i for i, n in enumerate(shape)))
               for perm in permutations(range(len(shape))))


def check(shape):
    a = sum(shape)
    p = a-shape[0]
    q = (p+(shape[1] if p else 0))//2
    assert a % 2 and a >= 7 and all(i >= j for i, j in zip(shape, shape[1:]))
    assert a > p+q*(q+2)
    assert all(a-2*k > p+k*k for k in range(1, q+1))
    dimension = schur(shape)
    assert dimension > 0
    print(a, shape, p, q, p+q*(q+2), dimension)
    return dimension


if __name__ == "__main__":
    print("a sigma p q threshold S")
    assert check((25,)) == 383
    assert check((101,)) == 23911834
    for part in [(16, 3), (25, 4), (65, 5, 5), (121, 10), (181, 12)]:
        check(part)
