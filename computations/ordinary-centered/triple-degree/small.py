"""Exact arithmetic for outer degrees up to twelve on the new layer."""
from pathlib import Path
import sys
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'next-derivative'))
from finite import M,W,differences,alternating
from steps import centered,partitions,delta,skew,strips,product_h,hU,hI

def direct(a):
    L=3*a
    total=eq=0
    for m in range(a+1,L+1):
        for rho in partitions(L-m,m,a-2):
            mu=(m,)+rho
            assert a*m-L>=m
            for b in range(a+1,m+1):
                if a*b-L<m:continue
                src=M(a,b,mu)
                target=M(b,a,mu)
                assert 0<=src<=target
                eq+=src==target
                total+=1
    print('ordinary',a,total,eq,total-eq,flush=True)
    W.cache_clear();differences.cache_clear();alternating.cache_clear()

def test(a,j,mu):
    n=a+1+j
    p=n-1
    L=sum(mu)
    outer=delta(n,mu)-sum(hU(q,p,mu) for q in range(a+1,L-p+1))
    inner=hI(n,a-1,mu)-sum(skew(mu,(2*n-i,i)) for i in range(1,n+1,2))
    inner-=sum(product_h(n,v) for q in range(n+1,L-n+1) for v in strips(mu,q))
    assert outer>=inner,(a,j,mu,outer,inner)
    if a<=7 or (a<=9 and len(mu)<=2):
        assert outer==M(n,a,mu)-M(p,a,mu)
        assert inner==M(a,n,mu)-M(a,p,mu)
    return outer,inner

def full(a):
    L=3*a
    for j in (0,1):
        if j==1 and a>=11:continue
        row=[]
        for m in range(a+1+j,L+1):
            for tail in partitions(L-m,m,a-2):
                row.append(test(a,j,(m,)+tail))
        print('all',a,j,len(row),sum(x==y for x,y in row),*map(sum,zip(*row)),flush=True)
    if a<=10:
        row=[]
        for j in range(2,a):
            for m in range(a+1+j,2*a):
                for b in range(a+1,min(m,L-m)+1):
                    for rho in partitions(L-m-b,b,a-3):
                        row.append(test(a,j,(m,b)+rho))
        print('later',a,len(row),sum(x==y for x,y in row),*map(sum,zip(*row)),flush=True)
    W.cache_clear();differences.cache_clear();alternating.cache_clear()

if __name__=='__main__':
    print('ordinary a legal equal strict')
    for a in range(2,7):direct(a)
    print('all a j cases equal sum-K sum-C')
    print('later a cases equal sum-K sum-C')
    for a in range(7,13):full(a)
