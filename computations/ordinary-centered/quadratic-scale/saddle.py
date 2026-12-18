"""Numerical homogeneous saddles with exact multiplicities and section checks."""
from math import log,exp,expm1,log1p,prod,fsum,comb,pi
from functools import cache
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(base/'binary-asymptotics'),str(base/'growing-height')]
from choice import lin
from coefficients import weyl_table
assert __debug__


@cache
def monomials(a,t):
    if t==1:return ((a,),)
    return tuple((i,)+z for i in range(a+1) for z in monomials(a-i,t-1))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def det(A):
    if not A:return 1
    return sum((-1)**i*v*det([r[:i]+r[i+1:] for r in A[1:]])
               for i,v in enumerate(A[0]))


def cov(vectors,variances):
    t=len(vectors[0])
    return [[fsum(w*g[i]*g[j] for w,g in zip(variances,vectors))
             for j in range(t)] for i in range(t)]


def saddle(a,lam):
    t=len(lam)
    count=sum(lam)//a
    target=[v+t-i-1 for i,v in enumerate(lam)]
    modes=monomials(a,t)
    # All homogeneous prices are free. The first one encodes the count.
    p=[log1p(comb(a+t-1,t-1)/count)/a]*t
    for _ in range(55):
        occ=[1/expm1(dot(p,h)) for h in modes]
        means=[fsum(m*h[i] for h,m in zip(modes,occ)) for i in range(t)]
        err=[q-v for q,v in zip(means,target)]
        if max(abs(i) for i in err)<1.e-8:break
        H=cov(modes,[m*(1+m) for m in occ])
        d=lin(H,err)
        scale=min([1.]+[-.75*x/y for x,y in zip(p,d) if y<0])
        p=[x+scale*y for x,y in zip(p,d)]
    else:raise AssertionError((a,lam,p,err))
    assert abs(fsum(occ)-sum(target)/a)<1.e-8
    w=[v-p[0] for v in p]
    assert all(x<y for x,y in zip(w,w[1:]))
    t0=a*p[0]
    root=det(cov([(1,)+v[1:] for v in modes],[m*(1+m) for m in occ]))
    assert root>0
    # Compare every initial cluster with the zero-fixed chart.
    for k in range(1,t+1):
        alt=[(1,)+tuple(v[i]-v[0] if i<k else v[i] for i in range(1,t))
             for v in modes]
        value=det(cov(alt,[m*(1+m) for m in occ]))
        assert abs(value/(k*k*root)-1)<1e-7
    if lam[-1]==1:
        # The last exponent is one. Keep its contour fixed in the
        # leading Hessian, and compute the short linear coefficient.
        root=det(cov([(1,)+v[1:-1] for v in modes],[m*(1+m) for m in occ]))
    return t0,w,root


def pressure(f,t0,w):
    return fsum(-log1p(-exp(-t0-dot(w,h))) for h in monomials(f,len(w)))


def check():
    print('a b lower rows    S T    S/T    estimate S/T    estimate T / T')
    N=0
    for a in (8,12,16,24,32):
        b=a+1
        tails=[(a//2,),(a//2-1,1)]
        for (nu,X),(nu2,Y) in zip(weyl_table(a,b,tails),weyl_table(b,a,tails)):
            m=(a*b-sum(nu))//2
            offset=m+a//2
            s,t=X[offset]-X[offset-1],Y[offset]-Y[offset-1]
            assert s<t and t>0 and nu==nu2
            lam=(m,m)+nu
            t0,w,hdet=saddle(a,lam)
            f=pressure(a,t0,w)
            pred=exp(-t0+pressure(b,t0,w)-f)
            ell=[u+len(w)-1-i for i,u in enumerate(lam)]
            amplitude=1.
            if nu[-1]==1:
                w=w[:-1]
                ell=ell[:-1]
                f=pressure(a,t0,w)
                linear=fsum(exp(-t0-dot(w,h)) for h in monomials(a-1,len(w)))
                amplitude=prod(exp(-x) for x in w)*(linear-fsum(exp(x) for x in w))
                assert amplitude>0.
            delta=amplitude*prod(exp(-u)-exp(-v) for i,u in enumerate(w) for v in w[i+1:])
            gt=exp(dot(ell,w)+t0*b+f+log(delta)-.5*log(hdet)-.5*len(w)*log(2*pi)-log(t))
            print(a,b,(m,)+nu,s,t,'%.6f %.6f %.6f'%(s/t,pred,gt),flush=True)
            N+=len(lam)
    for a,t,r in [(6,3,8),(8,4,8),(10,5,8),(12,5,9)]:
        saddle(a,(r*a,)*t)
        N+=t
    print('Section determinant checks',N)


if __name__=='__main__':check()

