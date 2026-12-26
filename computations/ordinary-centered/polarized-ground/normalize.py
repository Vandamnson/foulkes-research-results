"""Orbit equations, common core powers and covariance over the rationals."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import prod, factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"unequal-rows"))
from injection import project, action, sample
assert __debug__


def dot(U,T):
    return sum(a*b for a,b in zip(U,T))


def normalize(g,d):
    I,omega,S,T=project(g,d)
    R=sum(v*g(m,1,1) for m,v in omega.items())
    u=tuple(-a for a in S)
    t=tuple(-a for a in T)
    K=R-2*dot(S,T)
    h=action(g,u,t,-K)
    I1,omega1,S1,T1=project(h,d)
    assert (I,omega)==(I1,omega1)
    assert not any(S1+T1)
    assert sum(v*h(m,1,1) for m,v in omega.items())==0
    # Changing the order changes the central parameter.
    zero=(0,)*d
    rev=action(action(g,zero,t),u,zero,-R+dot(S,T))
    wrong=action(g,u,t,-R+dot(S,T))
    if dot(S,T):
        assert sum(v*wrong(m,1,1) for m,v in omega.items())!=0
    for m in omega:
        assert rev(m,1,1)==h(m,1,1)
        assert rev(m,2,2)==h(m,2,2)
    return I,omega,h


def mul(left,right):
    out=Counter()
    for a,x in left.items():
        for b,y in right.items():
            out[tuple(i+j for i,j in zip(a,b))]+=x*y
    return out


@cache
def multi(r,d):
    if d==1: return ((r,),)
    return tuple((a,)+b for a in range(r+1) for b in multi(r-a,d-1))


def divided(m):
    return Q(factorial(sum(m)),prod(factorial(k) for k in m))


def value(g,d,row,e):
    I,om,h=normalize(g,d)
    powers={(0,)*d:1}
    for i in range(len(row)+1):
        powers=mul(powers,om)
    modes={(0,)*d:1}
    for s,t in row:
        modes=mul(modes,{m:divided(m)*h(m,s,t) for m in multi(d+t-s,d)})
    # Auxiliary power evaluated at the last coordinate.
    modes=mul(modes,{(0,)*(d-1)+(e,):1})
    assert all(sum(m)==d*(len(row)+1) for m in modes)
    K=len(row)+1+sum(s+t for s,t in row)
    return I**K*sum(val*modes[m]/divided(m) for m,val in powers.items())


def trial():
    count=0
    for d in (2,3):
        m=d+d%2
        a=tuple(range(1,d+1))
        r=tuple(1-2*i for i in range(d))
        zero=(0,)*d
        for seed in (51,52):
            g=sample(seed,d)
            rows=[(((0,d),),0),(((2,1),(1,d+2)),0),(((2,1),(1,2)),d)]
            for row,e in rows:
                K=1+len(row)+sum(s+t for s,t in row)
                v=value(g,d,row,e)
                assert v
                for args in [(a,zero,0),(zero,r,0),(a,r,-2),(zero,zero,1)]:
                    assert value(action(g,*args),d,row,e)==v
                    count+=1
                assert value(action(g,zero,zero,0,True),d,row,e)==v
                assert value(lambda M,s,t:3*g(M,s,t),d,row,e)==3**(m*K-1)*v
                def diag(M,s,t):
                    return g(M,s,t)*2**M[0]
                assert value(diag,d,row,e)==2**(m*K)*v
                count+=3
        print("dimension",d,"two points, three lists, four orbit changes and three scalings or shears")
    print(count,"rational invariance and covariance tests")


if __name__=="__main__":
    trial()
