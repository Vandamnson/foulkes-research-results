"""Exact site evaluations with both sum equations and full binary brackets."""
from fractions import Fraction
from itertools import combinations
from math import comb,prod
from random import Random


def bracket(x,y):
    return x[0]*y[1]-x[1]*y[0]


def points(a,t):
    W=[(1,1)]+[(1,0)]*2+[(0,1)]*(a-2)
    def group(n,k):
        x=[1]*(n-1)+[-n]
        y=[0]*n
        if k:
            assert 2<=k<=n
            y[:k]=[1]*(k-1)+[1-k]
        return list(zip(x,y))
    first=2 if t==1 or t>a-2 else 0
    second=0 if t<2 else t-(2 if t>a-2 else 0)
    Z=[(1,0)]+group(2,first)+group(a-2,second)
    assert all(sum(z[i]*w[j] for z,w in zip(Z,W))==0 for i in (0,1) for j in (0,1))
    return W,Z


def evaluate(W,Z,t,expand=False):
    a=len(W)-1
    s=0
    for i,(w,z) in enumerate(zip(W,Z)):
        rest=[j for j in range(a+1) if j!=i]
        fac=prod(bracket(w,W[j]) for j in rest)
        if not fac: continue
        P=[1]
        for j in rest:
            d=bracket(z,Z[j])
            P=[x*Z[j][0]+d*y for x,y in zip(P+[0],[0]+P)]
        if expand:
            assert P[t]==sum(prod(bracket(z,Z[j]) if j in U else Z[j][0]
                                   for j in rest) for U in combinations(rest,t))
        s+=fac*z[0]**(a-t)*P[t]
    return Fraction(s,comb(a,t))


def check(a):
    rng=Random(2442)
    for t in range(a+1):
        W,Z=points(a,t)
        f=evaluate(W,Z,t,a<=12)
        assert f
        perm=list(range(a+1))
        rng.shuffle(perm)
        assert f==evaluate([W[i] for i in perm],[Z[i] for i in perm],t)
        assert evaluate([(x,x+y) for x,y in W],Z,t)==f
        assert evaluate(W,Z[:2]+[(0,0)]+Z[3:],t)==0
    print('a',a,'nonzero highest evaluations',a+1)


if __name__=='__main__':
    for a in (6,8,10,12,20,34,50,64):check(a)
