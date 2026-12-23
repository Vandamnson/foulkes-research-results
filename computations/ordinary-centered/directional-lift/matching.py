"""Dual points in two or three dimensions, arbitrary simultaneous B,C shifts."""
from fractions import Fraction as Q
from functools import cache
from collections import Counter
from itertools import product
from random import Random
from math import prod


def check(d,s,t,seed):
    rand = Random(seed)
    zletters = tuple(i%2 for i in range(s))
    xletters = tuple(i%2 for i in range(t))
    p = d+t-s
    vec = lambda:tuple(rand.randint(1,4) for _ in range(d))
    cores = (vec(),)*p if t<=d else tuple(vec() for j in range(p))
    aux = tuple(vec() for _ in zletters)
    B = [[Q(rand.randrange(-5,6),4) for _ in range(2)] for _ in range(d)]
    C = [[Q(rand.randrange(-5,6),3) for _ in range(2)] for _ in range(2)]

    @cache
    def linear(core):
        """Expand the product of the given linear core forms."""
        if not core:
            return {(0,)*d:1}
        out = Counter()
        for m,v in linear(core[1:]).items():
            for i,a in enumerate(core[0]):
                m1 = list(m)
                m1[i]+=1
                out[tuple(m1)]+=a*v
        return out

    @cache
    def point(c,z,x):
        assert sum(c)+sum(z)-sum(x)==d
        return Q(rand.randint(1,29))

    def dec(a,i):
        v = list(a)
        v[i]-=1
        return tuple(v)

    @cache
    def translated(c,z,x):
        # Hyperplane exponential via recursing on the last X letter.
        # Earlier X letters may remain unmatched, so keep them separate.
        jlist = tuple(j for j,n in enumerate(x) for _ in range(n))
        @cache
        def act(c,z,unused,idx):
            if idx==len(jlist):
                return point(c,z,unused)
            j = jlist[idx]
            y = list(unused)
            y[j]+=1
            total = act(c,z,tuple(y),idx+1)
            for i,n in enumerate(c):
                if n:
                    total += n*B[i][j]*act(dec(c,i),z,unused,idx+1)
            for i,n in enumerate(z):
                if n:
                    total += n*C[i][j]*act(c,dec(z,i),unused,idx+1)
            return total
        return act(c,z,(0,0),0)

    def calc(ground,drop=False):
        @cache
        def evalmode(core,Z=(),X=()):
            if drop and (len(Z),len(X)) in {(1,0),(0,1),(1,1)}:
                return Q(0)
            z = (Z.count(0),Z.count(1))
            x = (X.count(0),X.count(1))
            return sum(v*ground(m,z,x) for m,v in linear(core).items())

        @cache
        def D(u,l):
            return evalmode((u,)*(d+1),(),(l,))/((d+1)*evalmode((u,)*d))

        @cache
        def E(j,l,w):
            return (evalmode((w,)*d,(j,),(l,))-
                    d*evalmode((w,)*(d-1),(j,))*D(w,l))/evalmode((w,)*d)

        @cache
        def matching(I,J,X,pos):
            if pos==t:
                return evalmode(tuple(cores[i] for i in I),
                                tuple(zletters[j] for j in J),X)
            l = xletters[pos]
            ans = matching(I,J,X+(l,),pos+1)
            for j,i in enumerate(I):
                ans -= D(cores[i],l)*matching(I[:j]+I[j+1:],J,X,pos+1)
            for r,j in enumerate(J):
                ans -= E(zletters[j],l,aux[j])*matching(I,J[:r]+J[r+1:],X,pos+1)
            return ans
        I,J = tuple(range(p)),tuple(range(s))
        res = matching(I,J,(),0)
        if drop:
            assert res == evalmode(cores,zletters,xletters)
        den = (evalmode((cores[0],)*d)**t if t<=d else
               prod(evalmode((u,)*d) for u in cores))
        den *= prod(evalmode((z,)*d)**2 for z in aux)
        return res, res*den

    base = calc(point)
    assert base[0] and base[1].denominator>0
    assert calc(translated) == base
    assert calc(point,True)[0]
    # Scalar powers (d+1) clear all residual integer denominators.
    assert ((d+1)**t*base[1]).denominator==1
    return base[1]


if __name__ == '__main__':
    for d,s,t in [(2,2,1),(2,0,2),(2,3,2),(2,2,3),(3,4,3),(3,1,4),(3,3,5)]:
        got = [check(d,s,t,i) for i in range(3)]
        print('d s t samples numerator modulo 1009:',d,s,t,len(got),got[0].numerator%1009)
