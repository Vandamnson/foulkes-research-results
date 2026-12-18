"""Directly test the two projections and merge in Section 3 of Surplus."""
from itertools import combinations_with_replacement,combinations
from functools import cache
from math import comb
from collections import Counter
from quotient import Eliminate,P
from increments import atoms

def move(v,i,j):
    return tuple(x+(h==j)-(h==i) for h,x in enumerate(v))

def add(v,w):
    return tuple(x+y for x,y in zip(v,w))

def subtract(v,w):
    return tuple(x-y for x,y in zip(v,w))

def content(label):
    return sum(comb(d,2)-i*d for i,d in enumerate(label))

@cache
def operator(word):
    # All swaps among the letters in the designated positions. Equal
    # quadratic arguments are symmetrized. Basis vectors use averages.
    out=Counter()
    out[word]=sum(comb(sum(v),2) for v in word)
    for k,l in combinations(range(len(word)),2):
        for i,a in enumerate(word[k]):
            if not a:continue
            for j,b in enumerate(word[l]):
                if not b:continue
                v=list(word)
                v[k]=move(v[k],i,j)
                v[l]=move(v[l],j,i)
                out[(v[0],)+tuple(sorted(v[1:]))]+=a*b
    return list(out.items())

@cache
def project(word):
    r=sum(word[0])
    if len(word)==2:
        wanted=(r,2)
        others=[(r+2,),(r+1,1)]
    else:
        wanted=(r+2,2)
        others=[(r+4,),(r+3,1),(r+1,3),(r,4),(r+1,2,1),(r,2,2)]
    v={word:1}
    for label in others:
        c=content(label)
        assert (c-content(wanted))%P
        w=Counter()
        for a,n in v.items():
            w[a]-=n*c
            for u,b in operator(a):w[u]+=n*b
        v={u:s%P for u,s in w.items() if s%P}
    return list(v.items())

def test(r,C,wt):
    R=len(wt)
    labels=[x for x in atoms((2,)*R,2) if sum(x)==2]
    singles=Eliminate()
    pairs=Eliminate()
    with_merge=Eliminate()
    inputs=0
    for block in combinations_with_replacement(labels,C):
        u=wt
        for v in block:u=subtract(u,v)
        if min(u)<0:continue
        assert sum(u)==r
        inputs+=1
        col=Counter()
        for t in (1,2):
            for I in combinations(range(C),t):
                word=(u,)+tuple(block[i] for i in I)
                rest=tuple(v for i,v in enumerate(block) if i not in I)
                for j,b in project(word):col[(t,rest,j)]+=b
            if t==1:singles.add(col)
        pairs.add(col)
        for v in block:col[3,(),(subtract(wt,v),v)]+=1
        with_merge.add(col)
    assert len(with_merge.rows)==inputs
    # The all-symmetric row and hook together have this weight dimension.
    assert inputs-len(pairs.rows)==sum(x>0 for x in wt)
    return inputs,inputs-len(singles.rows),inputs-len(pairs.rows),len(with_merge.rows)

if __name__=='__main__':
    print('prime',P)
    print('r doubles letters weights dim kernel-single kernel-both rank-with-merge')
    for r,C,R in [(23,2,2),(23,3,2),(29,4,2),(29,4,3),(37,5,3),(31,3,4)]:
        n=r+2*C
        weights={(n,)+(0,)*(R-1)}
        for s in range(1,2*C+2):
            tail=(s,)+(0,)*(R-2)
            weights.add((n-s,)+tail)
            if R>2:
                tail=tuple((s+j)//(R-1) for j in range(R-1))
                weights.add((n-s,)+tail)
        weights.add(tuple((n+i)//R for i in range(R)))
        tests=[test(r,C,w) for w in sorted(weights)]
        print(r,C,R,len(tests),*(sum(x) for x in zip(*tests)),flush=True)
        operator.cache_clear();project.cache_clear()
