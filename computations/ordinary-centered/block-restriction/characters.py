"""Independent checks by cycle traces and Weyl weight enumeration. Standard library only."""
from pathlib import Path
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sparse-increments'))
from blocks import partitions
from increments import schur,sites,strips
from direct import ordinary,weight,centered
from test_cases import examples,hypotheses

@cache
def free(mu):
    return sum(schur(mu,l,2,sum(mu)) for l in range(sum(mu)//2+1))

def support():
    print('degree shapes pairs lost sharp-width sharp-height')
    for d in range(3,16):
        tests=lost=tight=high=0
        labels=[v for v in partitions(d,d,d//2) if free(v)]
        for v in labels:
            assert free(v)==centered(d,v)
            for k in range(2,d):
                tests+=1
                e=d-k
                gap=free(v)-centered(k,v)
                assert gap>=0
                if gap:
                    lost+=1
                    assert d-v[0]<=2*(e-1) and len(v)<=e
                    tight+=d-v[0]==2*(e-1)
                    high+=len(v)==e
        print(d,len(labels),tests,lost,tight,high,flush=True)

def at(mu,a,n):
    L=sum(mu)
    def M(j,c):
        return ordinary(j,c,(j*c-L,)+mu)
    K=M(n,a)-M(n-1,a)
    C=M(a,n)-M(a,n-1)
    U=centered(n,mu)-centered(n-1,mu)
    lower=sum(free(v) for v in strips(mu,n))
    expect=sum(centered(a-1,v) for v in strips(mu,n))
    loss=sum(centered(a,v)-centered(a-1,v) for v in strips(mu,n)) if n==a+1 else 0
    assert K==U-loss and C==expect and lower==loss+expect,(mu,a,n,K,C,U,loss,expect)
    assert lower==sum(centered(n-1,v) for v in strips(mu,n))
    assert K-C==U-lower>=0
    return K-C,loss

def small():
    # Test both branches of (2) using up to five letters in the tail.
    print('a s increments nonzero-first-loss flat min-gap')
    for a,s in [(6,2),(7,2),(7,3),(8,2)]:
        L=2*a+2+s
        assert 2*L<=a*a and L<3*(a+1)
        diffs=[]
        for m in range(a+1,L+1):
            for tail in partitions(L-m,m,min(4,a-2)):
                mu=(m,)+tail
                if not (len(mu)>s+2 or sum(mu[2:])>2*s):continue
                for n in (a+1,a+2):
                    diffs.append(at(mu,a,n))
        assert diffs
        print(a,s,len(diffs),sum(y>0 for x,y in diffs),
              sum(x==0 for x,y in diffs),min(x for x,y in diffs),flush=True)
        weight.cache_clear()
        sites.cache_clear()

def boundary():
    print('a s tail U power-sum-input gap')
    for s,a,mu in examples:
        hypotheses(s,a,mu)
        n=a+1
        U=centered(n,mu)-centered(n-1,mu)
        lower=sum(free(v) for v in strips(mu,n))
        assert U>=lower
        print(a,s,mu,U,lower,U-lower,flush=True)
        sites.cache_clear()

if __name__=='__main__':
    support()
    small()
    boundary()
