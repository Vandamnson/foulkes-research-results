"""Exact multiplicities on small members of the transition family."""
from fractions import Fraction as Q
from math import log, isqrt, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'common-roots'))
from full import ordinary, trace
assert __debug__


def coefficient(n,f,B,nu):
    u=ordinary(n,f,nu)
    return u[B]-u[B-1]


def main():
    print("a  tau  second and lower lengths   S   T    T/S    product prediction")
    valid=0
    for a in (8,9,10):
        n=a+1
        B=int(a*a/log(a))
        for tau in (-.5,-.25,0.,.25):
            d=int(a*(log(log(a))+tau))
            r=isqrt(d-1)+1
            nu=(a//2,)+(r,)*(d//r)+((d%r,) if d%r else ())
            if a*n-B-sum(nu)<B:
                continue
            assert tuple(sorted(nu,reverse=True))==nu and len(nu)+2<=a
            s=coefficient(a,n,B,nu)
            t=coefficient(n,a,B,nu)
            assert t>=s>=0
            prediction=max(Q(1),Q(B,a*a)*prod(1+Q(j,a) for j in nu))
            print(a,tau,(B,)+nu,s,t,round(t/s,5) if s else "undefined",round(float(prediction),5))
            valid+=1
        trace.cache_clear()
    assert valid
    print("exact pairs",valid)


if __name__=="__main__":
    main()
