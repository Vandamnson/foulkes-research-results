"""Exact four-linear polarization of the binary moment-map quartic."""
from functools import cache
from math import comb, factorial


def falling(n, k):
    return factorial(n) // factorial(n-k) if 0 <= k <= n else 0


@cache
def bracket(a, i, b, j, r):
    """Coefficient of the r-th transvectant of x^(a-i)y^i,x^(b-j)y^j."""
    return sum((-1)**k * comb(r, k) * falling(a-i, r-k) * falling(i, k)
               * falling(b-j, k) * falling(j, r-k) for k in range(r+1))


@cache
def direct_pair(a, i, j, k, l):
    r = a-1
    u, v = i+j-r, k+l-r
    if u < 0 or u > 2 or v < 0 or v > 2:
        return 0
    return bracket(a, i, a, j, r) * bracket(a, k, a, l, r) * bracket(2, u, 2, v, 2)


def catalecticant(a, r):
    # Test the r-bracket highest weight against its lowest-weight partner.
    total = 0
    for i in range(r+1):
        for p in range(r+1):
            j, k, l = r-i, a-r+p, a-p
            polarization = (direct_pair(a, i, j, k, l) + direct_pair(a, i, k, j, l)
                            + direct_pair(a, i, l, j, k))
            total += (-1)**(i+p) * comb(r, i) * comb(r, p) * polarization
    return total


if __name__ == "__main__":
    checks = 0
    for a in range(3, 26, 2):
        for r in range(0, a, 2):
            assert catalecticant(a, r) != 0, (a, r)
            checks += 1
    print(f"Passed {checks} exact binary catalecticant tests for odd a=3,...,25.")
