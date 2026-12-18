"""Test the summed hook estimate and the decomposition at equal tops."""
from functools import cache
from math import factorial,prod,isqrt
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'disjoint-cycles'))
from gas import shapes
from checks import children
assert __debug__


@cache
def hooks(lam):
    return tuple(x-j+sum(y>j for y in lam[i+1:])
                 for i,x in enumerate(lam) for j in range(x))


@cache
def den(lam,r):
    return prod(1-r**h for h in hooks(lam))


def path_bounds():
    tests=0
    for n in range(14):
        for lam in shapes(n):
            paths=Counter({lam:1})
            for l in range(n+1):
                for r in (Q(1,3),Q(3,4),Q(31,32)):
                    got=sum(count*den(lam,r)/den(z,r) for z,count in paths.items())
                    assert got*factorial(n-l)<=(1-r)**l*factorial(n)
                    tests+=1
                if l==n: assert paths[()]*prod(hooks(lam))==factorial(n)
                nxt=Counter()
                for z,v in paths.items():
                    for t in children(z): nxt[t]+=v
                paths=nxt
    print('Summed hook bounds',tests)


def coefficients(N,D,limit):
    # Include the binary Weyl factor by canceling one ground hook.
    mults=Counter(N)
    mults[1]+=1
    mults.subtract(D)
    val=[1]+[0]*limit
    for n,k in mults.items():
        if n>limit: continue
        for _ in range(-k):
            for i in range(n,limit+1): val[i]+=val[i-n]
        for _ in range(k):
            for i in range(limit,n-1,-1): val[i]-=val[i-n]
    return val


def lengths(f,R,h,j):
    # Three binary factors. Ground and positive singleton are columns.
    # The deficit label is a column, hence its binary factor is a row.
    N=list(range(f+2-R,f+2))+list(range(f+1-h,f+1))+list(range(f+2,f+2+j))
    D=list(range(1,R+1))+list(range(1,h+1))+list(range(1,j+1))
    return N,D


def copy(h,j,q):
    R=3*h
    a=R+h+j
    b=a+q
    Nt,Dt=lengths(a-1,R,h,j+q)
    Ns,Ds=lengths(b-1,R,h,j)
    assert sum(Nt)-sum(Dt)==sum(Ns)-sum(Ds)
    H=2*a
    assert 2*H<=sum(Nt)-sum(Dt)
    X=coefficients(Nt,Dt,H)
    Y=coefficients(Ns,Ds,H)
    B=coefficients(Ns,Dt,H)
    for i in range(H+1):
        assert X[i]>=0 and Y[i]>=0
        assert B[i]-Y[i]>=(Y[i-j-1] if i>j else 0)
        assert X[i]-Y[i]==(X[i]-B[i])+(B[i]-Y[i])
        if i<min(Nt+Ns): assert X[i]==B[i]
    i=max(a//2,j+1)
    assert X[i]>Y[i] and X[H]>Y[H] and B[H]>X[H]
    return H+1,(X[i]-Y[i])/X[i],abs(B[H]-X[H])/(B[H]-Y[H])


def run():
    path_bounds()
    tests=0
    for h in (12,32,80,160,320):
        j=isqrt(isqrt((4*h)**3))
        for q in (1,isqrt(h)):
            total,gain,cost=copy(h,j,q)
            tests+=total
            print('h %d, j %d, q %d, early relative gain %.6e, late numerator cost/gain %.6e'%
                  (h,j,q,gain,cost))
    print('Coefficient indices',tests)


if __name__=='__main__':
    run()

