"""One large lower row at X=1, with an independently computed truncated quadratic weight."""
from pathlib import Path
import sys
import numpy as np
from scipy.signal import fftconvolve
from math import comb,log,exp,sqrt
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'virtual-tails'))
from edge import row
assert __debug__


def coefficient(p,n,m,conv):
    y=np.array([1.])
    while n:
        if n%2:
            y=conv(y,p)[:m+1]
        n//=2
        if n: p=conv(p,p)[:m+1]
    return y[m]


def diagnostic(n,m):
    N=n-3
    d=n
    mu=Q(m,n)
    D=d-mu
    H=(D+1)*(D+2)/2
    a0=-1/(D+1)-1/(D+2)
    V=-1/(D+1)**2-1/(D+2)**2
    J=comb(N+m-1,m)
    # The exact ordinary identity-permutation term at equal letters.
    actual=float(Q(row(n,d,m,-1,False),J)/H**n)
    q=m/(N+m)
    k=np.arange(m+1)
    u=np.abs(k-float(mu))/float(D)
    weight=np.exp(float(D**2*V/2)*np.minimum(u*u,u))
    plain=(1-q)*q**k
    base=coefficient(plain,N,m,fftconvolve)
    assert abs(log(base)-(log(J)+m*log(q)+N*log(1-q)))<1e-9
    avg=coefficient(plain*weight,N,m,fftconvolve)/base
    if m<2000:
        alt=coefficient(plain*weight,N,m,np.convolve)
        assert abs(alt/avg/base-1)<1e-9
    assert 0<avg<=1+1e-9
    pred=exp(float(a0*3*mu))*avg
    return actual,pred,actual/pred


def main():
    print('One-row test, identity permutation only, m = round(.4 n^1.5 sqrt(log n))')
    print('    n        m     exact/base     formula/base      ratio')
    for n in (16,32,64,128,256,512,1024):
        m=round(.4*n**1.5*sqrt(log(n)))
        print('%5d  %7d   %12.7f     %12.7f   %10.6f'%(n,m,*diagnostic(n,m)))


if __name__=='__main__':
    main()

