"""Rational negative-root counts using both adjoint equations."""
from pathlib import Path
from itertools import combinations, combinations_with_replacement as words
from random import Random
from collections import Counter,defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def matrix(F,x):
    cols=[]
    for i,j in combinations(range(len(x)),2):
        if x[i]==x[j]: continue
        col={}
        for d,(p,q) in enumerate(((i,j),(j,i))):
            for a in F:
                if q in a and p not in a:
                    t=tuple(sorted((a-{q})|{p}))
                    col[d,t]=(-1)**sum(i<h<j for h in a)
        cols.append(col)
    return len(cols)-rank(cols)


def diagonal(L,F=()):
    if not L:
        yield F
        return
    a=L[0]
    yield from diagonal(L[1:],F)
    yield from diagonal([b for b in L[1:] if len(a)!=len(b) or len(a-b)>1],F+(a,))


def sample(L,rng):
    seen=set()
    for _ in range(7):
        F=[]
        for a in rng.sample(L,len(L)):
            if all(len(a)!=len(b) or len(a-b)>1 for b in F):
                F.append(a)
        key=tuple(sorted(tuple(sorted(t)) for t in F))
        if key not in seen:
            yield F
            seen.add(key)


def run(k,r,all_levels):
    rng=Random(451+k)
    sets=[frozenset(s) for i in range(2,k+1,2) for s in combinations(range(k),i)]
    count=Counter()
    for x in words(range(-r,r+1),k):
        if x[0]==x[-1]: continue
        J=sum(a!=b for a,b in combinations(x,2))
        L=defaultdict(list)
        for a in sets: L[sum(x[i] for i in a)].append(a)
        d=dh=0
        for value,lev in sorted(L.items()):
            if d>J: break
            if d and min(map(len,lev))==2 and max(map(len,lev))>=4:
                for F in diagonal(lev) if all_levels else sample(lev,rng):
                    if len(F)<2 or min(map(len,F))!=2 or max(map(len,F))<4: continue
                    if len(set().union(*F))<k or F[0].intersection(*F): continue
                    n=matrix(F,x)
                    count["high" if dh else "low"]+=1
                    count["nonzero"]+=bool(n)
                    if n>=d:
                        assert k==5 and n==d==1 and not dh
                        # In this dimension the diagonal examples have two low pairs.
                        assert sorted(map(len,F))==[2,2,4]
                        # Give mass 1/2 to the four-vector, 1/6 and 1/3 to the pairs.
                        H=next(t for t in F if len(t)==4)
                        a,b=[t for t in F if len(t)==2]
                        g=sorted([3*(i in H)+(i in a)+2*(i in b) for i in range(k)],reverse=True)
                        assert g[0]+g[2]==9 and any(g[i]==g[i+1] for i in range(3))
                        count["tie"]+=1
            d+=sum(len(t)-1 for t in lev)
            dh+=sum(len(t)>2 for t in lev)
    print(k,r,"all" if all_levels else "sample",*(count[j] for j in ("low","high","nonzero","tie")))
    assert count["nonzero"] and (k!=5 or count["tie"])


if __name__=="__main__":
    print("k range supports only-low-negative high-negative positive-root-count ties")
    run(5,4,True)
    run(6,2,True)
    for k in range(7,10): run(k,2,False)
