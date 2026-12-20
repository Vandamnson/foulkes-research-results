"""Check unequal outside weights, including all insertion factors of the final projection."""
from fractions import Fraction as Q
from math import prod
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'several-free-slots'))
from splitting import averaged
from budget import ceil
assert __debug__


def trial(a,g,f,s,h,seed):
    rng=Random(seed)
    def vector():
        return tuple(rng.randint(1,4) for _ in range(h))
    def dot(x,v):
        return sum(u*w for u,w in zip(x,v))
    def diff(B,y):
        return sum(Q(dot(y,t),dot(x,t)) for t in B)
    x,y,z=vector(),vector(),vector()
    U=[vector() for i in range(a-1)]
    weights=[3+i+rng.randrange(4) for i in range(a-1)]
    weights[0]=2
    O=prod(dot(x,t) for t in U)
    Phi=prod(dot(x,t)**d for t,d in zip(U,weights))
    w=dot(x,z)
    def lift(R):
        return (Q(w**(a-1),O)*(a*dot(R,z)-w*diff(U,R)),dot(R,z))
    X,Y=lift(x),lift(y)
    b=a+g
    D0=Q(Phi,O)*w**b
    D1=Q(Phi,O)*w**(b-1)*dot(y,z)
    first=Phi*averaged([X]*(g+1),1)
    second=Phi*averaged([Y]+[X]*g,1)
    assert first==(g+1)*D0
    assert second==b*D1-diff(U,y)*D0
    # First coefficient of the product at x+tau*y.
    poly=[t for t,d in zip(U,weights) for _ in range(d-1)]+[z]*b
    P,delta=1,0
    for t in poly:
        delta,P=delta*dot(x,t)+P*dot(y,t),P*dot(x,t)
    assert P==D0
    correction=sum((d-1)*dot(y,t)*(O//dot(x,t)) for t,d in zip(U,weights))
    assert O*delta-correction*D0==Phi*b*w**(b-1)*dot(y,z)
    # A raw test x^s times a product of random linear forms. Compute
    # its restriction using the permanent on the a labeled points.
    raw=[x]*s+[vector() for i in range(a-s)]
    def permanent(last):
        points=U+[last]
        dp={0:1}
        for R in raw:
            nxt={}
            for mask,value in dp.items():
                for i,t in enumerate(points):
                    if not mask>>i&1:
                        k=mask|(1<<i)
                        nxt[k]=nxt.get(k,0)+value*dot(R,t)
            dp=nxt
        return dp[(1<<a)-1]
    e=[tuple(int(i==j) for i in range(h)) for j in range(h)]
    R=tuple(permanent(t) for t in e)
    assert dot(R,z)==permanent(z)
    P=(prod(range(1,a+1))*prod(dot(F,z) for F in raw),dot(R,z))
    H=lift(R)
    r=g-f
    K=0
    ell=1
    cnt=0
    while ell<a-s+f:
        j=min(f,ell-1)
        tests=[Y]*j+[X]*(g-j)
        lhs=Phi*(averaged([P]+tests,1)-averaged([H]+tests,1))
        assert lhs==Phi*(P[0]-H[0])*dot(y,z)**j*w**(g-j)
        rem=Q(O*O*H[0],w**(a-1))
        assert rem.denominator==1
        assert Phi*O**(K+2)*H[0]*w**(g-j)==Phi*O**K*w**(b-ell)*rem*w**(ell-1-j)
        K+=2
        ell=a-s+j
        cnt+=1
    assert cnt==1+ceil(f,a-s-1) and b-ell==s+r
    return cnt


if __name__=="__main__":
    for args in [(4,3,0,1,2),(5,4,2,2,3),(6,5,3,4,4),
                 (7,6,6,2,4),(9,8,5,6,3),(10,9,8,8,5)]:
        print("a g f s letters",*args,"seeds 12 growth steps",
              sum(trial(*args,i) for i in range(12)),flush=True)
