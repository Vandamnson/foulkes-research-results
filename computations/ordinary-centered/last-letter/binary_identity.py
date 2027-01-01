"""Integer polynomial and frame checks for Top.md. Assertions are required."""
from itertools import product
from math import comb, factorial


def c0(m, B, z):
    return m*((2*m-1)*z*z-B*(B+m-1))


def c(m, B, z, k):
    return c0(m, B, z)+(2*B-1)*(B*k*k-(2*m-1)*k*z)


def direct(m, B, z, k):
    def falling(x):
        return x*(x-1)
    a, b, i, j = m+k, m-k, B+z, B-z
    return (falling(a)*falling(j) - 2*a*b*i*j + falling(b)*falling(i))//2


def check_polynomials():
    # Degrees in m,B,z,k in (7) are at most 2 each.
    count = 0
    for m, B, z, k in product(range(3,6), range(3,6), range(-1,2), range(-1,2)):
        assert c(m,B,z,k) == direct(m,B,z,k)
        count += 1
    print("coefficient grid", count)
    # Subtract c0(z) before clearing the two denominators.
    # The cleared numerators have degree <= 5 in each variable.
    count = 0
    for m, B, z in product(range(2,8), range(1,7), range(6)):
        a = c0(m,B,z)
        s = 0
        for k in (-2, 2):
            assert c0(m,B,z+k)-a == 4*m*(2*m-1)*(1+k*z//2)
            s += (c(m,B,z,k)-a)*(c(m,B,z+k,-k)-a)*(1-k*z//2)
        expect = 8*(2*B-1)*(2*B+2*m-1)*(4*B*(B+m-1)-(2*m-1)*z*z)
        assert s == expect
        count += 1
    print("cleared numerator grid", count)


def check_frame():
    # Extract the two largest possible receiver degrees in the generating
    # function of Section 6 by both binomial expansions.
    count = 0
    for s, q in product(range(2, 51, 2), range(2, 39, 2)):
        d = s*q
        p = [0]*(s+1)
        for c0_, power, shift in ((s, s-1, 1), (d, s, 0)):
            for j in range(power+1):
                a = c0_*comb(power,j)*comb(q,s-j)*(-1)**(s-j)
                for k in range(j+1):
                    p[k+shift] += a*comb(j,k)*(-1)**(j-k)
        assert p[s] == 0
        assert p[s-1] == -s*(s+1)*q*(q+1)//2
        if (s, q) == (2, 2):
            print("first nonzero on example (8,8,2)", factorial(s)*p[s-1])
        count += 1
    print("exceptional frame tests", count)


if __name__ == "__main__":
    assert __debug__
    check_polynomials()
    check_frame()
