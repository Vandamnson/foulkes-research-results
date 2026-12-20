"""Direct restriction ranks for scalar profiles and the failed two-coordinate extension."""
from functools import lru_cache
from itertools import product
from math import factorial
import sympy as sp

assert __debug__


@lru_cache(None)
def partitions(n, k, upper):
    if not k:
        return [()] if not n else []
    return [(i,)+p for i in range(min(n,upper), -1, -1) if i*k>=n
            for p in partitions(n-i,k-1,i)]


def orbits(a):
    # Use one representative for each output monomial orbit after eliminating site 0.
    # Sum over all profile permutations BEFORE eliminating that site. Rows correspond
    # to exponents at sites 1,...,a. The entries use monomial symmetric sums.
    b, N = a+1, a*(a+1)
    targets = partitions(N,a,N)
    def distance(p):
        return sum(max(0,b-t) for t in p[:a])

    def column(p):
        # Choosing the eliminated exponent leaves an orbit on the other sites.
        # Compute its coefficient at each target by a small multiset recursion.
        @lru_cache(None)
        def coefficient(rem, t):
            if not rem:
                return sp.S.One
            w = sp.S.Zero
            for i,x in enumerate(rem):
                if (i and rem[i-1]==x) or t[0] < x:
                    continue
                w += coefficient(rem[:i]+rem[i+1:], t[1:])/factorial(t[0]-x)
            return w
        v = []
        for t in targets:
            q = sum((-1)**x*factorial(x)*coefficient(p[:i]+p[i+1:], t)
                    for i,x in enumerate(p) if not i or x != p[i-1])
            assert int(q) == q
            v.append(int(q))
        return v

    base = [column(p) for p in partitions(N,b,N) if distance(p) <= a-2]
    balanced = column((a,)*b)
    sharp = column((a+1,)+(a,)*(a-1)+(a-1,))
    assert sharp == [-b*x for x in balanced]
    r = sp.Matrix(base).to_DM().rank()
    s = sp.Matrix(base+[balanced]).to_DM().rank()
    assert s == r+1
    print('a', a, 'orbit count', len(base), 'ranks before and after balanced column', r, s)


for a in range(2,6):
    orbits(a)


def test(a):
    # Evaluate the average of (11) via its full product rule along a centered path.
    b = a+1
    s = sp.Symbol('s')
    X = [s]+[1]*(a-1)+[1-a-s]
    Z = [0,1,-1]+[0]*(a-2)
    assert sum(X) == sum(Z) == 0
    answer = 0
    for u,j,i in product(range(b), repeat=3):
        if u == j or u == i:
            continue
        term = 1
        for h in range(b):
            if u == h:
                continue
            d = 2 if i == h else 0
            if j == h:
                term *= X[h]**(b-d)*Z[h]**d
            else:
                term *= ((b-d)*X[u]*X[h]**(b-d-1)*Z[h]**d
                         + (d*Z[u]*X[h]**(b-d)*Z[h] if d else 0))
        answer -= term
    value = sp.Poly(answer,s).nth(a-1) / b**a
    assert value == -sp.Rational(4,b*b)*(1-a)**a
    print('a', a, 'coefficient of order', a-1, 'in averaged image', value)


for a in range(3,9):
    test(a)
