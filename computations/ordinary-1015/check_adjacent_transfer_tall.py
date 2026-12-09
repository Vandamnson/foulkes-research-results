"""Check transfer at tall tails with a three-even, one-odd character."""

from functools import cache
from itertools import permutations

import numpy as np


def super_weights(n, g, k, y_max, z_max):
    # Object arrays keep every coefficient as an arbitrary-precision integer.
    weights = np.zeros((n + 1, k + 1, y_max + 1, z_max + 1), dtype=object)
    weights[0, 0, 0, 0] = 1
    for odd in (0, 1):
        degree = g-odd
        for y in range(min(y_max, degree)+1):
            for z in range(min(z_max, degree-y)+1):
                counts = range(n, 0, -1) if odd else range(1, n+1)
                for count in counts:
                    dst = weights[count, odd:, y:, z:]
                    src = weights[count-1, :k+1-odd, :y_max+1-y, :z_max+1-z]
                    dst += src
    return weights[n]


@cache
def gap(a, b, w, s, k):
    y_max, z_max = w+k+2, s+k+2
    coeff = (super_weights(b, a, k, y_max, z_max)
             - super_weights(a, b, k, y_max, z_max))
    value = 0
    for p in permutations(range(3)):
        sign = (-1)**sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
        # Divide t-adically by (1+t)(1+t/y)(1+t/z). The two-row
        # terms cancel by Hermite reciprocity, so the Schur hook
        # factorization applies to every surviving summand.
        for degree in range(k+1):
            for dy in range(degree+1):
                for dz in range(degree-dy+1):
                    y, z = w+p[1]-1+dy, s+p[2]-2+dz
                    if y >= 0 and z >= 0:
                        value += sign*(-1)**degree*coeff[k-degree, y, z]
    return value


def main():
    for a in (8, 9, 10, 11):
        b = a+2
        w, s, k = a+3, a-2, a-4
        size = w+s+k
        assert size+s > 3*a+2 and size-(k+2) <= 2*a-1
        x = gap(a, a+1, w, s, k)
        y = gap(a+1, b, w, s, k)
        z = gap(a, b, w, s, k)
        assert z == x+y, (a, b, x, y, z)
        print(f"a={a} b={b} tail=({w},{s},1^{k}) gap={z} adjacent={x}+{y}")


if __name__ == "__main__":
    main()
