"""Finite alphabets, count weights, and boundary labels including p=a."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod
from pathlib import Path
import sys
from increments import lead,shape_data
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"polarized-quotient"))
from mixed import coefficient
from support import parts
assert __debug__

@cache
def remove(rho):
    return [tuple(x for x in v if x) for v in product(
        *(range(r,h+1) for h,r in zip(rho,rho[1:]+(0,))))]

def alphabets(a,b,c,q,m):
    e=int(c<b)
    U,V,W,x=q**a,q**b,q**(a+b-e),q**(c-1)
    L=[F(1)]
    for j in range(m):
        L.append(L[-1]*(1-U/q**j)*(1-V/q**j)/((1-W/q**j)*(1-x/q**j)))
        assert 0<L[-1]<=L[-2]
    weights=tests=0
    for J in range(m+1):
        for J0 in range(m+1):
            gap=max(0,J-J0)
            assert L[J0] <= L[J]*(1-q**(a-m))**(-2*gap)
            weights+=1
    for i in (1,2,3,5):
        u=int(i==1)
        @cache
        def hook(rho,s):
            value=q**((u-s)*sum(rho)+sum(j*r for j,r in enumerate(rho)))
            for j,r in enumerate(rho):
                for k in range(r):
                    h=r-k+sum(t>k for t in rho[j+1:])
                    w=c+1-i-u+k-j
                    assert q**w<F(1,2)
                    value*=(1-q**(w+s))/(1-q**h)
            return value
        @cache
        def branch(rho,s):
            if s==0:
                return hook(rho,0)
            return sum(q**((u-s)*(sum(rho)-sum(alpha)))*branch(alpha,s-1)
                       for alpha in remove(rho))
        for n in range(m+1):
            for rho in parts(n):
                for s in [1,2,4,12]:
                    assert hook(rho,s)==branch(rho,s)
                    assert hook(rho,s)<=q**(-2*s*n)*hook(rho,0)
                    tests+=1
    print((a,b,c),"q",q,"weights",weights,"branching sums",tests)

def full():
    hits=sharp=change=negative=0
    for a in range(2,7):
        p=a
        data=shape_data(p)
        for b in sorted({a+1, a+2, 2*a, 2*a+1}):
            bound=b+min(b,2*a)+1-2*p
            for nu,lst in data.items():
                if len(nu)>3: continue
                for B in range(nu[0], min(bound,(a*(b-1)-p)//2)+1):
                    tail=(B,)+nu
                    value=(coefficient(b,a,tail)-coefficient(a,b,tail)
                           -coefficient(b-1,a,tail)+coefficient(a,b-1,tail))
                    correction=(1+int(b==2*a))*int(B==bound and len(nu)==1)
                    assert value==lead(b,B,lst)-correction, (a,b,B,nu,value,correction)
                    assert B==bound or value>=0
                    hits+=1
                    sharp+=B==bound
                    change+=correction>0
                    negative+=value<0
    assert change
    print("p=a full Weyl extractions",hits,"at boundary",sharp,
          "nonzero corrections",change,"negative at boundary",negative)

if __name__=="__main__":
    for c,q in [(41,F(2,3)),(36,F(7,8)),(33,F(13,14))]:
        alphabets(32,41,c,q,8)
    full()
