"""Realize the cyclic assignments on lists after removing symmetric groups."""
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'staged-lift'))
from core import det,point,basis
from math import prod
assert __debug__


def assign(d,remaining,e,m):
    p=[d+t-s for s,t in remaining]
    assert sum(p)+e==d*(len(p)+1)+m
    if d%2:
        C=[d+1 if t>s else d-1 for s,t in remaining]
        T=[d-1]*(2*d)
    else:
        C=[d-2 if x==d-1 else d for x in p]
        T=[d]*d
    delta=sum(C)%(2*d)
    for i,v in enumerate(C):
        a=min(v,delta)
        C[i]-=a
        delta-=a
    assert delta==0 and all(0<=v<=x and v%2==0 for v,x in zip(C,p))
    J=(sum(C)+sum(T))//(2*d)
    assert 2*d*J==sum(C)+sum(T)
    groups=[[] for _ in range(J)]
    t=0
    for j,count in enumerate(C+T):
        for _ in range(count//2):
            groups[t].append(j)
            t=(t+1)%J
    assert t==0
    k=len(p)
    for group in groups:
        colors=[j if j<k else k+(j-k)//(1+d%2) for j in group]
        assert len(set(colors))==len(group)==d
    R,r=divmod(sum(p)-sum(C)+e+sum(d-x for x in T),d)
    assert r==0 and R>=2*(d%2)
    if d%2: assert all(x==d-1 for x in T)
    else: assert all(x==d for x in T)
    return groups,R


def example(d):
    m=4*d
    # Remove a group of 4d low slots. Test all remaining high slots.
    row=[(1,2)]*(m+d)
    groups,R=assign(d,row,0,m)
    v=[point(d,j+1) for j in range(len(row))]
    if d%2: v.extend(y for x in basis(d) for y in (x,x))
    else: v.extend(point(d,j+1+len(row)) for j in range(d))
    values=[det(tuple(v[i] for i in g)) for g in groups]
    assert min(map(abs,values))>0
    print('dimension',d,'squares',len(groups),'smallest absolute determinant',
          min(map(abs,values)),'derivative powers',R)
    det.cache_clear()


if __name__=="__main__":
    rng=Random(547)
    count=0
    for d in range(2,18):
        for _ in range(100):
            m=4*d*rng.randrange(5)
            e=rng.randint(0,d)
            row=[(1,2)]*(m+d-e)
            for j in range(rng.randrange(25)):
                t=rng.randint(1,6)
                row.extend([(t+1,t),(1,2)])
            for j in range(rng.randrange(24)):
                t=rng.randint(2,12)
                row.append((t,t))
            rng.shuffle(row)
            assign(d,row,e,m)
            count+=1
    print("explicit assignments",count)
    for d in range(2,8): example(d)
