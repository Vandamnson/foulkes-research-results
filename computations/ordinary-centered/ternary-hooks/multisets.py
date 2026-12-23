"""Exact conditioned multiset laws, covariances and changes of the alphabet."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod
from collections import Counter
assert __debug__


def letters(c,x,u,unit):
    return [x**v*u**i for i in range(c+1) for v in range(c-i+1)
            if v+i>0 or unit]


def complete(B,k):
    h = [F(1)]+[F(0)]*k
    for m in B:
        for j in range(1,k+1):
            h[j] += m*h[j-1]
    return h


def conditional(B,k):
    # No generating function in the enumeration. Occupations are counted directly.
    d = len(B)
    h = complete(B,k)
    mass = F(0)
    m1 = [F(0)]*d
    m2 = [[F(0)]*d for _ in B]
    for J in combinations_with_replacement(range(d),k):
        weight = prod(B[i] for i in J)
        mass += weight
        count = Counter(J)
        for i,r in count.items():
            m1[i] += weight*r
            for j,s in count.items():
                m2[i][j] += weight*r*s
    assert mass==h[k]
    assert all(h[i]**2>=h[i-1]*h[i+1] for i in range(1,k))
    assert all(j*h[j]>=h[1]*h[j-1] for j in range(1,k+1))
    for i,x in enumerate(B):
        assert m1[i]==sum(x**r*h[k-r] for r in range(1,k+1))
        for j,y in enumerate(B):
            if j!=i:
                assert m2[i][j]*mass<=m1[i]*m1[j]
                assert m2[i][j]==sum(x**r*y**s*h[k-r-s]
                                     for r in range(1,k+1) for s in range(1,k-r+1))
    # The signs here test the factor two in the variance bound.
    for shift in range(4):
        b = [((i*3+shift)%7)-3 for i in range(d)]
        C = [[mass*m2[i][j]-m1[i]*m1[j] for j in range(d)] for i in range(d)]
        var = sum(b[i]*b[j]*C[i][j] for i,j in product(range(d),repeat=2))
        assert 0<=var<=2*sum(b[i]**2*C[i][i] for i in range(d))
    return d*(d-1)//2


def caps():
    tested = 0
    for x,u in ((F(1,2),F(1,5)),(F(3,4),F(2,5)),(F(9,10),F(3,5))):
        for c in range(3,10):
            full = complete(letters(c,x,u,True),16)
            small = complete(letters(c-1,x,u,True),16)
            plus = complete(letters(c,x,u,False),16)
            diag = [x**(c-i)*u**i for i in range(c+1)]
            for k in range(1,17):
                radius = small[k-1]/small[k]
                assert radius<=1
                ratio = prod(1/(1-radius*t) for t in diag)
                assert plus[k]==full[k]-full[k-1]
                assert plus[k]>=x**k*small[k]>=x**k*small[k-1]
                assert full[k-1]<=small[k-1]*ratio
                assert x**k*full[k-1]<=plus[k]*ratio
                tested += 1
    print('cap inequalities',tested)


if __name__=='__main__':
    pairs = trials = 0
    for x,u in ((F(1,2),F(1,4)),(F(3,4),F(2,3))):
        for c,unit,k in product((2,3),(True,False),range(1,6)):
            pairs += conditional(letters(c,x,u,unit),k)
            trials += 1
    print('conditioned laws',trials,'pair covariances',pairs,'signed projections',4*trials)
    caps()
