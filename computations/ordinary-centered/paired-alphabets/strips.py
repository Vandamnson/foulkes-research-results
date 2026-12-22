"""Rational tests of the strip transform, transpose, and log concavity."""
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import prod
assert __debug__


def parts(n, cap=None):
    if not n:
        yield ()
        return
    for k in range(min(n, cap or n), 0, -1):
        for t in parts(n-k, k):
            yield (k,)+t


def transpose(p):
    return tuple(sum(u > j for u in p) for j in range(max(p, default=0)))


@cache
def principal(p, q):
    t = transpose(p)
    return q**sum(i*a for i, a in enumerate(p))/prod(
        1-q**(v-j+t[j]-i-1) for i, v in enumerate(p) for j in range(v))


def horizontal(p):
    return (tuple(v for v in u if v) for u in product(
        *(range(b, a+1) for a, b in zip(p, p[1:]+(0,)))))


def strips(p, q, vert):
    n = len(p) if vert else max(p, default=0)
    result = [Q(0)]*(n+1)
    for s in horizontal(transpose(p) if vert else p):
        psi = transpose(s) if vert else s
        result[sum(p)-sum(psi)] += principal(psi, q)/principal(p, q)
    return result


def linear(poly, a, b):
    return [a*x+b*y for x, y in zip(poly+[0], [0]+poly)]


def diagonal(p, q):
    ans, den = [Q(1)], [Q(1)]
    for i, (row, col) in enumerate(zip(p, transpose(p))):
        if row <= i:
            break
        ans = linear(ans, 1, q**(row-i)-1)
        den = linear(den, 1, q**(i+1-col)-1)
    return ans, den


def verify(p, q, E):
    # Check the polynomial identity after multiplying by the common
    # denominator in the Newton basis, at every coefficient.
    top, bot = diagonal(p, q)
    def conv(x, y):
        t = [0]*(len(x)+len(y)-1)
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                t[i+j] += a*b
        return t
    rhs, common = [Q(1)], [Q(1)]
    for j, e in enumerate(E[1:]):
        rhs = linear(rhs, q**j, 1-q**j)
        rhs[-1] += (-1)**(j+1)*e
        common = linear(common, q**j, 1-q**j)
    assert conv(top, common) == conv(bot, rhs)


if __name__ == "__main__":
    for q in [Q(1, 2), Q(15, 16)]:
        checks = links = concave = 0
        for n in range(13):
            for p in parts(n):
                H, E = [strips(p, q, vert) for vert in (False, True)]
                verify(p, q, E)
                rev = strips(transpose(p), 1/q, True)
                verify(transpose(p), 1/q, rev)
                assert H == [(-q)**i*v for i, v in enumerate(rev)]
                assert sum((-1)**i*v for i, v in enumerate(E)) == q**n
                assert sum(q**(-i)*v for i, v in enumerate(H)) == q**(-n)
                for t in [E, H]:
                    assert min(t) > 0
                    for a, b, c in zip(t, t[1:], t[2:]):
                        assert b*b >= a*c
                        concave += 1
                checks += 1
                links += len(H)
        print("q", q, "polynomial identities", checks*2, "transpose coefficients",
              links, "log concavity", concave)
