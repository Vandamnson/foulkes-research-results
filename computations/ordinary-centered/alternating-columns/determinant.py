"""Test the virtual letter in (23) against integer Jacobi-Trudi determinants."""
from fractions import Fraction as Fr
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import determinant, partitions
assert __debug__


def jt(tau, p, b, N, s):
    # q=p/b and z=q^s. Scale every letter by b^(N-1) p^2.
    scale = b**(N-1)*p*p
    x = p**(s+2)*b**(N-1-s)
    h = [1]+[0]*(sum(tau)+1)
    for k in range(N):
        y = p**(k+2)*b**(N-1-k)
        for j in range(1, len(h)):
            h[j] += y*h[j-1]
    for j in range(len(h)-1, 0, -1):
        h[j] -= x*h[j-1]
    l = len(tau)
    val = determinant([[h[t-i+j] if t-i+j >= 0 else 0
                        for j in range(l)] for i, t in enumerate(tau)])
    return Fr(val, scale**sum(tau))


def formula(tau, q, N, s):
    l = len(tau)
    Q, z = q**(N-l), q**s
    e = [1]+[0]*l
    for i, v in enumerate(tau):
        x = q**(-v-l+1+i)
        for j in range(i+1, 0, -1):
            e[j] += x*e[j-1]
    # Combined numerator. No division at possible zeros of individual terms.
    return sum(e[k]*prod(1-z*q**(-j) for j in range(k))
               * prod(z*q**(-j)-Q for j in range(k, l))
               for k in range(l+1))/prod(q**(-j)-Q for j in range(l))


def test(p, b, N, cap):
    q = Fr(p, b)
    cases = negative = zero = 0
    for h in range(cap+1):
        for tau in partitions(h, N-1):
            ref = jt(tau, p, b, N, 0)
            assert ref > 0
            for s in (-2, -1, 1, 2, N-1):
                value = jt(tau, p, b, N, s)
                assert formula(tau, q, N, s)*ref == value
                cases += 1
                negative += value < 0
                zero += value == 0
    print("q", q, "alphabet", N, "through size", cap, "ratios", cases,
          "negative", negative, "zero", zero)


if __name__ == "__main__":
    # The divided difference for a two-box row must use the entire alphabet.
    q = Fr(2, 3)
    N = 8
    diff = (jt((2,), 2, 3, N, 0)-jt((2,), 2, 3, N, 1))/(1-q)
    assert diff == -sum(q**i for i in range(N))
    print("two-box divided difference", diff)
    test(2, 3, 9, 13)
    test(7, 8, 13, 14)
    test(63, 64, 23, 12)
