"""Check the high-degree subspaces, costs and every step of the character argument."""
import sys
from pathlib import Path
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'block-restriction'))
from residual import partitions,strips,centered,free,delta,skew,product_h
from direct import ordinary,weight
from matching import upper,separation

@cache
def Z(p,nu):
    return delta(p,nu)-product_h(p,nu)
@cache
def zprod(r,p,mu):
    return sum(Z(p,nu) for nu in strips(mu,r))

@cache
def hI(b,p,mu):
    return sum(centered(p,u) for u in strips(mu,b))

@cache
def hU(b,p,mu):
    return sum(delta(p,u) for u in strips(mu,b))

def compare(a,s,j,N,mu,direct):
    L=sum(mu)
    p=a+j
    n=p+1
    assert 2*a+2+s==L
    assert separation(p,N,L-p-N) and len(mu)<=a-1
    loss=sum(hU(q,p,mu) for q in range(a+1,L-p+1))
    U=delta(n,mu)
    K=U-loss
    cross=sum(product_h(n,v) for q in range(n+1,L-n+1) for v in strips(mu,q))
    sq=[skew(mu,(2*n-r,r)) for r in range(n+1)] if L>=2*n else []
    sym=sum(sq[::2])
    alt=sum(sq[1::2])
    C=hI(n,a-1,mu)-alt-cross
    if direct:
        def M(r,c):
            return ordinary(r,c,(r*c-L,)+mu)
        assert K==M(n,a)-M(p,a) and C==M(a,n)-M(a,p)
    F=hI(n,p,mu)
    defect=sum(skew(mu,(q,n)) for q in range(n,L-n+1))
    X=U-F+defect-sym
    high=sum(zprod(q,p,mu) for q in range(N,L-p+1))
    assert X>=high>=0,(a,s,j,N,mu,X,high)
    if j==0:
        demand=unused=balance=0
        assert N==a+2
    else:
        demand=sum(skew(mu,(p,q)) for q in range(a+1,n))
        unused=sum(zprod(n,m,mu) for m in range(a,p+1))
        balance=sum(zprod(q,p,mu) for q in range(N,a+1))
        assert balance>=demand>=0 and unused>=0,(a,s,j,N,mu,demand,balance)
    assert K-C==X-high+balance-demand+unused>=0,(a,s,j,mu,K,C,X,high,unused,balance,demand)
    return K,C,X,high,balance,demand,K-C

def local(a,s,j,direct=False):
    assert s<=a-4
    N=upper(a,s,j)
    L=2*a+2+s
    num=cost=need=flat=0
    for m in range(a+j+1,L+1):
        for tail in partitions(L-m,m,2):
            mu=(m,)+tail
            K,C,X,H,B,M,gap=compare(a,s,j,N,mu,direct)
            num+=1
            cost+=H>0
            need+=M>0
            flat+=gap==0
    print(a,s,j,N,num,cost,need,flat,'direct' if direct else 'trace',flush=True)
    weight.cache_clear()

if __name__=='__main__':
    print('a s j minimum-high shapes positive-high positive-demand flat method')
    for a,s in [(7,2),(8,3),(9,4),(7,3),(8,4),(9,5)]:
        for j in range(s+2):
            local(a,s,j,True)
    for a,s in [(10,6),(11,7),(12,8)]:
        for j in range(s+2):
            local(a,s,j)
