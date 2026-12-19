"""Boundary D=2n-4. Check the second-row corollary by ordinary multiplicities."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'cap-separation'))
from steps import ordinary,weight,partitions,skew,delta,hI

def width(a):
    n=a+1
    L=3*a-1
    tested=flat=cost=0
    for rest in partitions(L-n,n,3):
        mu=(n,)+rest
        S=ordinary(a,n,(a*n-L,)+mu)
        T=ordinary(n,a,(a*n-L,)+mu)
        U=delta(n,mu)
        ker=skew(mu,(n,n))
        SY=sum(skew(mu,(2*n-r,r)) for r in range(0,n+1,2))
        X=U-hI(n,a,mu)+ker-SY
        assert T-S==X>=0 and SY==ker*(n%2==0),(mu,T,S,X)
        tested+=1
        flat+=X==0
        cost+=ker>0
    print('width',a,tested,flat,cost,flush=True)
    weight.cache_clear()

if __name__=='__main__':
    print('width a tails equality nonzero-kernel')
    for a in range(7,11):width(a)
