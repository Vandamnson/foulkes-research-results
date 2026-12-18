"""Exact check of the first two radial identities on every level by clearing denominators."""
from collections import defaultdict
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-flags'))
from check import pts,dim,branch,info
from fractions import Fraction as Q
assert __debug__


def shift(p,a,b):
    out=[0]*(len(p)+1)
    for i,y in enumerate(p):
        out[i]+=a*y
        out[i+1]+=b*y
    return out


def test(x):
    n=len(x)
    mean,_,_,v=info(x)
    c=(n*n-1)*v
    H=defaultdict(lambda:[Q(),Q(),Q()])
    for y in branch(x):
        s=sum(x)-sum(y)
        t=s-mean
        B=n*(n-2)*info(y)[3]+t*t/(n-1)
        for k in range(3):
            H[s][k]+=dim(y)*(c-B)**k
    lhs=defaultdict(Q)
    rhs=defaultdict(Q)
    for s,(p,d,e) in H.items():
        t=s-mean
        # Multiply the first identity by q-1 and the second by (q-1)^3.
        for j,a in enumerate([-1,1]):
            lhs[s+j]+=a*(d-p*t*t)-p*n*t
        for i in range(4):
            a=[-1,3,-3,1][i]                      # (q-1)^3
            b=[1,-1,-1,1][i]                      # (q+1)(q-1)^2
            u=[-1,-1,1,1][i]                      # (q+1)^2(q-1)
            hprime=[0,2,-2,0][i]                  # -2q(q-1)
            hhp=[0,-2,-2,0][i]                    # -2q(q+1)
            rhs[s+i]+=a*e-p*(a*t**4+2*n*b*t**3+(n*n*u+2*n*hprime)*t*t
                                 +2*n*n*hhp*t-2*c*hprime)
    assert not any(lhs.values()),(x,lhs)
    assert not any(rhs.values()),(x,rhs)
    return len(H)


if __name__=='__main__':
    count=levels=0
    for n in range(3,9):
        for N in range(18):
            for x in pts(N,N,n):
                levels+=test(x)
                count+=1
    print('First and second radial identities:',count,'rows,',levels,'weight levels')

