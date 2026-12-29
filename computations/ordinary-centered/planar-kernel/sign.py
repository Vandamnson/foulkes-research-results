"""Independent rational checks for the last product in Section 9."""
from fractions import Fraction as Q
from functools import cache
from math import comb, prod


ALPHA = Q(8, 3)


@cache
def rho(j):
    return prod((ALPHA+h)/(h+1) for h in range(j))


def R(i, j, cut):
    # Divided coefficient of R in the product test.
    def term(p):
        return rho(p) if p >= cut else 0

    return ((i+4)*(j+4) *
            sum((-1)**h*comb(4, h)*term(i+4-h)*term(j+h) for h in range(5)))


def D(i, j, cut=0):
    return R(i+2, j+1, cut)-R(i+1, j+2, cut)


def line(n, cut):
    return sum((-1)**j*comb(n-1, j)*D(n-1-j, j, cut) for j in range(n))


def moment(t, j):
    return sum((-1)**i*comb(t, i)*rho(j+i)*rho(j+t-i) for i in range(t+1))


def denominator(n):
    return prod(range(n+1, n+6))


def numerator(n):
    return (n-1)*(4*n**4+145*n**3+1705*n*n+9880*n+22176)


def coefficients(values):
    # Coefficients of the polynomial taking the given values at 0, 1, ...
    out = [Q(0)]*len(values)
    basis = [Q(1)]
    while values:
        for j, c in enumerate(basis):
            out[j] += values[0]*c
        values = [v-u for u, v in zip(values, values[1:])]
        k = len(basis)
        basis = [(x-(k-1)*y)/k for x, y in zip([0]+basis, basis+[0])]
    return out


# After multiplication by (n+1)_5 and division by rho_n both expressions
# for P_n are polynomials of degree at most six, so seven values suffice.
for n in range(1, 8):
    assert (D(n-1, 0)*denominator(n)*2187 ==
            8*(n+5)*rho(n)*numerator(n))
print('axis polynomial agrees at seven points')
lower = coefficients([numerator(n)-2*denominator(n) for n in range(2, 8)])
assert all(c > 0 for c in lower)
print('lower-bound polynomial in n-2, ascending order', list(map(str, lower)))

for j in (1, 2):
    a, c = ALPHA+j, j+1

    def top(t):
        return (t+1)*(t+2*(c-a))*(t+2*a)

    def bottom(t):
        return (t+c+1)*(t+2*c)*(t+c)

    difference = coefficients([bottom(t)-top(t) for t in range(4)])
    assert all(x > 0 for x in difference[:3]) and difference[-1] == 0
    for t in range(0, 82, 2):
        assert moment(t+2, j)*bottom(t) == moment(t, j)*top(t)
    print('moment', j, 'denominator minus numerator', list(map(str, difference)))

assert moment(10, 1) == Q(613088, 14348907) < Q(1, 20)
assert Q(32*23, 2187) > Q(1, 4)
for n in range(2, 82, 2):
    axis = D(n-1, 0)
    center = line(n, 0)
    assert center == 5*(n+5)*moment(n+4, 1)-n*(n-1)*moment(n+2, 2)
    assert center-2*axis == line(n, 2)-2*D(n-1, 0, 2)
    if n >= 22:
        assert center < Q(n+5, 4) < 2*axis
print('full and truncated series agree on the difference for even n=2,...,80')
