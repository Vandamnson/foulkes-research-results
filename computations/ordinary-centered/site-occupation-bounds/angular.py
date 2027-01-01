"""Compute the total-spin eigenvectors by lowering binary forms over Z."""
from math import comb, factorial, prod
from fractions import Fraction as Q
from functools import cache
from random import Random


@cache
def fac(n):
    return factorial(n)


def test(u, v, j):
    # First and second binary degrees u,v are twice their respective spins.
    # Highest vector (xw-yz)^d x^(u-d) z^(v-d), lowered j times / j!.
    d = (u+v)//2-j
    m = (u+v)//2
    assert 0 <= d <= min(u, v)
    coeff = {}
    # The determinant is fixed by the simultaneous lowering.
    for l in range(max(0, j-v+d), min(u-d, j)+1):
        b = comb(u-d, l)*comb(v-d, j-l)
        for r in range(d+1):
            k = l+r
            coeff[k] = coeff.get(k, 0)+(-1)**r*b*comb(d, r)
    # k is the y exponent, m-k the w exponent.
    norm = var = 0
    for k, x in coeff.items():
        p, q = k, m-k
        assert 0 <= p <= u and 0 <= q <= v
        # J_- J_+ on the weight-zero subspace.
        check = ((u-p+1)*p+(v-q+1)*q)*x
        check += (p+1)*(v-q+1)*coeff.get(k+1, 0)
        check += (q+1)*(u-p+1)*coeff.get(k-1, 0)
        assert check == j*(j+1)*x
        mass = x*x*prod(fac(t) for t in (u-p, p, v-q, q))
        norm += mass
        var += mass*(u-2*p)**2  # four times A_z squared
    assert norm > 0
    assert 3*var <= 2*min(u*(u+2), v*(v+2))*norm
    assert 3*4*var <= 2*((u+v)**2+4*(u+v))*norm
    return Q(var, u*(u+2)*norm) if u else Q(0)


def spin_checks():
    largest = Q()
    count = first = 0
    for u in range(51):
        for v in range(u % 2, 51, 2):
            for j in range(abs(u-v)//2, (u+v)//2+1):
                value = test(u, v, j)
                largest = max(largest, value)
                count += 1
                first += j == 1
    print("weight-zero spin eigenvectors / spin-one cases", count, first)
    print("largest observed normalized second moment", largest)


def mixed_terms():
    rng = Random(127)
    cases = 0
    for p in range(2, 23):
        for _ in range(150):
            a = [rng.randrange(1001) for _ in range(rng.randrange(2, 24))]
            n = len(a)
            lhs = sum((x+y)**p-x**p-y**p
                      for i, x in enumerate(a) for y in a[:i])
            assert lhs <= (2**p-2)*sum(a)*sum(x**(p-1) for x in a)
            cases += 1
    print("moment expansions", cases)


if __name__ == "__main__":
    spin_checks()
    mixed_terms()
