"""Test the identity-permutation term with one intermediate upper letter."""
from fractions import Fraction as Q
from math import comb,log,exp
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve
from contour import H,mp
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'square-sum'))
from spike import coefficient
assert __debug__


def signed(n,d,m,x,tweak):
    # Coefficient after multiplication by (1-y)^3 (1-y/x) at X=(1,1,1,x).
    N=n-4
    t=m/(m+N)*exp(tweak/n)
    f=0.
    h=[]
    for j in range(d+1):
        f=x*f+comb(j+2,2)
        h.append(f)
    v=np.array(h[::-1])*t**np.arange(d+1)
    P=sum(v)
    v=v/P
    def poly(F,G):
        return fftconvolve(F,G)[:m+1]
    p=n
    y=np.array([1.])
    while p:
        if p%2: y=poly(y,v)
        p//=2
        if p: v=poly(v,v)
    cross=np.array([1.])
    for z in (1,1,1,x):
        cross=np.convolve(cross,[1,-t/z])
    c=y[m-4:m+1]@cross[::-1]
    return log(c)+n*log(P)-m*log(t)


def rational(n,d,m,x):
    # Give each positive monomial the common denominator of x^d.
    p,q=x.numerator,x.denominator
    h=[1]
    for k in range(1,d+1):
        h.append(p*h[-1]+comb(k+2,2)*q**k)
    v=[h[d-j]*q**j for j in range(d+1)]
    w=[1]
    for _ in range(n):
        w=[sum(v[j]*w[i-j] for j in range(max(0,i-len(w)+1),min(i,d)+1))
           for i in range(min(m,len(w)+d-1)+1)]
    return sum((-1)**i*comb(3,i)*(w[m-i]-w[m-i-1]/x) for i in range(4))/q**(n*d)


def trial(n):
    d=n
    A=round(n**.75)
    m=round(.25*n**1.5)
    x=Q(A,A+1)
    N=n-4
    mu=mp.mpf(m)/n
    D=n-mu
    X=[mp.mpf(1)]*3+[mp.mpf(A)/(A+1)]
    J=comb(N+m-1,m)
    def logh(t): return mp.log(H(X,t))
    a0=-mp.diff(logh,D)
    V=mp.diff(logh,D,2)
    base=n*logh(D)+mp.log(J)+mu*mp.log(X[-1])+4*mu*a0
    q=m/(m+N)
    k=np.arange(m+1)
    u=np.abs(k-float(mu))/n
    weights=np.exp(float(n*n*V/2)*np.minimum(u*u,u))
    v=(1-q)*q**k
    avg=coefficient(v*weights,N,m,fftconvolve)/coefficient(v,N,m,fftconvolve)
    first=signed(n,d,m,float(x),0.)
    second=signed(n,d,m,float(x),.8)
    assert abs(first-second)<1e-6,(first,second)
    if n<=48:
        exact=rational(n,d,m,x)
        assert abs(first-(log(exact.numerator)-log(exact.denominator)))<1e-9
    return m,A,exp(first-float(base))/avg,exp(first-float(base)+float(mu)*log(float(x)))/avg


def main():
    print('Identity term for X=(1,1,1,A/(A+1)), beta=(m)')
    print('    n      m      A    observed/predicted   dropping X^mu')
    for n in [12,24,48,96,192,384,768,1536]:
        print('%5d %6d  %5d          %10.6f       %10.6f'%(n,*trial(n)))


if __name__=='__main__':
    main()

