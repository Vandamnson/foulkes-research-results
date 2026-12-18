"""Check the single extra box formula and the large-index relative laws."""
from exact import *
from math import exp,expm1,log,pi,sqrt,fsum


def product_lengths(a,q,n):
    b=a+q
    assert 1<=n<=a-2
    return ([q]+list(range(a-n-1,b+n+1)),
            [1,a,b]+list(range(1,n+1))+list(range(1,q+n+1)))


def alternating(a,q,n,end):
    # Independent calculation, summing all four types with i_Y=t.
    out=[0]*(end+1)
    for target in (False,True):
        f=(a if target else a+q)-1
        h=n if target else n+q
        u=n+q-1 if target else n-1
        size=product_lengths(a,q,n)
        maxgap=sum(size[0])-sum(size[1])
        origin=maxgap+2*n
        for t in range(u+1):
            for x,y,z,sg in ((0,0,f,1),(1,1,f+1,1),(1,0,2,-1),(2,1,1,-1)):
                i,j=h-t-x,u-t-y
                if min(i,j)<0:
                    continue
                N,H=lengths(f,i,(),(1,)*j)
                N.extend((z,t+1))
                H.extend((1,1))
                M=sum(N)-sum(H)
                assert M<=origin and (origin-M)%2==0
                shift=(origin-M)//2
                if shift<=end:
                    poly=schur(N,H,end-shift)
                    sign=(1 if target else -1)*sg*(-1)**t
                    for b,v in enumerate(poly):
                        out[b+shift]+=v*sign
    return out


def exact_product():
    comparisons=scalar=adj=groups=points=0
    for a in range(3,19):
        for q in range(1,10):
            for n in range(1,a-1):
                N,H=product_lengths(a,q,n)
                v=schur(N,H)
                M=len(v)-1
                groups+=1
                assert len(N)==len(H)
                assert all(v[j]>=v[j-1] for j in range(1,M//2+1))
                points+=M//2+1
                if a<=11 or (a in (12,15,18) and n in (1,a//2,a-2)):
                    parts=alternating(a,q,n,M+2*n)
                    assert parts==[0]*n+v+[0]*n
                    scalar+=len(parts)
                if q==1:
                    N1=list(range(a+2,a+2+n))+list(range(a-n-1,a))
                    H1=list(range(1,n+1))+list(range(1,n+2))
                    assert v==schur(N1,H1)
                    adj+=1
                if n+q<=5 and a<=12:
                    S=character(a,a+q-1,(1,),(1,)*(n-1))
                    T=character(a+q,a-1,(1,),(1,)*(n+q-1))
                    for k in S:
                        j=(M-k)//2
                        assert T[k]-S[k]==(v[j]-(v[j-1] if j else 0) if j>=0 else 0)
                        comparisons+=1
                    raw.cache_clear()
                    colored.cache_clear()
    print('Product groups',groups,'nonnegative multiplicities',points,
          'adjacent factorizations',adj)
    print('Alternating sum coefficients',scalar,'Newton gap comparisons',comparisons)


def cumulants(N,H,s):
    if s==0:
        return (log(prod(N))-log(prod(H)),0.0,
                (sum(x*x for x in N)-sum(x*x for x in H))/12.0)
    def logpart(x):
        return x*s/2+log(-expm1(-s*x))
    def mean(x):
        return x/2+x/expm1(s*x)
    def negvar(x):
        return -x*x*exp(-x*s)/expm1(-s*x)**2
    return tuple(fsum(g(n)-g(h) for n,h in zip(N,H)) for g in (logpart,mean,negvar))


def limits():
    print('Exact gap divided by prediction. Half-weight K at the center and at a positive tilt')
    print('a  q  l  D  Delta  center  tilted  sH')
    for n,q,a in ((4,1,24),(8,1,64),(16,1,144),(24,1,270),
                  (4,3,40),(8,5,112),(12,7,240),(16,9,400)):
        l=n-1
        D=2*n+q
        delta=q/(n+q)
        N,H=product_lengths(a,q,n)
        v=schur(N,H)
        M=len(v)-1
        N,H=lengths(a-1,n,(1,),(1,)*(n+q-1))
        assert M+2*n==sum(N)-sum(H)
        logZ,_,V=cumulants(N,H,0)
        K=M%2/2
        pred=log(delta*(2*K+1)/2)-0.5*log(2*pi)-1.5*log(V)+logZ-K*K/(2*V)
        g=v[M//2]-v[M//2-1]
        center=exp(log(g)-pred)
        J=(M+2*n)//6
        K=(M+2*n)/2-J
        lo,hi=0.0,D/J
        for _ in range(60):
            s=(lo+hi)/2
            if cumulants(N,H,s)[1]<=K:
                lo=s
            else:
                hi=s
        logZ,mu,V=cumulants(N,H,s)
        assert abs(mu-K)<1e-7
        pred=log(delta)-s*K+logZ+log(-expm1(-s))-0.5*log(2*pi*V)
        g=v[J-n]-v[J-n-1]
        tilted=exp(log(g)-pred)
        print('%3d %2d %2d %2d %.4f %.5f %.5f %.3f'%
               (a,q,l,D,delta,center,tilted,s*sqrt(D)*a/(1+a*s)))
        assert 0.5<center<1.5 and 0.5<tilted<1.5


if __name__=='__main__':
    exact_product()
    limits()
