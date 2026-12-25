"""Source terms, pair deficit, hook interpolation, and the usable cubic degree."""
from math import comb, lcm
from fractions import Fraction as Q


def test(groups, i, u):
    h = sum(count for degree, count in groups)
    k = 1+sum((degree-1)*count for degree, count in groups)
    assert all(count == comb(degree+4, 2) and degree % 2 == 0
               for degree, count in groups)
    assert k >= 225 and k == (i-1)*u+1 and comb(i+6, 3) >= u > h > 56
    A = k-1+h
    for n in (10, 11, 120, 10**6):
        a = n*A-9
        b = a+1
        c = b+2
        assert a-3 >= n*h and not c % 2
        assert n*(c+k)+(h-1)*n*(c+1)+(a-3-h*n)*c == a*b
        assert (a-h*n) % 3 == 0 and a-h*n >= 9*k
        assert 2*a+A*n == 3*c and 3*b+A*n == 4*c
    nu, rho = Q(h-1, u-1), Q(u-h, u-1)
    assert nu*u+rho == h and nu+rho == 1
    j = 2*((k+2)//4)
    # Dummy steps test divisibility only. Existence of the actual
    # invariant steps is a separate argument.
    for w, L0 in ((1, 8*k), (19, 112*k), (1009, 8192*k)):
        M = rho*k/(j*L0)
        period = lcm((nu/w).denominator, M.denominator,
                     Q(A, 8).denominator, (nu*u/8).denominator)
        n = period*(1+2*(20*(8*k-1)+9)//(period*A))
        assert (n*nu/w).denominator == (n*M).denominator == 1
        X = n*A-8-n*nu*u-n*M*L0
        assert X.denominator == 1 and X % 8 == 0
        assert 2*X >= n*A-16 and X >= 20*(8*k-1)+1
        assert n*M*L0*j+n*nu*u*i == n*A
    return (A, k, h, h-56, nu, rho)


def cap(t):
    return comb(2*t+8, 3)-3*comb(6*t+8, 2)


first = test([(2, 15), (6, 45)], 4, 80)
print("A k h minimum nonpair rate and two coefficients", *first)
for t in range(50, 1051):
    p = 6*t+4
    h = comb(p+4, 2)
    data = test([(p, h)], 2*t+2, 3*h)
    if t in (50, 100, 1050):
        print("t", t, "A k h minimum nonpair rate", *data[:4])
f = [cap(t) for t in range(50, 55)]
coeff = []
for _ in range(4):
    coeff.append(f[0])
    f = [y-x for x, y in zip(f, f[1:])]
assert f == [0] and min(coeff) > 0
print("positive Newton coefficients at t=50", coeff)

# Exhaust all remainders for one illustrative common period and check
# the two symbolic coefficients that give the general mod-four identity.
nu, rho = Q(59, 79), Q(20, 79)
j, k, A, h, u = 120, 241, 300, 60, 80
w, L0 = 1, 8*k
period = lcm((nu/w).denominator, (rho*k/(j*L0)).denominator,
             Q(A, 8).denominator, (nu*u/8).denominator)
n0 = 1000*period
blocks = n0*nu*u+n0*rho*k/j
assert blocks.denominator == 1 and blocks % 8 == 0
assert (A*n0-8-blocks) % 4 == 0
assert (A-h-(3*h+A)) % 4 == 0
for r in range(period):
    e = r*(3*h+A)
    X = A*(n0+r)-8-blocks-r*h
    assert X % 4 == e % 4
    assert X >= 20*(8*k-1)+1
    assert 3*X+e+3*blocks+A*n0 == 4*(A*(n0+r)-6)
print(period, "all remainders for illustrative period, including zero")
