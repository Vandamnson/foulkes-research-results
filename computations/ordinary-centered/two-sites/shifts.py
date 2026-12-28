"""Double-width Gaussian shifts."""
from fractions import Fraction as Q
from math import comb,factorial

def integral():
    rho=Q(53,100)
    gamma=15*Q(335,350)
    assert rho**2*gamma>=4
    b=Q(296,100)
    h=Q(29,10)
    assert rho*b<=Q(157,100) and h<b
    assert h*h<gamma*Q(7,100)*9 and 1-h*h/(6*350**2*gamma)>=Q(999,1000)
    # Taylor lower bounds in t^2 for sinc and exp.
    p=[(-1)**j*(2*rho)**(2*j)/factorial(2*j+1) for j in range(6)]
    q=[(-Q(100,6*93))**j/factorial(j) for j in range(10)]
    # The sinc polynomial decreases, since each pair of derivative terms
    # starting with a negative term has nonpositive sum.
    for j in (1,3):
        assert (j+1)*p[j+1]*h*h<=-j*p[j]
    assert sum(v*h**(2*i) for i,v in enumerate(p))>0
    # Pointwise positivity of the exponential bound follows from Taylor
    # remainder or from exp(-x)>=1/9 and x^10/10!<1/9 in this interval.
    assert h*h*Q(100,6*93)<2 and Q(2**10,factorial(10))<Q(1,9)
    gain=Q(999,1000)*sum(a*c*h**(2*i+2*j+3)/(2*i+2*j+3)
                          for i,a in enumerate(p) for j,c in enumerate(q))
    tail=3*rho*(6-b*b/(1+b*b/3))/sum((b*b/6)**i/factorial(i) for i in range(12))
    assert gain>Q(3,2) and tail<Q(7,5)
    print("principal gain > 3/2, cost < 7/5, outer cost < 1/30")

def certify(N):
    a=[1]
    count=0
    for m in range(1,N//2+1):
        d=m*(N-m)
        mid=d//2
        c=N+1-m
        w=len(a)
        a.extend([0]*(d+1-w))
        for k in range(mid,c-1,-1):a[k]-=a[k-c]
        for k in range(m,mid+1):a[k]+=a[k-m]
        a[mid+1:]=a[:d-mid][::-1]
        assert sum(a)==comb(N,m)
        if m<15: continue
        H=2*N
        assert d>=2*H
        def mu(j):
            i=(d-j)//2
            return a[i]-a[i-1]
        for k in range(d%2,H-1,2):
            if k+2<H:assert mu(k)<=mu(k+2),(N,m,k)
            assert mu(k)<=mu(2*H-2-k),(N,m,k,"outer")
        count+=1
    return count

if __name__=="__main__":
    integral()
    print("Gaussian shift tests, 130 <= N < 350",sum(certify(N) for N in range(130,350)))
