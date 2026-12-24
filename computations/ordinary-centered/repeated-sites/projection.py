"""Actual ranks of the two projections on simultaneous highest vectors."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"slot-complex"))
from polarization import words, multidegree, product_schur, pieri
assert __debug__


def rank(cols):
    pivots={}
    for vector in cols:
        v={j:Fraction(c) for j,c in vector.items() if c}
        while v:
            t=min(v)
            if t not in pivots:
                d=v[t]
                pivots[t]={j:x/d for j,x in v.items()}
                break
            f=v[t]
            for j,x in pivots[t].items():
                v[j]=v.get(j,0)-f*x
                if not v[j]:
                    del v[j]
    return len(pivots)


def raising(term):
    out=Counter()
    for g,copies in enumerate(term):
        for j,word in enumerate(copies):
            for l,x in enumerate(word):
                if not x:
                    continue
                new=tuple(sorted(word[:l]+(x-1,)+word[l+1:]))
                block=tuple(sorted(copies[:j]+(new,)+copies[j+1:]))
                out[x,term[:g]+(block,)+term[g+1:]]+=1
    return out


def low_targets(dim,prefix,groups,bound):
    profiles=[]
    for d,m in groups:
        opts=[]
        for n in range(m+1):
            for tup in combinations_with_replacement(words(prefix,d),m-n):
                opts.append(((d,n),multidegree(prefix,sum(tup,()))))
        profiles.append(opts)
    result=Counter()
    for t in product(*profiles):
        keep=tuple(q for q,b in t if q[1])
        if sum(m for d,m in keep)>bound:
            continue
        rows=tuple(sorted((sum(c) for c in zip(*(b for q,b in t))),reverse=True))
        result.update(pieri(dim,keep,tuple(d for d in rows if d)))
    return result


def check(dim,prefix,groups,seen):
    original=product_schur(dim,groups)
    length=sum(m for d,m in groups)
    opts=[combinations_with_replacement(words(dim,d),m) for d,m in groups]
    columns=defaultdict(list)
    codes=set()
    for term in product(*opts):
        weight=multidegree(dim,sum((sum(b,()) for b in term),()))
        if weight not in original:
            continue
        profile=[]; remaining=[]
        for block in term:
            profile.append(tuple(w for w in block if max(w)<prefix))
            remaining.append(tuple(w for w in block if max(w)>=prefix))
        code=(tuple(profile),tuple(remaining))
        assert code not in codes
        codes.add(code)
        n=sum(map(len,remaining))
        columns[weight].append((n,raising(term)))
    seen["distinct specialized monomials"]+=len(codes)
    for nu,cols in columns.items():
        assert len(cols)-rank(c for k,c in cols)==original[nu]
    for bound in range(length):
        upper=low_targets(dim,prefix,groups,bound)
        for nu,cols in columns.items():
            low=[c for k,c in cols if k<=bound]
            high=[c for k,c in cols if k>bound]
            dim0=original[nu]
            # Rank of projection = total minus nullity on the other columns.
            x=dim0-len(high)+rank(high)
            y=dim0-len(low)+rank(low)
            tail=[{key:c for key,c in v.items() if key[0]>prefix} for v in high]
            tailbound=len(tail)-rank(tail)
            assert x<=upper[nu] and y<=tailbound and dim0<=x+y
            seen["rank comparisons"]+=1
            seen["both images nonzero"]+=bool(x*y)
            seen["sum exceeds original"]+=x+y>dim0
            seen["positive beyond first bound alone"]+=upper[nu]<dim0
            seen["positive beyond second bound alone"]+=tailbound<dim0
            seen["both projected ranks strictly between zero and full rank"]+=(0<x<dim0 and 0<y<dim0)


if __name__=="__main__":
    seen=Counter()
    for d in (3,4):
        for r in range(1,d):
            for groups in (((2,2),),((2,3),),((2,2),(2,1)),((3,2),(2,1)),
                           ((2,2),(2,2)),((3,1),(2,1),(2,1))):
                check(d,r,groups,seen)
    for key,v in sorted(seen.items()):
        print(key,v)
    assert seen["both images nonzero"] and seen["sum exceeds original"]
