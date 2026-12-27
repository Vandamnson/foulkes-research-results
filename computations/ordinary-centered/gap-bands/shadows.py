"""Both exact counting identities, then actual collisions after splitting.
The auxiliary degrees in the matrix tests are small and need not be
in the size range of the theorem. The comparisons here are on ambient
highest spaces, independent of the kernel lifting assertion.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'all-gap-tail'))
from planes import basis, rank, apply, change, raise_all
from operators import compositions
from heights import split


def weight(m,t):
    return Fraction(prod(comb(a+b,b) for a,b in zip(m,t)),
                    comb(sum(m)+sum(t),sum(t)))


def identities():
    checks=Counter()
    for N in range(1,6):
        for s in range(1,5):
            for p in range(6):
                expected=Fraction(comb(p+N+s-1,s),comb(p+s,s))
                inverse=Counter()
                for m in compositions(p,N):
                    total=0
                    for t in compositions(s,N):
                        w=weight(m,t)
                        total+=w
                        inverse[tuple(a+b for a,b in zip(m,t))]+=w
                    assert total==expected
                    checks['forward']+=1
                assert set(inverse.values())=={1}
                checks['reverse']+=len(inverse)
    print('forward sums',checks['forward'],'inverse sums',checks['reverse'])


@cache
def ambient(d,spectators,profile,lam):
    return basis((d,)+spectators,profile,lam)


def subprofiles(theta):
    counts=Counter(theta)
    for ns in product(*(range(n+1) for n in counts.values())):
        yield tuple(k for k,n in zip(counts,ns) for _ in range(n))


def subtract(a,b):
    residual=list(a)
    for x in b:
        residual.remove(x)
    return tuple(residual)


def coords(theta,total,spec,lam):
    for gamma in subprofiles(theta):
        dim=0
        # Invert E_theta=sum_{gamma<=theta} B_gamma at fixed total.
        for h in range(len(set(gamma))+1):
            for partial in combinations(sorted(set(gamma)),h):
                omega=subtract(gamma,partial)
                dim+=(-1)**h*len(ambient(total-sum(omega),spec,omega,lam))
        assert dim>=0
        if dim:
            yield gamma,dim


def matrix(peaks,blocks,tail,x=6):
    s=sum(n for band,n in blocks)
    out=(1,)*s+peaks
    lists=[tuple(sorted(sum(parts,()))) for parts in product(*(
        sorted(set(combinations([v for v in peaks if v in band],n)))
        for band,n in blocks))]
    B=lambda tau:sum(tau)-s
    D=x+max(B(tau) for tau in lists)+8
    ys=tuple(sorted({D-x-B(tau) for tau in lists}))
    assert min(ys)>x and len(ys)>1
    total=x+sum(ys)+sum(out)
    lam=(total-sum(tail),)+tail
    columns=[]
    weighted=0
    for tau in lists:
        y=D-x-B(tau)
        spectator=subtract(ys,(y,))
        theta=subtract(peaks,tau)
        assert x>=len(theta)+1
        old=ambient(D+2*s,spectator,theta,lam)
        def emit(key):
            ordered,b=key
            ans=Counter()
            for peel,k,t in split(y,(ordered[0],b)):
                for (a,bs),v in change({(1,)*s+tau:1},{k:1}).items():
                    other=list(ordered[1:])
                    other.insert(ys.index(y),peel)
                    ans[(a,)+tuple(other),bs]+=t*v
            return dict(ans)
        part=[apply(emit,u) for u in old]
        assert rank(part)==len(old) and all(not apply(raise_all,c) for c in part)
        columns.extend(part)
        n=0
        for gamma,d in coords(theta,D+2*s+sum(theta),spectator,lam):
            m=Counter(subtract(theta,gamma))
            t=Counter(tau)
            w=prod(weight([m[j] for j in band],[t[j] for j in band])
                   for band,count in blocks)
            weighted+=w*d
            n+=d
        assert n==len(old)
    r=rank(columns)
    assert weighted<=r<=len(columns)
    print('peaks',peaks,'bands',len(blocks),'hidden degrees',ys,'tail',tail,
          'sum',len(columns),'weighted',weighted,'span',r)
    return len(columns)-r


if __name__=='__main__':
    identities()
    lost=0
    for tail in [(),(1,),(1,1),(2,)]:
        lost+=matrix((3,3,5),[((3,5),1)],tail)
        lost+=matrix((3,3,5,5),[((3,5),2)],tail)
        lost+=matrix((3,5,7,9),[((3,5),1),((7,9),1)],tail)
    assert lost>0
