"""Exact polynomial test for balanced deletion, including all smaller ranks."""
from pathlib import Path
from math import comb,prod
from fractions import Fraction as Q
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-flags'))
from check import pts,branch,ordered,dim,info
assert __debug__


@cache
def coefficients(x):
    if not x:
        return (1,)
    b=coefficients(x[1:])
    return (1,)+tuple((b[h] if h<len(b) else 0)+(x[0]+h-1)*b[h-1]
                       for h in range(1,len(x)+1))


def polynomial(x,z):
    return prod(z+p+len(x)-i-1 for i,p in enumerate(x))


@cache
def smaller(x,d):
    return [y for y in branch(x) if sum(y)==sum(x)-d]


@cache
def expectation(x,d,k):
    if len(x)==k:
        return tuple(Q(w) for w in coefficients(x))
    ans=[Q()]*(k+1)
    for y in smaller(x,d):
        mass=Q(ordered(y,d),ordered(x,d))
        for i,u in enumerate(expectation(y,d,k)):
            ans[i]+=mass*u
    return tuple(ans)


def run():
    labels=levels=tests=0
    mismatch=0
    for n in range(3,9):
        for d in range(1,min(6,29//n+1)):
            for x in pts(n*d,n*d,n):
                if x[-1]: continue
                labels+=1
                weights=[(y,ordered(y,d)) for y in smaller(x,d)]
                Z=ordered(x,d)
                for k in range(1,n):
                    c=expectation(x,d,k)
                    assert all(c[i]*comb(n,i)==coefficients(x)[i]*comb(k,i)
                               for i in range(k+1))
                    levels+=1
                # Evaluate at n distinct arguments. Both sides have degree n-1.
                for z in range(1,n+1):
                    m=sum(w*polynomial(y,z) for y,w in weights)
                    assert n*m==Z*(polynomial(x,z)-polynomial(x,z-1))
                    tests+=1
                v=info(x)[3]
                assert sum(w*info(y)[3] for y,w in weights)==Z*(1-Q(1,n*n))*v
                # Compare restricting only the first degree to fully balanced restriction.
                if any(dim(y)*Z!=w*sum(dim(vv) for vv,_ in weights) for y,w in weights):
                    mismatch+=1
    print('Balanced Capelli averages:',labels,'labels,',levels,'smaller ranks')
    print('Polynomial evaluations:',tests,'quadratic identities:',labels)
    print('Labels where the two conditional measures differ:',mismatch)


if __name__=='__main__':
    run()

