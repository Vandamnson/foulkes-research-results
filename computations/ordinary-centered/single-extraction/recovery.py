"""Direct rank test of the local recovery implication, with no divided equations."""
from itertools import product
from collections import Counter
from fractions import Fraction as Q
from math import prod
from cost import D,matrix
assert __debug__


def profiles(n,total):
    if n==0:
        if total==0:
            yield ()
        return
    for i in range(total+1):
        for t in profiles(n-1,total-i):
            yield (i,)+t


def inputs(p,ds,b,tot):
    # Symmetry on the p marks only. The remaining positions are ordered.
    def lists(n,total,low=0):
        if n==0:
            if total==0:
                yield ()
            return
        for i in range(low,total//n+1):
            for t in lists(n-1,total-i,i):
                yield (i,)+t
    for v in range(tot+1):
        for m in lists(p,v):
            if max(m,default=0)>b:
                continue
            for outside in profiles(len(ds),tot-v):
                if all(t<=d for t,d in zip(outside,ds)):
                    yield m+outside


def falling(v,k):
    return prod(range(v-k+1,v+1))


def column(P,degrees,p,g):
    # Unnormalized transfers followed by averaging. Aggregate in orbit bases.
    states={((),(0,)*g):1}
    for v,d in zip(P,degrees):
        more=Counter()
        for mask in product((0,1),repeat=g):
            k=sum(mask)
            weight=falling(v,k)*falling(d-v,g-k)
            if not weight:
                continue
            for (old,new),coeff in states.items():
                rs=tuple(x+y for x,y in zip(new,mask))
                more[old+(v-k,),rs]+=coeff*weight
        states=more
    out=Counter()
    for (old,new),coeff in states.items():
        inside=tuple(sorted(old[:p]+new))
        if inside[g-1]==0:
            out[old[p:],inside[g:]]+=coeff
    return out


def add(row,pivots):
    row={k:Q(c) for k,c in row.items() if c}
    while row:
        k=min(row)
        c=row[k]
        if k not in pivots:
            pivots[k]={j:v/c for j,v in row.items()}
            return True
        for j,v in pivots[k].items():
            d=row.get(j,0)-v*c
            if d:
                row[j]=d
            else:
                row.pop(j,None)
    return False


def check(p,g,ds,cap):
    a=p+len(ds)
    b=a+g
    q=g+D(p,g)
    degrees=(b,)*p+ds
    assert matrix(a,g,p) and min(degrees)>=q
    need=lambda P: all(v+q<=d for v,d in zip(P,degrees))
    count=rank=essential=blocks=singular=0
    for total in range(cap+1):
        pivots={}
        cols=sorted(inputs(p,ds,b,total),key=need)
        assert all(P[:p]==tuple(sorted(P[:p])) for P in cols)
        assert len(set(cols))==len(cols)
        if not any(map(need,cols)):
            continue
        blocks+=1
        for P in cols:
            added=add(column(P,degrees,p,g),pivots)
            if need(P):
                essential+=1
                assert added
        singular+=len(pivots)<len(cols)
        count+=len(cols)
        rank+=len(pivots)
    assert essential>1
    print("a p g outside q cap",a,p,g,ds,q,cap)
    print("blocks singular columns rank recovered",blocks,singular,count,rank,essential)


if __name__=="__main__":
    for args in ((1,1,(3,4),4),(1,2,(4,5,5),6),(2,1,(6,6,7,7),4),
                 (2,1,(7,)*5,5),(2,1,(8,8,8,8),8),(2,2,(8,)*6,4),(3,1,(10,)*7,3)):
        check(*args)
