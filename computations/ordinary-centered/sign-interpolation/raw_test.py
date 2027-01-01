"""Direct orbit and rank tests of the support quotient in sign interpolation.

No Schur projector is used. The ambient tensor product of exterior columns
contains every Cartan copy in the test. Work in coinvariants of permutations
of the unlabelled sites, identified by averaging with invariants.
"""
from itertools import combinations,product
from collections import Counter
from functools import lru_cache

def canon(cols,A,n):
    # star -1, fixed labels 0,...,A-1, anonymous A,...n-1
    masks={}
    for i,col in enumerate(cols):
        for x in col:
            masks[x]=masks.get(x,0)|(1<<i)
    anon=[x for x in masks if x>=A]
    anon.sort(key=lambda x:masks[x])
    if any(masks[x]==masks[y] and masks[x].bit_count()%2
            for x,y in zip(anon,anon[1:])):return None
    rank={x:i+A for i,x in enumerate(anon)}
    sign=1
    rep=[]
    for col in cols:
        c=tuple(rank.get(x,x) for x in col)
        if len(set(c))!=len(c):return None
        sign*=(-1)**sum(x>y for j,x in enumerate(c) for y in c[j+1:])
        rep.append(tuple(sorted(c)))
    return tuple(rep),sign

def cols(f,m,A,degs):
    # All orbits of raw generators, including anonymous singletons.
    known=set()
    for i in range(f+1):
        for fixed in combinations(range(-1,A),i):
            for j in range(min(f-i,m-A)+1):
                if i+j<max(degs):continue
                labels=fixed+tuple(range(A,A+j))
                for c in product(*(combinations(labels,t) for t in degs)):
                    if len(set().union(*c))<len(labels):continue
                    out=canon(c,A,m)
                    if out is None or out[0] in known:continue
                    known.add(out[0])
                    yield out[0]

def expand(c,A,m):
    p=Counter()
    for raw in product(*((tuple((x,)+col[1:] for x in range(m) if x not in col)
                       if -1 in col else (col,)) for col in c)):
        v=canon(raw,A,m)
        if v is not None:p[v[0]]+=v[1]
    return {r:(-1)**sum(-1 in col for col in c)*w for r,w in p.items() if w}

def rankcol(col,basis,p):
    col={r:v%p for r,v in col.items() if v%p}
    while col:
        key=min(col)
        if key not in basis:
            k=pow(col[key],-1,p)
            basis[key]={r:v*k%p for r,v in col.items()}
            return
        k=col[key]
        for r,v in basis[key].items():
            w=(col.get(r,0)-v*k)%p
            if w:col[r]=w
            else:col.pop(r,None)

def test(degs,f,A,D=2,p=1000003):
    q=len(degs);H=q+2*D-2;m=H+f-1+q
    assert 0<=A<=H
    raw=clean=removed=0
    allb={};proj={}
    @lru_cache(maxsize=None)
    def keep(r):
        counts=Counter(x for col in r for x in col)
        return len(counts)<=f or sum(h>=2 for h in counts.values())<f
    for c in cols(f,m,A,degs):
        raw+=1
        counts=Counter(x for col in c for x in col if x>=A)
        clean+=int(1 not in counts.values())
        row=expand(c,A,m)
        r0={r:v for r,v in row.items() if keep(r)}
        removed+=len(row)-len(r0)
        rankcol(row,allb,p)
        rankcol(r0,proj,p)
    print(degs,f,m,A,raw,clean,len(allb),len(proj),removed,flush=True)
    assert clean==len(proj)==len(allb)

if __name__=='__main__':
    print('degrees f m fixed raw clean centered_rank projected_rank omitted_nonzeros')
    for ds,f in (((3,3,3),3),((3,3,2),3),((2,2,2),3),
                 ((3,3,3,3),3),((3,3,3,2),3),((4,4,4),4)):
        for A in (0,2,len(ds)+2):
            test(ds,f,A)


    for f,ds in ((3,(3,3,1)),(3,(3,2,2)),(3,(3,2,2,2)),(4,(4,3,3))):
        for A in (0,2):test(ds,f,A)
