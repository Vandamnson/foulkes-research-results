"""Exact tests of Variation.md. No plethysm computations at large ranks."""
from functools import lru_cache
from fractions import Fraction
from math import comb, factorial, prod


def scalar(caps):
    """Primitive at the middle, by multiplication of weight polynomials."""
    assert sum(caps) % 2 == 0
    row = [1]
    for h in caps:
        tail = [0]*(len(row)+h)
        for i, z in enumerate(row):
            for d in range(h+1):
                tail[i+d] += z
        row = tail
    mid = sum(caps)//2
    return row[mid] - (row[mid-1] if mid else 0)


def equal_halves():
    count = 0
    for a in range(6, 26):
        for e in range(1, 10):
            for K in range(a*e//2):
                m, r = divmod(2*K+2, a)
                caps = [m]*(a-r)+[m+1]*r
                assert max(caps) <= e
                counts = [caps.count(m), caps.count(m+1)]
                j = m % 2
                assert counts[1-j] % 2 == 0
                if counts[j] % 2:
                    if m+j == 0:
                        reserved = [0]
                    elif counts[j] >= 3:
                        reserved = [m+j]*3
                    else:
                        reserved = [m+j, m+1-j, m+1-j]
                else:
                    reserved = []
                assert scalar(reserved) == 1
                for d in reserved:
                    counts[d-m] -= 1
                assert all(y >= 0 and not y % 2 for y in counts)
                H2 = prod((m+i+1)**y for i, y in enumerate(counts))
                assert scalar(caps)*(K+2)**3 >= H2 >= (m+1)**(a-3)
                count += 1
    print("Adjacent caps and squared tensor product estimates", count)


def shapes(n, top):
    if not n:
        yield ()
        return
    for t in range(top+1):
        for u in shapes(n-1, t):
            yield (t,)+u


def partitions(n, top):
    if n == 0:
        yield ()
        return
    for t in range(1, min(n, top)+1):
        for u in partitions(n-t, t):
            yield (t,)+u


def det(matrix):
    if not matrix:
        return 1
    return sum((-1)**i*x*det(tuple(row[:i]+row[i+1:] for row in matrix[1:]))
               for i, x in enumerate(matrix[0]) if x)


@lru_cache(None)
def centered_h(cyc):
    # Complete homogeneous characters on the sum-zero representation.
    val = [1]+[0]*18
    for d in cyc:
        for i in range(d, len(val)):
            val[i] += val[i-d]
    return tuple(x-(val[i-1] if i else 0) for i, x in enumerate(val))


def char(shape, cyc):
    row = centered_h(cyc)
    return det(tuple(tuple(row[u+j-i] if u+j>=i else 0
                           for j in range(len(shape))) for i,u in enumerate(shape)))


def traces():
    count = 0
    for a in (6, 7):
        for nu in shapes(a-2, a-1):
            if not nu[0]:
                continue
            total = sum(abs(x-nu[len(nu)//2]) for x in nu)
            small, big = (char(nu, (1,)*j) for j in (a-1, a))
            assert big*factorial(a-2) == small*prod(
                a-2-i+x for i,x in enumerate(nu))
            for j, dim in ((a-1, small), (a, big)):
                for cyc in partitions(j, j):
                    u = j-cyc.count(1)
                    if not u:
                        continue
                    # The rational lower bound (1-x/16)^16 <= exp(-x).
                    den = 48*a*16
                    num = den - u*total
                    assert num >= 0
                    assert abs(char(nu, cyc))*den**16 <= dim*num**16
                    count += 1
    print("Normalized characters by cycle type and Weyl dimension ratios", count)


def examples():
    a, b, v, q, K = 4095, 4096, 512, 4094, 2046
    B = a+1+K
    p = (a-2-v)*q
    A = a*b-p-B
    assert (A, B, q, a-2-v) == (2106364, 6142, 4094, 3581)
    assert A >= B >= q and all(d%2 == 0 for d in (b,A,B,q))
    assert q == a-1 and 2*(K+1) == a-1 and 2*B+p <= a*a-1
    assert 2*v < a-2 and v*q > 480*a
    assert sum(Fraction(10**j, factorial(j)) for j in range(15)) > 4*a
    ratio = Fraction(comb(8187,4093), comb(4606,512))
    assert ratio == Fraction(prod(range(q+v+1, q+a-1)), prod(range(v+1, a-1)))
    rhs = 2*a*(a-1)*(K+2)**4*comb(K+a, a)
    assert ratio > (1 << 160)*rhs
    print("Finite comparison with E=0, even transverse degree and a=4095 passes")
    count = 0
    for a in range(7, 501, 2):
        for E in range(2, a-1, 4):
            q, b, B = a-1-E, a+1, a+a*(E//2)
            assert 2*(B-a)==a*E and B+2*q>=B>=q
            assert all(d%2 == 0 for d in (B+2*q, B, q, b))
            assert 2*B+a*q==a*b
            assert (2*B+(a-2)*q <= a*a-1) == (2*E <= a-3)
            count += 1
    print("Midpoint family parameters, sizes and parities", count)


if __name__ == "__main__":
    equal_halves()
    traces()
    examples()
