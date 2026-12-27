"""Independent mixed-character, direct plethysm and exterior calculations."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'mixed-center'))
from mixed import mixed, direct, perms
assert __debug__


def parts(n,k,cap):
    if not k:
        if not n: yield ()
        return
    for i in range(1,min(n,cap)+1):
        for tail in parts(n-i,k-1,i):
            yield (i,)+tail


def exterior(g,p,r):
    weights=Counter()
    for u in combinations(range(r),g):
        for v in combinations(combinations_with_replacement(range(r),2),p):
            w=Counter(u)
            for pair in v: w.update(pair)
            weights[tuple(w[i] for i in range(r))]+=1
    return {theta:sum(sign*weights[tuple(x+y for x,y in zip(theta,shift))]
                      for shift,sign in perms(r)) for theta in parts(g+2*p,r,g+2*p)}


if __name__=="__main__":
    count=pos=full=directs=targets=0
    for g,p,r in ((1,0,1),(1,1,1),(1,1,2),(1,2,1),(1,2,2),
                  (2,0,2),(2,1,2),(2,1,3),(3,0,2),(3,0,3)):
        ell=g+p
        sigma=(g+1,)+(1,)*(ell-1)
        N=0
        for theta,S in exterior(g,p,r).items():
            for d in (2,3):
                e=g+d-p
                for a in range(ell+r+1,ell+r+4):
                    c=a+d
                    b=c-1
                    if c%2 or b-g<e: continue
                    lam=tuple(c+t for t in theta)+(c,)*(a-1-ell-r)+tuple(c-z for z in sigma[::-1])+(e,)
                    assert len(lam)==a and sum(lam)==a*b
                    value=mixed(a,1,1,(c-e,)+sigma,theta)
                    assert S==value,(lam,S,value)
                    count+=1
                    pos+=S>0
                    full+=a==ell+r+1
                    N+=1
                    if a<=4 and b<=7:
                        assert S==direct(a,b,lam)
                        directs+=1
                        T=direct(b,a,lam)
                        assert T>=S
                        targets+=1
        print("low high length",g,p,r,"cross-checks",N)
    print("mixed checks",count,"positive",pos,"at minimum site count",full)
    print("direct sources",directs,"direct targets",targets)
