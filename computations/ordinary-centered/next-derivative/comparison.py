"""Cycle-trace calculation at fixed tail and an independent Newton comparison."""
from finite import M,W,alternating,differences
from steps import strips,delta,skew,hI,hU,product_h,zprod,partitions,centered
from graphs import cutoff

def step(a,j,mu):
    L=sum(mu)
    p=a+j
    n=p+1
    assert mu[0]>=n and L==3*a-1 and len(mu)<a
    U=delta(n,mu)
    K=U-sum(hU(q,p,mu) for q in range(a+1,L-p+1))
    sq=[skew(mu,(2*n-i,i)) for i in range(n+1)] if L>=2*n else []
    cross=sum(product_h(n,v) for q in range(n+1,L-n+1)
              for v in strips(mu,q))
    C=hI(n,a-1,mu)-sum(sq[1::2])-cross
    assert K==M(n,a,mu)-M(p,a,mu)
    assert C==M(a,n,mu)-M(a,p,mu)
    assert K>=C
    D=L-n
    X=U-hI(n,p,mu)+sum(skew(mu,(q,n)) for q in range(n,D+1))-sum(sq[::2])
    if j>a-2:
        assert X>=0 and K-C==X+sum(hU(n,m,mu) for m in range(a,p+1))
        return K,C,0,0,0
    if a>=9:cutoff(a,j)
    N=a+2 if not j else a+1-(j+1)//2
    cost=sum(zprod(q,p,mu) for q in range(a+1 if j else N,L-p+1))
    demand=sum(skew(mu,(p,q)) for q in range(a+1,n))
    extra=sum(zprod(n,m,mu) for m in range(a,p+1)) if j else 0
    available=sum(zprod(q,p,mu) for q in range(N,a+1))
    # At the first later step only use the extra range when needed.
    if j==1 and (len(mu)==1 or mu[1]<p):
        assert not demand
        available=0
    assert K-C==X-cost-demand+extra
    assert X>=cost+available and available>=demand>=0 and extra>=0
    return K,C,cost,demand,available

def verify(a,height,maxj):
    L=3*a-1
    stats=[0]*7
    for first in range(a+1,L+1):
        for tail in partitions(L-first,first,height-2):
            mu=(first,)+tail
            for j in range(min(maxj+1,first-a)):
                K,C,cost,demand,available=step(a,j,mu)
                stats[0]+=1
                stats[1]+=cost>0
                stats[2]+=demand>0
                stats[3]+=K==C
                stats[4]+=j==0 and len(mu)<=3 and len(mu)>=2 and mu[1] in (a-2,a-1) and (len(mu)<3 or mu[2]<=a-2)
                stats[5]+=K
                stats[6]+=C
    print(a,height,maxj,*stats,flush=True)
    W.cache_clear()
    differences.cache_clear()
    alternating.cache_clear()
    centered.cache_clear()

if __name__=='__main__':
    print('a height last-j increments positive-cost positive-demand equal replacement-shape sum-K sum-C')
    for a in (6,7,8):verify(a,a,2*a-2)
    for a in (9,10,11):verify(a,4,a-2)
