"""Check an upper count of candidate roots and actual rational stabilizer ranks."""
from itertools import combinations, combinations_with_replacement as words
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def check(x,F,Z,d1):
    # 0 is the low singleton. Row matrices of the roots never use position 0.
    k=len(x)
    if not F or not any(0 not in a for a in F) or len(set().union(*F,{0}))<k:
        return None
    if max(map(len,F))==3 and len(set.intersection(*map(set,F)))>=2:
        return None  # wedge of two fixed letters with one vector has rank three
    e=sum(x[i]!=x[j] and all((i in a)==(j in a) for a in F)
          for i,j in combinations(range(1,k),2))
    det=sum(any(len(a)==len(t) and (0 in a)==(0 in t) and len(a-t)==1
                for a in F) for t in Z)
    budget=d1+3*len(Z)
    assert e+det<budget,(x,F,Z,d1,e,det)
    if any(len(a)==len(b) and len(a-b)==1 for a,b in combinations(F,2)):
        return (1,0,e,det,0)
    # Diagonal moment. Each column records the two opposite elementary actions.
    cols=[]
    for i,j in combinations(range(1,k),2):
        if x[i]==x[j]: continue
        col={}
        for sign,(p,q) in enumerate(((i,j),(j,i))):
            for a in F:
                if p not in a and q in a:
                    t=tuple(sorted((a-{q})|{p}))
                    col[sign,t]=(-1)**sum(i<h<j for h in a)
        cols.append(col)
    n=len(cols)-rank(cols)
    assert n<=e+det and n<budget
    return (1,1,e,det,n)


def run(k,limit,exhaustive):
    rng=Random(2951+k)
    high=[frozenset(s) for j in range(3,k+1,2) for s in combinations(range(k),j)]
    vals=range(-limit,limit+1)
    count=[0]*5
    largest=0
    for q in vals:
        for y in words(vals,k-1):
            x=(q,)+y
            W={a:sum(x[i] for i in a)-q for a in high}
            Z=[a for a,t in W.items() if t<0]
            d1=sum(t<q for t in y)
            if not (Z or d1): continue
            L=[a for a,t in W.items() if t==0]
            if len(L)<2: continue
            largest=max(largest,len(L))
            if exhaustive:
                families=(f for d in range(2,len(L)+1) for f in combinations(L,d))
            else:
                families=[L]
                for rep in range(3):
                    A=[]
                    for a in rng.sample(L,len(L)):
                        if all(len(a)!=len(b) or len(a-b)>1 for b in A): A.append(a)
                    families.append(A)
                    families.append(rng.sample(L,rng.randrange(2,len(L)+1)))
            for F in families:
                result=check(x,F,Z,d1)
                if result:
                    count=[a+b for a,b in zip(count,result)]
    assert count[0] and count[1] and count[4]
    print(k,limit,"all" if exhaustive else "sample","max level",largest,*count)


if __name__=="__main__":
    print("k range families max-level tested diagonal sum-pairs sum-detected sum-rank-defects")
    run(5,4,True)
    run(6,1,True)
    for k in range(6,10): run(k,2,False)
