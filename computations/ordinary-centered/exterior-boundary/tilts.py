"""Numerical diagnostics on the simplex and on highly unequal exponent scales."""
from math import comb,pi,sqrt,exp,expm1,log
import numpy as np
from scipy.optimize import root
from scipy.special import expit
assert __debug__


def simplex(d,m,delta):
    a=comb(m+d,d)
    s=round(delta*a)
    # Sum up to the true cap or a cutoff checked below by the geometric tail.
    end=min(a-1,int(m+150*sqrt(m*max(1,delta)))+12)
    k=np.arange(end+1,dtype=float)
    g=np.ones_like(k)
    for i in range(1,d): g*=((k+i)/i)
    def eq(z):
        t,u=z
        y=(k-m)*u/sqrt(m)-t
        e=g*np.where(k<=m,-expit(y),expit(-y))
        return np.array([np.sum(e)*sqrt(m)/a,np.sum((k-m)*e)/(d*s)-1])
    sol=root(eq,[0,pi/sqrt(6*delta)],tol=1e-11)
    assert np.linalg.norm(eq(sol.x))<1e-8
    t,u=sol.x
    assert u>0
    w=u/sqrt(m)
    tau=m*w+t
    if end<a-1:
        # Even after multiplying by k, the ratio of successive
        # omitted majorants is at most exp(-w)*(1+d/(end+1)).
        r=exp(-w)*(1+d/(end+1))
        assert r<1
        tail=(end+1)*comb(end+d,d-1)*exp(tau-w*(end+1))/(1-r)
        assert tail<1e-12
    G=(-expm1(-w))**(-d)
    print('d=%d m=%4d delta=%.1f t=%.5f 6delta*m*w^2/pi^2=%.5f G/asymptotic=%.5f'%
            (d,m,delta,t,6*delta*m*w*w/pi**2,G/(6*delta*m/pi**2)**(d/2)))


def skew(m):
    # Reference modes x+j*y <= m*j; move the first moment up by 2a.
    j=m**3
    a=(m+1)*(2+j*m)//2
    mx=sum((j*i)*(j*i+1)//2 for i in range(m+1))+2*a
    my=sum((j*i+1)*(m-i) for i in range(m+1))
    R=mx/a
    Ry=my/a
    n=m*j
    end=min(a-1,n+150*int(sqrt(n))+10)
    xx,yy=[],[]
    for y in range(end//j+1):
        x=np.arange(end-j*y+1,dtype=float)
        xx.append(x)
        yy.append(np.full_like(x,y))
    x=np.concatenate(xx)
    y=np.concatenate(yy)
    assert np.max(x+y)<a
    C=np.array([np.ones_like(x),(x+j*y-n)/sqrt(n),y/m])
    base=(x+j*y<=n)
    assert sum(base)==a and int(sum(x[base]))==mx-2*a and int(sum(y[base]))==my
    def stats(z):
        t=z[0]-z[1]*C[1]-z[2]*C[2]
        prob=expit(t)
        diff=np.where(base,-expit(-t),prob)
        means=np.sum(C*diff,axis=1)
        means[1]-=2*a/sqrt(n)
        cov=(C*(prob*expit(-t)))@C.T
        return means,cov
    def fn(z):
        v,A=stats(z)
        return v,A*np.array([1,-1,-1])
    sol=root(fn,[0,1,0],jac=True,tol=1e-10)
    means,cov=stats(sol.x)
    assert np.max(np.abs(means))<1e-5
    t,u,h=sol.x
    tau=t+sqrt(n)*u
    p=u/sqrt(n)
    q=p*j+h/m
    # Hold the whole cap fixed. Bound omitted moments up to degree two
    # by cap^2 times the number of modes times the largest omitted odds.
    if end<a-1:
        assert tau-min(p,q/j)*(end+1)+4*log(a)<-24
    assert 0<p<=q<tau
    L=max(abs(tau),p*R,q*Ry,1)
    change=np.array([[-t,u,h],[1,0,0],[0,0,m/Ry]])
    N=a/L
    sheared=change@cov@change.T/N
    lo,mid,hi=np.linalg.eigvalsh(sheared)
    assert lo>0
    print('skew m=%d a=%d tau=%.3f w1=%.5f w2=%.3f tau/sqrt(N)=%.3f spectrum=[%.3f,%.3f]'%
              (m,a,tau,p,q,tau/sqrt(N),lo,hi))


if __name__=='__main__':
    for d,delta in ((2,1),(3,0.5),(4,2)):
        for m in (16,64,256,1024,4096): simplex(d,m,delta)
    for m in (4,6,8,10,12):
        skew(m)
