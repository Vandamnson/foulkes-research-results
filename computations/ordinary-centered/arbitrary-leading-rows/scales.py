"""Check the two greedy cuts and the limiting one-continuous-axis equations."""
from itertools import combinations_with_replacement
from math import exp,expm1,fsum,log,log1p,pi,sqrt,prod
assert __debug__


def greedy(mu,size):
    ans=[]
    for u,v in zip(mu,mu[1:]+(0,)):
        r=min(u-v,size)
        ans.append(u-r)
        size-=r
    assert size==0
    return tuple(ans)


def cut():
    total=0
    boundary=0
    ties=0
    for length in range(2,6):
        for z in combinations_with_replacement(range(1,12),length):
            mu=z[::-1]
            m=mu[0]
            for n in range(m+1):
                h=m-n
                vals=tuple(max(y,min(x,h)) for x,y in zip(mu,mu[1:]+(0,)))
                assert greedy(mu,n)==vals
                assert sum(vals)==sum(mu)-n
                assert all(x>=v>=y for x,y,v in zip(mu,mu[1:]+(0,),vals))
                if h<=mu[1]:
                    assert vals[0]==mu[1]
                    boundary+=1
                assert all(v>=min(x,h) for x,v in zip(mu,vals))
                L=max([1.]+[prod(vals[:j])**(1/(j+1)) for j in range(1,len(vals)+1)])
                assert abs(prod(max(1,x/L) for x in vals)-L)<1.e-10
                assert all(z*m>=x*h for z,x in zip(vals,mu))
                total+=1
                ties+=int(len(set(mu))<length)
    print('Strip cuts and prefix formulas',total,'first capacity exhausted',boundary,'ties',ties)


def dilog(x):
    # Only 0 <= x <= 1. Reflect the series for fast summation.
    if x==1: return pi*pi/6
    if x>0.5: return pi*pi/6-log(x)*log1p(-x)-dilog(1-x)
    return fsum(x**k/(k*k) for k in range(1,62))


def test(xi):
    # lambda_2=a+1 and lambda_3 of order a. After the greedy cut
    # there is one continuous direction and one discrete mean V.
    # Solve G=V by eliminating the first price and summing over
    # the second lattice coordinate, independently of the l-series.
    def f(w):
        return fsum((1-j)*(-log(-expm1(-xi-j*w))) for j in range(401))
    low,high=0.1,8.
    assert f(low)<0<f(high)
    for _ in range(55):
        w=(low+high)*0.5
        if f(w)<0: low=w
        else: high=w
    assert abs(f(w))<1.e-10
    value=fsum(dilog(exp(-xi-w*j)) for j in range(401))
    w1=sqrt(value)
    V=fsum(-log(-expm1(-xi-w*j)) for j in range(401))/w1
    assert abs(V-fsum(-j*log(-expm1(-xi-w*j)) for j in range(401))/w1)<1.e-10
    cost=(fsum(dilog(exp(-w*j)) for j in range(401))-value)/w1
    assert cost>0 and V*w>cost
    print('xi %.6f, V %.8f, returned strip %.8f, pressure cost %.8f'%
          (xi,V,w*V,cost))


if __name__=='__main__':
    cut()
    for xi in (0.1,0.01,0.001,0.0001,0.00001):test(xi)

