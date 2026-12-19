"""Compare the two marked-position corrections with direct ordinary plethysm."""
import sys
from pathlib import Path
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'triple-degree'))
from small import M,W,differences,alternating,partitions,delta,skew,strips,product_h,hU,hI

@cache
def exterior_product(n,mu,b):
    # e_2[h_n] times h_b, or times s_(b-2,2) if b is negative.
    def strip(nu):
        return sum(int(len(w)==2 and w[1]%2) for w in strips(nu,abs(b)))
    if b>0:return strip(mu)
    def two(u,v):
        return sum(int(len(w)==2 and w[1]%2) for z in strips(mu,u) for w in strips(z,v))
    return two(-b-2,2)-two(-b-1,1)

def marked(p,t,mu):
    n=p+1
    d=sum(mu)-n
    k=delta(n,mu)-sum(hU(q,p,mu) for q in range(n,d+2))
    c=hI(n,p-1,mu)-sum(skew(mu,(2*n-i,i)) for i in range(1,n+1,2))
    c-=sum(product_h(n,v) for q in range(n+1,d+1) for v in strips(mu,q))
    common=extra=0
    if t==1:common=exterior_product(n,mu,p-1)
    if t==2:
        common=exterior_product(n,mu,-p)
        common+=sum(int(len(w)<=1) for v in strips(mu,n) for w in strips(v,n+1))
        extra=exterior_product(n,mu,p)
    left,right=M(p,n,mu),M(n,p,mu)
    assert k-c-extra==right-left
    if p*p-sum(mu)>=mu[0]:
        diagonal=M(p,p,mu)
        assert k+common==right-diagonal and c+common+extra==left-diagonal
    return common,extra,right-left

if __name__=='__main__':
    print('p offset max-length cases test-both nonzero-common nonzero-extra min-gap')
    for p in range(6,11):
        height=4 if p<=8 else 3
        for t in range(3):
            L=3*p+t
            assert 2*L<=p*(p+1)
            vals=[]
            both=0
            for m in range(p+1,L+1):
                for tau in partitions(L-m,m,height-1):
                    vals.append(marked(p,t,(m,)+tau))
                    both+=p*p-L>=m
            u,v,gap=zip(*vals)
            print(p,t,height,len(vals),both,sum(x>0 for x in u),sum(y>0 for y in v),min(gap),flush=True)
        W.cache_clear();differences.cache_clear();alternating.cache_clear()
