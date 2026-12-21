"""Exact matrices for Lemma 3, built directly by moving letters on monomials."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb
assert __debug__


def splits(total,n):
    if n==1:
        yield (total,)
    else:
        for i in range(total+1):
            for tail in splits(total-i,n-1):
                yield (i,)+tail


def image(donors,receiver,q,order):
    """Use binomial transfers, differing by a nonzero q! per donor."""
    states={((),receiver):1}
    for donor in donors:
        nxt=defaultdict(int)
        for moved in splits(q,len(donor)):
            left=tuple(a-b for a,b in zip(donor,moved))
            if min(left)<0:
                continue
            mult=1
            for a,b in zip(donor,moved):
                mult*=comb(a,b)
            for (prev,r),co in states.items():
                new=tuple(a+b for a,b in zip(r,moved))
                if sum(new[1:])<=order:
                    nxt[prev+(left,),new]+=mult*co
        states=nxt
    return dict(states)


def pivot_column(col,pivots):
    col={key:Q(v) for key,v in col.items()}
    while col:
        pivot=min(col)
        a=col[pivot]
        if pivot not in pivots:
            pivots[pivot]={key:v/a for key,v in col.items()}
            return True
        for key,v in pivots[pivot].items():
            val=col.get(key,0)-a*v
            if val:
                col[key]=val
            else:
                col.pop(key,None)
    return False


def check(ds,w,k,q,v):
    u=v+(k-1)*q
    n=min(ds)
    limit=k*(n+1-v)-q*comb(k+1,2)
    assert n>=v+k*q and len(ds)>=k
    pivots={}
    count=0
    for donors in product(*(list(splits(d,w)) for d in ds)):
        if any(sum(sum(row[1:]) for row in sub)>=limit for sub in combinations(donors,k)):
            continue
        for receiver in splits(v,w):
            count+=1
            assert pivot_column(image(donors,receiver,q,u),pivots)
    assert len(pivots)==count
    print("degrees width k q v order limit rank",ds,w,k,q,v,u,limit,count)
    return count


def cutoff():
    # At v=0, q=1, k=2 two degree-three donors may have transverse
    # counts (3,0), below the strict threshold 5. Order zero misses them.
    donors=((0,3),(3,0))
    assert not image(donors,(0,0),1,0)
    assert image(donors,(0,0),1,1)
    # An initial receiver may require its full v orders.
    assert not image(((4,0),),(0,3),1,2)
    assert image(((4,0),),(0,3),1,3)
    # With two degree-one donors the boundary at k=1 includes the
    # alternating tensor, killed by full transfer to an empty receiver.
    assert image(((0,1),(1,0)),(0,0),1,2)==image(((1,0),(0,1)),(0,0),1,2)
    print("two shorter-cutoff losses and one equality loss verified")


if __name__=="__main__":
    cases=[((3,3),2,2,1,0),((4,5,4),2,2,2,0),((6,6,6),2,3,2,0),
           ((4,5,4),2,3,1,1),((6,7),2,2,2,2),((6,6),2,2,3,0),
           ((3,4),3,2,1,0),((4,4),3,2,1,1),((4,4),3,2,2,0),
           ((3,3,3),3,2,1,1),((3,3,3),3,3,1,0),((4,5),4,2,1,1)]
    print("full rank columns",sum(check(*case) for case in cases))
    cutoff()
