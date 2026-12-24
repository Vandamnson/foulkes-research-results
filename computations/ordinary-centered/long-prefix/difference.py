"""Test the finite interval via a graded exterior recurrence and ordinary cycle traces."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product, permutations
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'common-roots'))
from full import ordinary
from cluster import parts
assert __debug__


def conv(v,l,r):
    # Multiply by the partition factors with indices l through r.
    v=list(v)
    for i in range(l,r+1):
        for j in range(i,len(v)):
            v[j]+=v[j-i]
    return v


@cache
def raw(r,w,D):
    # Exterior Newton recurrence in the later variables.
    if not r:
        return (int(not sum(w)),)+(0,)*D
    if sum(w)<r:
        return (0,)*(D+1)
    total=[0]*(D+1)
    for l in range(1,r+1):
        temp=[0]*(D+1)
        for u in product(*(range(x//l+1) for x in w)):
            if any(u):
                old=raw(r-l,tuple(sorted((x-l*y for x,y in zip(w,u)),reverse=True)),D)
                for j,m in enumerate(old):
                    temp[j]+=m
        for j,m in enumerate(conv(temp,l,l)):
            total[j]+=(-1)**(l-1)*m
    assert all(m>=0 and m%r==0 for m in total)
    return tuple(m//r for m in total)


@cache
def mult(r,gamma,D):
    ans=[0]*(D+1)
    for p in permutations(range(len(gamma))):
        w=tuple(x+p[j]-j for j,x in enumerate(gamma))
        if min(w)<0:
            continue
        sign=(-1)**sum(i>j for a,i in enumerate(p) for j in p[a+1:])
        for j,m in enumerate(raw(r,tuple(sorted(w,reverse=True)),D)):
            ans[j]+=sign*m
    assert all(0<=u<=v for u,v in zip([0]+ans,ans))
    return tuple(ans)


@cache
def spectrum(H,gamma,s,t):
    length=40
    total=[0]*(length+1)
    first=10**9
    for r in range(1,min(H,sum(gamma))+1):
        D=mult(r,gamma,length)
        v=[x-y for x,y in zip(D,(0,)+D)]
        offset=comb(H-r,2)
        if not any(v):
            continue
        first=min(first,s+1+offset+next(i for i,x in enumerate(v) if x))
        more=conv(conv(v,1,s+r),1,t)
        less=conv(conv(v,1,t+r),1,s)
        assert all(x>=y for x,y in zip(more,less))
        for j in range(offset,length+1):
            total[j]+=more[j-offset]-less[j-offset]
    assert all((x>0)==(j>=first) for j,x in enumerate(total))
    return tuple(total)


def costs(p,H):
    # Generate the H+1 cheapest points with a heap.
    from heapq import heappush,heappop
    v=(0,)*len(p)
    seen={v}
    heap=[(0,v)]
    seq=[]
    for _ in range(H+1):
        h,v=heappop(heap)
        seq.append(h)
        for j,x in enumerate(p):
            u=v[:j]+(v[j]+1,)+v[j+1:]
            if u not in seen:
                seen.add(u)
                heappush(heap,(h+x,u))
    return sum(seq[:-1]),seq[-1]


def main():
    stats=Counter()
    samples=[]
    checked=set()
    outside=[]
    multi=set()
    for H in range(3,10):
        for q in range(1,6):
            for gamma in parts(q):
                k=len(gamma)+2
                if k>H or q+H-2>11:
                    continue
                tail=tuple(x+1 for x in gamma)+(1,)*(H-k)
                prices={(i,)*len(gamma) for i in (1,2,3,4,H-1,Q(5,2),Q(7,2))}
                prices.add(tuple(max(1,H-q-x) for x in gamma))
                prices.add(tuple(i+2 for i in range(len(gamma))))
                criteria=[]
                for p in sorted(prices):
                    om,next_cost=costs((1,)+p,H)
                    start=om-sum(x*y for x,y in zip(gamma,p))
                    criteria.append((start,min(next_cost,p[0])))
                for s,t in ((0,1),(0,2),(1,2),(1,3),(2,3)):
                    a,b=H+s,H+t
                    S=ordinary(a,b,tail)
                    T=ordinary(b,a,tail)
                    pred=spectrum(H,gamma,s,t)
                    for B in range(tail[0],min((a*b-sum(tail))//2,41)+1):
                        found=[B-1-start for start,u in criteria if 0<=B-1-start<s+u]
                        if not found:
                            if (not outside and any(B-1-start==s+u for start,u in criteria)
                                    and T[B]-T[B-1]-S[B]+S[B-1]!=pred[B-1]):
                                outside.append((a,b,B,tail,S[B]-S[B-1],T[B]-T[B-1],pred[B-1]))
                            continue
                        source=S[B]-S[B-1]
                        target=T[B]-T[B-1]
                        assert target-source==pred[B-1],(H,gamma,s,t,B,source,target,pred[B-1])
                        checked.add((a,b,tail,B))
                        stats["fractional excess"]+=any(x%1 for x in found)
                        stats["larger than first excess with positive gap"]+=min(found)>s+1 and target>source
                        stats["strict"]+=target>source
                        if target>source:
                            for u in range(1,min(H,q-1)+1):
                                m=B-1-comb(H-u,2)-(s+1)
                                if m>=0 and mult(u,gamma,40)[m]:
                                    multi.add((a,b,tail,B))
                        stats["positive source"]+=source>0
                        stats["three or more later coordinates"]+=k>=5
                        if target-source>=4 and len(samples)<4:
                            samples.append((a,b,B,tail,source,target))
    print("different legal labels",len(checked))
    for k,v in sorted(stats.items()):
        print(k,v)
    print("examples (a,b,B,tail,S,T)",samples)
    print("strict labels using later degrees above one",len(multi))
    print("outside test at equality (a,b,B,tail,S,T,formula)",outside)
    assert min(stats.values())>0 and multi and outside


if __name__=="__main__":
    main()
