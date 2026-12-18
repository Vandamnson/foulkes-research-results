"""Exact balanced moment tests and a finite search for an increase of convex order."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-flags'))
from check import branch,ordered,info,dim,pts
assert __debug__


@cache
def coordinate(x):
    values=Counter()
    for y in branch(x):
        values[sum(x)-sum(y)]+=dim(y)
    return {k:Q(v,dim(x)) for k,v in values.items()}


def test(x,d):
    n=len(x)
    weights=coordinate(x)
    mixture=Counter()
    K=ordered(x,d)
    for y in branch(x):
        if sum(y)!=(n-1)*d:
            continue
        p=Q(ordered(y,d),K)
        for k,v in coordinate(y).items():
            mixture[k]+=v*p
    assert sum(mixture.values())==sum(weights.values())==1
    for h in (1,2,3):
        lhs=sum(mixture[k]*(k-d)**h for k in mixture)
        rhs=sum(weights[k]*(k-d)**h for k in weights)
        assert lhs==(1-Q(h*(h-1),n*(n-1)))*rhs
    delta=Q(0)
    tail=Q(0)
    cuts=0
    for j in range(x[0],0,-1):
        tail+=weights.get(j,0)-mixture[j]
        delta+=tail
        if j>1:
            cuts+=1
            if delta<0:
                return cuts,1
    assert delta==0
    return cuts,0


if __name__=='__main__':
    labels=cuts=increases=0
    for n in range(3,9):
        for d in range(1,min(6,29//n+1)):
            for x in pts(n*d,n*d,n):
                if x[-1]: continue
                c,e=test(x,d)
                cuts+=c
                increases+=e
                labels+=1
    print('First three centered moments:',labels,'labels')
    print('Convex order search:',cuts,'integer cuts,',increases,'violating labels')

