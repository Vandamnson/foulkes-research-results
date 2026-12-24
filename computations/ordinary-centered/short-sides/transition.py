"""Numerical model using s=v, the leading fixed-site equation and the scalar count."""
from math import exp,expm1,log,fsum
assert __debug__


def compute(n,c):
    # Retain the whole scalar sum of lengths >= 2. Suppress all the marked logs
    # and the bounded subtraction in the real count equation.
    R=log(n)**2
    X=n/R
    m=c*log(R)

    def solve_v(w):
        lo,hi=0.,2.
        for _ in range(65):
            mid=(lo+hi)/2
            if log(R)+2*log(mid)-m/mid>w:
                hi=mid
            else:
                lo=mid
        return (lo+hi)/2

    def mean(w,v):
        step=v/X
        return fsum(exp(2*(w-i*step))/(-expm1(w-i*step)) for i in range(n))

    lo,hi=-2*m-2,0.
    for _ in range(67):
        w=(lo+hi)/2
        v=solve_v(w)
        if n*v+mean(w,v)>n:
            hi=w
        else:
            lo=w
    w=(lo+hi)/2
    v=solve_v(w)
    t=mean(w,v)
    assert abs(v+t/n-1)<1.e-8 and 0<v<=1.00000001
    assert abs(w-log(R)-2*log(v)+m/v)<1.e-8
    def variance(b):
        z=exp(b)
        d=-expm1(b)
        return z*z*(2-z)/(d*d)
    V=fsum(variance(w-i*v/X) for i in range(n))
    return v,t/n,w/log(R),X*(-expm1(w)),V*m/n


if __name__=="__main__":
    above=below=0
    print("c log2(N) v count/N log(z)/log(R) X(1-z) V/(N/m)")
    for c in (.25,.5,.9,1.,1.1,1.5,3.):
        for t in (8,11,14,16):
            values=compute(2**t,c)
            print(c,t,*("%.6g"%x for x in values))
            above+=values[-1]>=1
            below+=values[-1]<1
    print("V at or above N/m",above,"below",below)
    assert min(above,below)>0
    print("tau log2(N) model ratio limiting prediction ratio/prediction")
    for tau in (-1.,0.,.5,1.,2.):
        for t in (8,12,16):
            R=log(2**t)**2
            v,f,w,_,_=compute(2**t,1+tau/log(R))
            z=exp(w*log(R))
            model=1+exp(-v*f*R-z)/z
            prediction=max(1,exp(tau))
            print(tau,t,*("%.7g"%v for v in (model,prediction,model/prediction)))
