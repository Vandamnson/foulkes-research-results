"""Finite hooks and the quotient of paired binary characters in the intermediate range."""
from pathlib import Path
import sys,cmath
from math import exp,expm1,pi,log,log1p,fsum,sqrt,prod
from fractions import Fraction
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'growing-odd'))
from single import product_lengths
from exact import lengths,schur,multiply
assert __debug__


def logpart(h,w):
    return cmath.log(1-cmath.exp(-h*w))


def quotient(a,q,j,large,w):
    r=len(large)
    # Compute -log of the normalized ratio two ways. The small and
    # large factors have cancelling total shifts of the highest weight.
    def step(x):
        return logpart(x+1,w)-logpart(x,w)
    z=sum(step(j+i+b)-step(h+i) for i in range(q)
          for b,h in enumerate(large,1))
    def Z(m):
        return cmath.sinh(m*w/2)/cmath.sinh(w/2)
    ratio=prod(Z(j+i)/Z(j+r+i) for i in range(1,q+1))*prod(Z(h+q)/Z(h) for h in large)
    assert abs(cmath.exp(-z)-ratio)<1e-9*max(1,abs(ratio))
    return z


def grid():
    cases=0
    for r in (1,2,4,11):
        for q in (1,2,5,9):
            for j in (0,1,2,9,17,43):
                D=2*r+2*j+q
                a=5*D
                large=[a-1-(i%5) for i in range(r)]
                delta=1-prod(Fraction(j+i,j+r+i) for i in range(1,q+1))
                for scale in (0.5,1,3,7,12):
                    s=scale/D
                    x=quotient(a,q,j,large,s)
                    assert abs(x.imag)<1e-10
                    gap=-expm1(-x.real)
                    assert 0.5*exp(-scale)*float(delta)<=gap<=float(delta)+1e-12
                    for u in (0.5,1,2):
                        quotient(a,q,j,large,s+1j*s*u/D**0.4)
                    cases+=4
    print('Paired character quotient evaluations',cases,'real gap bounds',cases//4)


def fixed(N,H,J):
    # Exact coefficient after the Weyl difference, in descending degree.
    v=schur(N,H,J)
    return v[J]-v[J-1]


def saddle(N,H,J):
    def count(t):
        return fsum(x/expm1(t*x) for x in H)-fsum(x/expm1(t*x) for x in N)
    lo,hi=0.,len(H)/J
    for _ in range(65):
        s=(lo+hi)/2
        if count(s)>J:
            lo=s
        else:
            hi=s
    def var(h):
        return h*h*exp(-s*h)/expm1(-s*h)**2
    def part(h):
        return log(-expm1(-s*h))
    V=fsum(map(var,H))-fsum(map(var,N))
    assert abs(count(s)-J)<1e-6 and V>0
    size=s*J+fsum(map(part,N))-fsum(map(part,H))
    return s,V,size


def examples():
    print('Single extra box, a=floor(D sqrt(log(D+2))). Exact values divided by predictions.')
    print('D   a     J     sD     Gamma/Delta  leading/formula   total/leading')
    # The parameters grow beyond the old D log(D+2) condition in the limit.
    for n,q in ((8,1),(16,1),(32,1),(64,1),(12,5),(24,9),(48,17)):
        D=2*n+q
        a=int(D*sqrt(log(D+2)))
        Nt,Ht=lengths(a-1,n,(1,),(1,)*(n+q-1))
        Ns,Hs=lengths(a+q-1,n+q,(1,),(1,)*(n-1))
        Ng,Hg=product_lengths(a,q,n)
        assert sum(Nt)-sum(Ht)==sum(Ns)-sum(Hs)==sum(Ng)-sum(Hg)+2*n
        for J in (D*D//8,D*D//3):
            leading=fixed(Nt,Ht,J)-fixed(Ns,Hs,J)
            actual=fixed(Ng,Hg,J-n)
            assert actual>0 and leading>0 and J>=a/2
            s,V,size=saddle(Nt,Ht,J)
            gap=-expm1(-quotient(a,q,n-1,[a-1],s).real)
            ratio=exp(log(leading)-size-log(s*gap)+log(2*pi*V)/2)
            print('%3d %3d %5d %7.3f %10.5f %14.5f %16.7f'%
                 (D,a,J,D*s,gap*(n+q)/q,ratio,actual/leading))


def integral_law():
    print('Reciprocal series. Scaled mass at the integer mean.')
    print('D   J  tilt*D    mass*sqrt(2pi V)')
    for n in (8,16,32,64,128):
        q=1
        D=2*n+q
        J=max(D, int((D/log(D))**2))
        # Last step for p=q=1 and l=n-1. Remove 1 twice from (2).
        H=[1]+list(range(1,n+1))+list(range(1,n+2))
        H.remove(1)
        H.remove(1)
        N=J-n
        assert len(H)==D-1
        count=schur([sum(H)],H,N,True)[N]
        s,V,size=saddle([],H,N)
        value=exp(log(count)-size+log(2*pi*V)/2)
        print('%3d %4d %8.3f %12.6f'%(D,J,s*D,value))
        assert 0.7<value<1.3


if __name__=='__main__':
    grid()
    examples()
    integral_law()
