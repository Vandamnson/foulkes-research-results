"""Apply the signed derivations before sorting the singleton variables."""
from itertools import combinations, combinations_with_replacement as words
from math import factorial,prod
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


all5=tuple(range(5))
pairs=list(combinations(all5,2))


def apply(sites,j=0,top=0):
    # Site 0 is the added top site. A second hit there cannot give four singles.
    if j==5:
        q=[a[0] for a in sites[1:]]
        if len(set(q))<4: return Counter()
        i,=set(all5)-set(q)
        r,=set(all5)-set(sites[0])
        sign=(-1)**sum(q[a]>q[b] for a,b in combinations(range(4),2))
        return Counter({(i,r):sign})
    ret=Counter()
    for k,A in enumerate(sites):
        if j not in A or (k==0 and top) or (k and len(A)==1): continue
        sign=(-1)**(sum(map(len,sites[:k]))+A.index(j))
        new=sites[:k]+(tuple(x for x in A if x!=j),)+sites[k+1:]
        for pos,c in apply(new,j+1,top or k==0).items():
            ret[pos]+=sign*c*(1 if k else 4)
    return ret


def pf(i):
    a,b,c,d=[x for x in all5 if x!=i]
    return {((a,b),(c,d)):(-1)**i,((a,c),(b,d)):-(-1)**i,((a,d),(b,c)):(-1)**i}


def test():
    co=Counter()
    for i in all5:
        for j in all5:
            for x,s in pf(i).items():
                for y,t in pf(j).items():
                    co[tuple(sorted(x+y)),i,j]+=s*t
    factors={}
    used=0
    for w in words(pairs,4):
        got=apply((all5,)+w)
        fac=prod(factorial(c) for c in Counter(w).values())
        for i in all5:
            for j in all5:
                target=fac*co[w,i,j]
                c=got[i,j]
                assert abs(c)==4*abs(target)
                if target:
                    f=c//target
                    assert f==factors.setdefault((i,j),f)
                    used+=1
    assert len(factors)==25 and all(v==4*(-1)**(i+j) for (i,j),v in factors.items())
    print("nonzero evaluations",used)
    print("ratios by omitted singleton and omitted top position")
    for i in all5: print(*(factors[i,j] for j in all5))


def leading():
    A={(0,1),(2,3)}
    terms=list(combinations(all5,3))
    assert rank([{t:(-1)**t.index(j) for t in terms if j in t and
                  tuple(i for i in t if i!=j) in A} for j in all5])==5
    for e in range(7):
        assert min(sum(0 in t for t in w) for w in combinations(terms,e))==max(0,e-4)
    print("order-lowering rank 5 and triple incidence minima through e=6")


if __name__=="__main__":
    leading()
    test()
