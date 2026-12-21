"""Exact marked derivatives, a single-row nonlinear example, and its crossing factor."""
from fractions import Fraction as Q
from math import perm, prod, exp
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"absolute-rows"))
from classes import character, class_size, parts


def weighted_character(shape,rho,N):
    m=sum(shape)
    h=sum(rho)
    return sum(character(shape,tuple(sorted(t+rho,reverse=True)))*
               class_size(t)*Q(N**len(t),N**(m-h)) for t in parts(m-h,m-h))


def checks():
    special=derivatives=roots=0
    for m in range(1,9):
        for shape in parts(m,m):
            dim=character(shape,(1,)*m)
            for N in (11,31,105):
                val=weighted_character(shape,(),N)/dim
                contents=[j-i for i,r in enumerate(shape) for j in range(r)]
                assert val==prod(1+Q(x,N) for x in contents)
                special+=1
                # Derivative of log F with respect to log N.
                lhs=-sum(Q(c,N+c) for c in contents)
                rhs=sum(Q((1-l)*perm(m,l),l*N**(l-1))*
                        weighted_character(shape,(l,),N)
                        for l in range(2,m+1))
                assert lhs==rhs/(dim*val)
                derivatives+=1
                for i,h in enumerate(shape):
                    if i+1<m and i+1<len(shape) and h==shape[i+1]:
                        continue
                    smaller=shape[:i]+((h-1,) if h>1 else ())+shape[i+1:]
                    small=weighted_character(smaller,(),N)/character(smaller,(1,)*(m-1))
                    assert small/val==Q(N,N+h-1-i)
                    roots+=1
    print("Hook specializations, derivatives by marking cycles, deletion ratios",
          special,derivatives,roots)


def nonlinear():
    # B/a = p3/a^3 + p2^2/a^4 on one row of size a/5.
    # Collapsing power sums on that type gives an exponential in t^3 and t^4.
    x=0.2
    lo,hi=0.,x
    for _ in range(65):
        r=(lo+hi)*0.5
        if r+3*r**3+4*r**4<x:
            lo=r
        else:
            hi=r
    R=(lo+hi)*0.5
    print("One-row limit R %.10f"%R)
    print("m   inverse deletion   normalized marked 2,2   crossing")
    X=0.6
    for m in (12,25,50,100,200,400,800,1600,3200):
        a=5*m
        # Evaluate F_j/F_(j-1) recursively to avoid overflow.
        inc=[1.]
        for j in range(1,m+1):
            inc.append(1+sum(l*perm(j-1,l-1)/a**(l-1)/prod(inc[j-l+1:j])
                             for l in (3,4) if j>=l))
        h=1/inc[m]
        marked=perm(m,4)/a**4/prod(inc[-4:])
        # e^(-x/X) times exp(-sum_{l>=2} (v/X)^l/l).
        cross=1.
        factor=1.
        for j in range(1,min(m,80)+1):
            factor*=(m-j+1)/(a*X*inc[m-j+1]*j)
            cross+=(1-j)*factor
        cross*=exp(-x/X)
        print(m,"%.10f %.10f %.10f"%(h,marked,cross))
    assert abs(x*h-R)<2e-5
    assert abs(marked-R**4)<1e-5
    assert abs(cross-exp((R-x)/X)*(1-R/X))<1e-4
    print("Limits %.10f %.10f %.10f"%(R/x,R**4,exp((R-x)/X)*(1-R/X)))


if __name__=="__main__":
    checks()
    nonlinear()
