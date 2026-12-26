"""Check the strict root bound from support data and from adjoint equations."""
from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement as words
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def negative_roots(support,x):
    # Unit coefficients. A column is an entry of a negative row matrix,
    # tested on the exterior vector and in the transpose equation.
    cols = []
    for i,j in combinations(range(len(x)),2):
        if x[i]==x[j]: continue
        u,v = (i,j) if x[i]<x[j] else (j,i)
        col = {}
        for side,(p,q) in enumerate(((u,v),(v,u))):
            for S in support:
                if q in S and p not in S:
                    T = tuple(sorted((S-{q})|{p}))
                    col[side,T] = (-1)**sum(i<t<j for t in S)
        cols.append(col)
    return len(cols)-rank(cols)


def estimate(P,F,x,NEG):
    k = len(x)
    A,B = set.intersection(*map(set,F)), P-set().union(*F)
    classes = defaultdict(set)
    for i in range(k):
        classes[tuple(i in S for S in (P,)+F)].add(i)
    group = {i:C for C in classes.values() for i in C}
    inside = sum(x[i]!=x[j] for C in classes.values() for i,j in combinations(C,2))
    hits = Counter()
    # A detected coordinate must allow cancellation of at least two entries.
    for S in F:
        for i in S-A:
            for j in range(k):
                if j in S or j in B or x[j]>=x[i] or (i in P)!=(j in P): continue
                a,b = len(group[i]),len(group[j])
                if max(a,b)>2: continue
                hits[(S-{i})|{j}]+=1
    assert set(hits)<=NEG
    return inside+sum(v>=2 for v in hits.values())


def sample(lev,rng,full):
    if full:
        for r in range(1,len(lev)+1):
            yield from combinations(lev,r)
        return
    yield tuple(lev)
    for _ in range(5):
        F = []
        for S in rng.sample(lev,len(lev)):
            if all(len(S)!=len(T) or len(S-T)>1 for T in F):
                F.append(S)
        yield tuple(F)


def check(m,k,R):
    rng = Random(401*m+k)
    P = frozenset(range(m))
    sets = [frozenset(t) for d in range(m,k+1,2) for t in combinations(range(k),d)]
    stats = Counter()
    for a in words(range(-R,R+1),m):
        for b in words(range(-R,R+1),k-m):
            x = a+b
            if len(set(x))<2: continue
            vals = {S:sum(x[i] for i in S)-sum(a) for S in sets}
            NEG = {S for S,z in vals.items() if z<0}
            lev = [S for S,z in vals.items() if len(S)>m and not z]
            if not lev or not NEG: continue
            if len(P.union(*lev))<k or P.intersection(*lev): continue
            bound = sum(len(S)-m+1 for S in NEG)
            for F in sample(lev,rng,len(lev)<=9):
                if not F or len(P.union(*F))<k or P.intersection(*F): continue
                d = estimate(P,F,x,NEG)
                assert d<bound,(m,k,x,F,d,bound)
                stats["families"]+=1
                stats["large"]+=any(len(S)>m+2 for S in F)
                stats["near"]+=bound-d<=2
                # Diagonal row moment, with strict eigenvalue bounds by variation.
                if (stats["matrix"]<250 or stats["families"]%13==0) and all(
                    len(S)!=len(T) or len(S-T)>1 for S,T in combinations(F,2)):
                    n = negative_roots((P,)+F,x)
                    assert n<=d<bound
                    stats["matrix"]+=1
                    stats["positive"]+=n>0
    print(m,k,R,*(stats[t] for t in ("families","large","near","matrix","positive")))
    assert stats["families"] and stats["positive"]


if __name__ == "__main__":
    print("m k radius supports larger-size slack<=2 adjoint-tests positive-root-counts")
    for m,k,r in ((3,7,2),(3,8,2),(4,8,2),(4,9,1),(5,9,1),(5,10,1),(6,10,1)):
        check(m,k,r)
