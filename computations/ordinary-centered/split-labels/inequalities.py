"""Exact hook inequalities and the discrete choices in the splitting argument."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod
from batches import parts, f, contains, cache


@cache
def shape(lam):
    shift=sum(i*u for i,u in enumerate(lam))
    hooks=[u-j+sum(x>j for x in lam[i+1:])
           for i,u in enumerate(lam) for j in range(u)]
    assert prod(hooks)*f(lam)==factorial(sum(lam))
    return shift,hooks


@cache
def data(lam,z):
    shift,hooks=shape(lam)
    S=z**shift/prod(1-z**d for d in hooks)
    mean=shift+sum(d*z**d/(1-z**d) for d in hooks)
    return S/f(lam),mean


def weights():
    pairs=corners=0
    for q in (4,9,19):
        z=Q(q-1,q)
        for w in range(1,12):
            for lam in parts(w):
                s,mu=data(lam,z)
                for v in range(1,w+1):
                    for alpha in parts(w-v):
                        if not contains(lam,alpha): continue
                        r,rmu=data(alpha,z)
                        # q-1 <= 1/(-log z) <= q, and d/(1-z^d) <= d+q.
                        assert s/r>=(Q(q-1,w)*z**w)**v
                        assert r/s>=(Q(w,3*(q+w))*z**w)**v
                        if v==1:
                            assert abs(mu-rmu)<=len(lam)+3*q
                            corners+=1
                        pairs+=1
    print("hook ratios",pairs,"one-box mean changes",corners)


def budget():
    for k in (1,2):
        for i in range(3 if k==1 else 7,1001):
            x=5*(Q(4*i*i,(i+1)**2)-1-k)
            assert x<=i-1-2*(k-1)
    # F(9/10) dominates the upper bound for the chosen pair.
    y=Q(9,10)
    assert y-y*y/4>Q(2,3)
    print("budget inequalities",998+994)


def split():
    tests=over=twobatch=0
    for j,parity,u in product(range(2,18),(0,1),range(1,8)):
        groups=[(j*(2*k+parity)+u%j,1+(u*k)%4) for k in range(6,14)]
        available=[]
        for d,n in groups:
            r=d//(2*j)
            r-=1-r%2
            assert 3*j*r>=d and r%2 and 2*j*r<=d
            available.extend([(d,r)]*n)
        donors={d for d,n in groups}
        for t in range(1,1+sum(r for d,r in available)):
            sent=0
            cuts={}
            for d,r in available:
                if sent>=t: break
                v=min(r,(t-sent)//2*2+1)
                cuts.setdefault(d,set()).add(v)
                r0=d-v*j
                assert r0 not in donors and j not in donors
                assert r0//j%2!=parity and 2*r0>=d and r0>j
                sent+=v
            assert t<=sent<=t+1
            b=[len(a) for a in cuts.values()]
            assert max(b)<=2 and all(x==1 for x in b[:-1])
            tests+=1
            over+=sent>t
            twobatch+=b[-1]==2
    assert over and twobatch
    print("greedy splits",tests,"overshoots by one",over,"second batches",twobatch)


if __name__=="__main__":
    assert __debug__
    weights()
    budget()
    split()
