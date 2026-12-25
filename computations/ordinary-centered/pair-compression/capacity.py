"""Dimension, reserve and integer checks for the lower-width comparison."""
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd


def D(d, i):
    return comb(2*d-3+i, d-1)


def colors():
    margin = None
    for d in range(5, 121):
        r = d-1
        A = D(r, 2)
        spare = D(d, 4)-d-D(r, 4)-(7*A-9)
        assert spare >= 0
        if r >= 5:
            x = r-5
            a = Q(D(d, 4)-D(r, 4), A)-Q(15, 2)
            assert a*2*(r+1)*(r+2)*(r+3) == 9*x**3+113*x*x+366*x+64
            assert a >= 0
        if margin is None or spare < margin[0]:
            margin = (spare, r, d)
        assert D(d, -1)-d >= D(r, -1)
        assert D(d, 0)-1 >= D(r, 0)
        assert d-2 >= 1+(d-2).bit_length()
        missing = sum(comb(2*d-5-j, d-3)*((j+1)//2) for j in range(d-1))
        bound = D(d, 0)-comb(2*d-5, d-3)
        assert 3*missing >= bound
        if d == 5:
            assert missing == 11
        else:
            assert bound > 3*(d*d-d)
        assert D(d, 0)*(d-1) == (4*(d-1)-2)*D(d-1, 0)
        loss = r*(r-1)//2+(D(r, 0)-1 if r >= 5 else 0)
        assert D(d, 0)-d*d > loss
        for i in [2, 3, 4, 8, 100]:
            p = d-2+i
            short = (d//2)*comb(p//2+d//2-1, d//2-1)
            assert 3*short <= D(d, i) and 2*short <= D(d, i)-d
    print("fourth-power reserve through d=120, minimum spare r d", *margin)
    for r in range(2, 16):
        d, k = max(5, r+1), 6
        c = D(r, 1)
        while D(d, k)-d < D(r, k)+c*(c+4):
            k += 2
        assert k >= 6 and k % 2 == 0
        if r <= 7:
            print("r d block size", r, d, k)


def slots():
    # Count one unmerged pair as a site, one new fourth power as a site.
    checked = 0
    for m, l, k, t, z, e, q in product(range(5), repeat=7):
        # m pairs, l linear, k recorded fourth powers, t triples,
        # z sites of degree six, e mixed sites with q row letters each.
        J = 2*m+l+4*k+3*t+6*z+e*q
        n = m+l+k+t+z+e
        assert J-2*m <= 3*(J-2*n)+6*e+4*l
        for err in (0, 2):
            u = min(J, J-2*m+2*err)
            assert 6*n <= 3*J-u+6*e+4*l+2*err
        checked += 1
    print("site savings across profiles", checked)


def bottom():
    count = 0
    for r, g in [(4, 1), (5, 1), (7, 4), (2, 3), (3, 5), (4, 96)]:
        d = r+g
        s = d-2
        a = 10**8+s%2
        c = a+s
        for differences in [(v,)+(0,)*(r-1) for v in (1, a//3, 3*a//4)]+[
                (a//(r*r),)*r, (0,)*(r-1)+(a//r,)]:
            delta = [sum(differences[i:]) for i in range(r)]
            h = [x//(2*s) for x in differences]
            base = [2*s*sum(h[i:]) for i in range(r)]
            Xd = sum(2*(d-i)*x for i, x in enumerate(h, 1))
            assert s*Xd == d*base[0]-sum(base)
            size = sum(delta)
            for E in (0, a//1000):
                J = 2*a+r*s+E-size
                for U in (0, J//4, J):
                    approx = Q(size, 2)-Q(d*delta[0]-size, s)+Q(U, 6)
                    assert approx == (U+Q(3*d, s)*(size-2*delta[0]))/6
                    n = (3*J-U)//6
                    X = a+g-Xd-n
                    e = s*n+J-E+size-sum(base)
                    assert s*X+e == d*(c-base[0])
                    assert e % gcd(d, s) == 0
                    assert abs(X-approx) <= E+10*r*d
                    count += 1
    print("auxiliary rounding, central congruence and site identities", count)


def example():
    for n in (316, 400, 4000, 40000, 4000000):
        a, b, c = 2*n-5, 2*n-4, 2*n-2
        assert n % 4 == 0 and c % 2 == 0 and n-5 >= 10*(2*4*4-1)+1
        assert (c+4)*n+(a-4-n)*c+2 == a*b
        assert 6*n+2*(n-5)+2 == 4*c
        assert n-8 >= 0 and (n-8) % 4 == 0
        assert a-4-n == n-9 and n+5*(2-2*2) == n-10
        print("n a previous deficit new margin", n, a, n-9, n-10)


if __name__ == "__main__":
    colors()
    slots()
    bottom()
    example()
