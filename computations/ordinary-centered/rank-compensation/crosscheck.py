"""Recompute the first-moment polynomial and test two Gaussian recursions."""
from itertools import product
from math import comb, prod
import sys
sys.path.insert(0,"../root-contraction")
from cluster import G
from binary import row
from rank import tail,rank,actual,polynomial,sample,size

def test():
    count=0
    for n in range(1,31):
        for k,g in row(n,33):
            assert tuple(g)==G(n,k)[:len(g)]
            count+=1
    print("Gaussian comparisons",count)
    pp=[polynomial(h) for h in range(4)]
    checks=sites=0
    for u,v,w,f in product(range(2,6),range(4),range(3),range(3)):
        mu=tail(u,v,w,f)
        m=mu[0]
        L=m+2
        core=tuple(i-1 for i in mu)
        den=prod(x+3-i for i,x in enumerate(mu))
        for k in sorted({0,1,2,3,4,(sum(mu)-L)//2,sum(mu)-L}):
            s=L+k
            if s>sum(mu):continue
            assert rank(mu,s)>=comb(sum(mu)-L,k)*size(mu,m)
            y=0
            for h in range(min(3,k)+1):
                z=(u-2,v,w,f,k-h)
                r=sum(c*prod(comb(a,b) for a,b in zip(z,idx)) for idx,c in pp[h].items())
                assert r==sample(h,*z)
                y+=comb(s-1,h)*rank(core,s-1-h)*r
                checks+=1
            assert y==den*actual(mu,s),(mu,s,y)
            sites+=1
    print("polynomial evaluations",checks,"site identities",sites)

if __name__=="__main__":test()
