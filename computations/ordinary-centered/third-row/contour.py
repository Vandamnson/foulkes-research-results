"""Numerical residue tests for the finite sum in the fixed-site variable."""
from cmath import exp,log
from math import pi,prod,factorial,fsum
from collections import Counter
assert __debug__


def total(a):
    a=list(a)
    return complex(fsum(x.real for x in a),fsum(x.imag for x in a))


def logfac(z):
    # Stirling on a right half-plane. The smallest real argument here exceeds 14.
    return (z+.5)*log(z)-z+.5*log(2*pi)+1/(12*z)-1/(360*z**3)+1/(1260*z**5)-1/(1680*z**7)+1/(1188*z**9)-691/(360360*z**11)


def edge(f,a,b,n):
    step=(b-a)/n
    return step/3*total((1 if j in (0,n) else 4 if j%2 else 2)*f(a+j*step)
                        for j in range(n+1))


def model(shape,psi,cap,short):
    c=32
    data=[j-i for i,row in enumerate(shape) for j in range(row)]
    radius=exp(log(c)-sum(1/(c+r) for r in data))
    lo,hi=(c-3,c+2) if short else (c-14,c+16)
    y=.55+.34*abs(psi)
    sign=1 if psi>0 else -1

    def real_base(t):
        return radius**(t-c)*prod((t+r)/(c+r) for r in data)*factorial(c)/factorial(t)

    def extra(t):
        a=exp((.2+.05j)*exp(2j*psi)*c/t+.01*exp(3j*psi)*(t/c)**2)
        return a*(1-(1+.001j)**t if cap else 1)

    def f(t):
        a=exp((t-c)*log(radius)+sum(log((t+r)/(c+r)) for r in data)+logfac(c)-logfac(t))
        kernel=sign/(exp(sign*2j*pi*t)-1)
        return kernel*a*extra(t)*exp(1j*t*psi)

    answer=total(real_base(t)*extra(t)*exp(1j*t*psi) for t in range(lo,hi+1))
    mass=sum(abs(real_base(t)*extra(t)) for t in range(lo,hi+1))
    A=lo-.5-1j*y
    B=hi+.5-1j*y
    C=B.conjugate()
    D=A.conjugate()
    horiz=edge(f,A,B,640)+edge(f,C,D,640)
    vert=edge(f,B,C,160)+edge(f,D,A,160)
    err=abs(answer-horiz-vert)/mass
    assert err<1.e-7,(shape,psi,cap,short,err)
    return abs(answer-horiz)>1.e-5*mass,abs(answer)<1.e-4*mass,err


if __name__=="__main__":
    tally=Counter()
    largest=0
    for shape in ((8,)*4,(7,6,6,5,4,2,1)):
        for psi in (-pi,-2.1,-.4,.4,2.1,pi):
            for cap in (False,True):
                for short in (False,True):
                    v,w,e=model(shape,psi,cap,short)
                    tally["rectangles"]+=1
                    tally["vertical edges above tolerance"]+=int(v)
                    tally["strong cancellation"]+=int(w)
                    largest=max(largest,e)
    for key in sorted(tally):
        print(key,tally[key])
    print("errors relative to sum of moduli below 1e-7",largest<1.e-7)
    assert min(tally.values())>0
