"""Test the intersection by full exterior matrices on central binary weights."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'alternating-recovery'))
from operators import extract,mark,sub,powers,weight,rank
assert __debug__


def wedges(a,d,wt):
    # The first two coordinates are binary. Choose the other factors first.
    h=len(wt)
    pure=[b for b in powers(h,d) if not any(b[2:])]
    mixed=[b for b in powers(h,d) if any(b[2:]) and min(sub(wt,b))>=0]
    for k in range(min(sum(wt[2:]),a)+1):
        for M in combinations(mixed,k):
            r=sub(wt,weight(M)) if M else wt
            if any(r[2:]) or min(r)<0:
                continue
            for P in combinations(pure,a-k):
                if sum(p[0] for p in P)==r[0]:
                    yield tuple(sorted(P+M))


def matrices(a,tr):
    d=a-1
    total=a*a-sum(tr)
    wt=((total+1)//2,total//2)+tr
    X=[extract(M) for M in wedges(a,a,wt)]
    J=[]
    for e in powers(len(wt),1):
        rest=sub(wt,e)
        if min(rest)>=0:
            J.extend(mark(e,T) for T in wedges(a+1,d,rest))
    return wt,X,J


def test(a,tr,exact):
    wt,X,J=matrices(a,tr)
    cols=X+J
    counts=Counter(k for c in cols for k in c)
    indices={k:i for i,k in enumerate(sorted(counts,key=counts.get))}
    M=[{indices[k]:v for k,v in c.items()} for c in cols]
    rk=rank(M,None if exact else 10009)
    jr=rank(M[len(X):],None if exact else 10009)
    if not exact:
        assert jr==len(J)
    assert rk==len(X)+jr,(a,wt,len(X),jr,rk)
    if a<=4 and tr==(1,1):
        # Recompute from an unsplit enumeration at the exceptional size.
        assert set(wedges(a,a,wt))=={B for B in combinations(powers(4,a),a) if weight(B)==wt}
        assert len(J)==sum(min(sub(wt,weight(T)))>=0 for T in combinations(powers(4,a-1),a+1))
    print('a',a,'weight',wt,'D',len(X),'j columns',len(J),'j rank',jr,'joint rank',rk,
          'over Q' if exact else 'modulo 10009',flush=True)
    extract.cache_clear()


if __name__=='__main__':
    for a in range(3,10):
        for tr in ((),(1,),(2,),(1,1)):
            test(a,tr,a<=5 or sum(tr)<=1)
    for a in range(3,8):
        test(a,(1,1,1),a<=5)
