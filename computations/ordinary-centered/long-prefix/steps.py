"""Direct gain without the multiset unit. Check also the two-alphabet odd steps."""
from collections import Counter
from functools import cache
from itertools import product, permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'leading-interval'))
from leading import formula, reference, splits
assert __debug__


@cache
def raw(f,h,m,w,omit):
    if sum(w)>h*(f-1)+m*f or omit and sum(w)<m:
        return 0
    if not h+m:
        return int(not any(w))
    count=h or m
    total=0
    for t in range(1,count+1):
        sign=-1 if h and t%2==0 else 1
        for size,u in splits(w,t):
            if h and size<f:
                total+=sign*raw(f,h-t,m,u,omit)
            if not h and omit<=size<=f:
                total+=raw(f,0,m-t,u,omit)
    assert total>=0 and total%count==0
    return total//count


@cache
def corrected(f,H,m,w,omit):
    out=[0]*(m+1)
    for i,u in splits(w,1):
        for j in range(i,m+1):
            out[j]+=(-1)**j*raw(f,H+j,m-j,u,omit)
    return tuple(out)


def extract(n,f,mu,omit):
    # All the positive excess letters can be joined to the leading ones.
    H=len(mu)+1
    w=tuple(x-1 for x in mu if x>1)
    out=[0]*(n-H+1)
    for p in permutations(range(len(w)+1)):
        u=tuple(v+p[i]-i for i,v in enumerate(w,1))
        if min(u)<0:
            continue
        sign=(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        v=corrected(f,H,n-H,tuple(sorted(u,reverse=True)),omit)
        for i,x in enumerate(v):
            out[i]+=sign*x
    return out


def ordinary(n,f,mu):
    lam=(n*f-sum(mu),)+mu
    assert lam[0]>=mu[0]
    return reference(lam,n,f)


def main():
    stats=Counter()
    for n,f,e in ((6,5,1),(7,6,1),(7,7,2),(8,7,1)):
        for later in ((2,1),(3,1),(2,2,1),(3,2,1),(2,2,2,1),(3,2,2,1),
                      (3,3,2,1),(3,2,1,1,1),(2,2,2,2,1)):
            if len(later)+3>n:
                continue
            for B in range(later[0],min(11,((n-1)*f-sum(later))//2)+1):
                mu=(B,)+later
                mid=ordinary(n-1,f,mu)
                source=ordinary(n-1,f+e,mu)
                target=ordinary(n,f,mu)
                G=extract(n,f,mu,True)
                E=sum(extract(n-1,f+e,mu,False))-sum(extract(n-1,f,mu,False))
                assert sum(G)==target-mid and E==source-mid
                assert sum(G)-E==target-source
                stats["gain and cap pairs"]+=1
                stats["nontrivial signed correction to gain"]+=sum(G)!=G[0]
                stats["nonzero inner change"]+=E!=0
                stats["strict total step"]+=target>source
    for n,f in ((5,6),(6,5),(6,6)):
        for k in (3,4,5):
            for tail in ((1,),(2,),(3,),(4,),(3,2),(4,1),(2,2)):
                if len(tail)+k>n:
                    continue
                for q in range(max(3,tail[0]),6):
                    if q*(k-2)+sum(tail)>11:
                        continue
                    for B in range(q,q+4):
                        mu=(B,)+(q,)*(k-2)+tail
                        lam=(n*f-sum(mu),)+mu
                        if lam[0]<B:
                            continue
                        ans=formula(lam,n,f,3,k,0)
                        assert ans==reference(lam,n,f)
                        stats["base three"]+=1
                        stats["base three with both colors"]+=tail[0]>3 and (tail[-1]<3 or len(lam)<n)
    for k,v in sorted(stats.items()):
        print(k,v)
    assert min(stats.values())>0


if __name__=="__main__":
    main()
