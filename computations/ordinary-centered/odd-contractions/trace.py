"""Check the invariant four-form evaluations by direct transvectants."""
from fractions import Fraction
from functools import cache
from math import comb, factorial
from collections import Counter


def falling(n, r):
    return comb(n, r)*factorial(r) if 0 <= r <= n else 0


@cache
def transvectant(n, j, a, b):
    k = n-j
    if a+b < k or a+b > n+j:
        return 0
    return sum((-1)**i*comb(k, i)*falling(a, i)*falling(n-b, i)
               *falling(b, k-i)*falling(n-a, k-i) for i in range(k+1))


def pairing(n, j, a, b, c, d):
    v = a+b-(n-j)
    if not 0 <= v <= 2*j or a+b+c+d != 2*n:
        return Fraction(0)
    return Fraction((-1)**(v+j)*transvectant(n, j, a, b)
                    *transvectant(n, j, c, d)*comb(2*j, j),
                    comb(2*j, v)*transvectant(n, j, 0, n)**2)


def four(n, j, a, b, c, d):
    return (pairing(n, j, a, b, c, d) - pairing(n, j, a, c, b, d)
            + pairing(n, j, a, d, b, c))


def second(j):
    # Polynomial in j of degree at most six, n=2j(j+1).
    n = 2*j*(j+1)
    return (sum((-1)**i*comb(3, i)*falling(3, i)*falling(n-j, i)
                *falling(j, 3-i)**2 for i in range(4))
            + falling(j, 3)*falling(j+3, 3))


if __name__ == '__main__':
    counts = Counter()
    for j in range(7):
        assert second(j) == 2*j*j*(j+1)**2*(2*j+1)**2
        counts['values for the degree-six identity'] += 1
    for n in range(6, 129, 2):
        for j in range(1, n, 2):
            val = four(n, j, 0, n, 1, n-1)
            assert val*n*n == 2*j*(j+1)-n-(comb(2*j, j) if j == n-1 else 0)
            counts['first test'] += 1
            if not val:
                assert n == 2*j*(j+1) and j >= 3
                val = four(n, j, 0, n, 3, n-3)
                assert val*falling(n, 3)**2 == second(j) > 0
                counts['second test'] += 1
                print('second test n, j, value', n, j, val)
    for key, val in sorted(counts.items()):
        print(key, val)
