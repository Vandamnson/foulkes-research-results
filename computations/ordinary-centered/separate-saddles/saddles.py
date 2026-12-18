"""Finite critical points with and without the exact central log.
The lower partition is empty or a full column, so its stabilizer type is
trivial or sign. The displayed ratios omit the bounded analytic amplitude.
"""
from math import log
from pathlib import Path
import sys
from mpmath import mp
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'signed-integral'))
from endpoints import rank3
assert __debug__


def H(x,y,D):
    assert x!=y and x!=1 and y!=1
    return (1/((1-x)*(1-y))+
            (x**(D+2)/(x-1)-y**(D+2)/(y-1))/(x-y))


def central(n,d,x,y,sign):
    ps=[H(x**l,y**l,d) for l in range(1,n+1)]
    terms=[mp.mpf(1)]
    for j in range(1,n+1):
        terms.append(mp.fsum(sign**(i-1)*terms[j-i]*ps[i-1] for i in range(1,j+1))/j)
    assert terms[-1]>0
    return mp.log(mp.factorial(n)*terms[-1]/ps[0]**n)


def solve(fun,start,h):
    u,v=start
    for i in range(18):
        z=fun(u,v)
        x1,x2=fun(u+h,v),fun(u-h,v)
        y1,y2=fun(u,v+h),fun(u,v-h)
        p,q=(x1-x2)/(2*h),(y1-y2)/(2*h)
        a,c=(x1+x2-2*z)/h**2,(y1+y2-2*z)/h**2
        b=(fun(u+h,v+h)-fun(u+h,v-h)-fun(u-h,v+h)+fun(u-h,v-h))/(4*h*h)
        det=a*c-b*b
        assert a>0 and det>0,(u,v,a,c,b)
        if max(abs(p),abs(q))<mp.mpf('1e-16'): return u,v,z,det
        du,dv=(b*q-c*p)/det,(b*p-a*q)/det
        while u+du>=0 or v+dv>=u+du or fun(u+du,v+dv)>z:
            du/=2
            dv/=2
            assert abs(du)+abs(dv)>mp.mpf('1e-28')
        u+=du
        v+=dv
    raise AssertionError('no convergence')


def trial(n,k,t,exact,h):
    d=n+1
    N=n-3
    mu=mp.mpf(k*N)/n
    D=d-mu
    def f(u,v):
        return n*mp.log(H(mp.exp(u),mp.exp(v),D))-(t+1-mu)*u-(t-mu)*v
    def full(u,v):
        return f(u,v)+central(N,d-k,mp.exp(u),mp.exp(v),(-1)**k)
    z0=tuple(-mp.log1p(n/(t+i-mu)) for i in (1,0))
    p,q,_,_=solve(f,z0,h)
    u,v,g,det=solve(full,(p,q),h)
    x,y=mp.exp(u),mp.exp(v)
    scale=mp.exp(g)/mp.factorial(n)*(1-x)*(1-y)*(x-y)/(2*mp.pi*mp.sqrt(det))
    assert scale>0 and full(p,q)>=g
    return [float(v-q),float(g-f(u,v)),float(full(p,q)-g),float(exact/scale)]


if __name__=='__main__':
    print('b=a+1, lambda=(ab-2t-k(a-3),t,t,k^(a-3))')
    print(' a  k   t    log X3 shift    exact log Y    loss at new minimum   S / scale')
    for n in (10,14,18,22,26):
        t=round(.25*n**1.5*log(n))
        for k in (0,1):
            top=(n*(n+1-k)-2*(t-k),t-k,t-k)
            exact=rank3(n,n,k,top)
            assert exact>0
            with mp.workdps(65):
                x=trial(n,k,t,exact,mp.mpf('1e-12'))
            with mp.workdps(80):
                y=trial(n,k,t,exact,mp.mpf('1e-15'))
            assert max(abs(a-b) for a,b in zip(x,y))<1e-12
            print('%2d %2d %3d    %12.7f   %12.7f   %17.9f   %11.6f'%(n,k,t,*x),flush=True)
