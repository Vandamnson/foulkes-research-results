"""Rank two. Compare the inverse with coefficient extraction on both parities."""
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import cache
from itertools import product
assert __debug__


def test(n, e, tied, number):
    q = number(n)/(n+1)
    one = number(1)
    zero = number(0)
    m = 12*n
    exterior = round(.69*n)
    k, s = (exterior, 2*n) if e else (3*n, exterior)
    h, j = (s+1 if tied else s+1+n//4), s
    assert k+h+j < m
    T = q**m

    # Scalar coefficients at the finite geometric alphabets.
    def make(f, odd, length):
        seq = [one]
        for i in range(length):
            ratio = (q**i-q**f if odd else 1-q**(f+i))/(1-q**(i+1))
            seq.append(seq[-1]*ratio)
        return seq
    empty = make(m, e, k+h+j)
    singleton = make(m-1, 1-e, h)+[zero]
    def original(i, r):
        # Alternated coefficient, also on unsorted indices.
        return empty[k+h+j-i-r]*(singleton[i-1]*singleton[r]-singleton[i]*singleton[r-1])
    bare = original(h, j)
    assert bare > 0
    inv = [one]
    for a in range(h):
        inv.append((-1)**(a+1)-inv[-1]/q)
    exact = sum(inv[h-i]*inv[j-r]*original(i, r)
                for i in range(h+1) for r in range(j+1))/bare

    # Independent iteration in the original coefficient coordinates.
    P = [one, 1+1/q, 1/q]
    @cache
    def C(i, r):
        v = q**(k+h+j-i-r)
        ans = one
        for u in [q**i, q**r]:
            ans *= (((1-T*u if e else u-T)*(1-v))/((1-T)*(1-u*v)))**2
        return ans
    @cache
    def G(i, r, depth):
        if depth == 0 or i < 0 or r < 0:
            return zero
        at = G(i, r, depth-1)
        err = original(i, r)-sum(P[a]*P[b]*G(i-a, r-b, depth-1)
                                 for a, b in product(range(3), repeat=2))
        return at+C(i, r)*err
    depths = [1, 2, 3, 4, max(5, n//8)]
    values = [G(h, j, d)/bare for d in depths]
    G.cache_clear()
    C.cache_clear()
    return [exact]+values


def decimal(n, e, tied, prec):
    with localcontext() as ctx:
        ctx.prec = prec
        vals = test(n, e, tied, Decimal)
        ans = vals[0]
        return [format(ans, ".12f")]+[format(abs(v-ans), ".5E") for v in vals[1:]]


if __name__ == "__main__":
    checks = 0
    for n, e, tie in product([5, 8, 10], range(2), range(2)):
        with localcontext() as ctx:
            ctx.prec = 70
            exact = test(n, e, tie, Fraction)
            approx = test(n, e, tie, Decimal)
            for x, y in zip(exact, approx):
                assert abs(Decimal(x.numerator)/x.denominator-y) < Decimal("1e-45")
                checks += 1
    print("rational comparisons", checks)
    print("n e tied depth exact and absolute errors at depths 1, 2, 3, 4 and depth")
    for n, e, tie in product([24, 48, 96], range(2), range(2)):
        data = decimal(n, e, tie, 2*n+65)
        assert data == decimal(n, e, tie, 2*n+135)
        print(n, e, tie, max(5, n//8), *data, flush=True)
