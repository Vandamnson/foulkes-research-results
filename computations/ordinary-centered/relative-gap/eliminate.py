"""The vector translation kernel and elimination in (31) for one vector letter."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"capped-growth"))
from cohomology import rank
assert __debug__


def profiles(levels,p,b,low=0):
    if not levels:
        return ((),) if p==0 else ()
    i=levels[0]
    return (((i,k),)+row for k in range(max(low,2-i),min(p,b-i)+1)
            for row in choices(levels[1:],p-k,b,k if len(levels)>1 and i==levels[1] else 0))


@cache
def choices(levels,p,b,low=0):
    return tuple(profiles(levels,p,b,low))


def derivative(row):
    ans=Counter()
    for r,(i,k) in enumerate(row):
        if k and i+k>2:
            other=tuple(sorted(row[:r]+((i,k-1),)+row[r+1:]))
            ans[other]+=k
    return ans


def kernel(levels,p,b):
    v=choices(levels,p,b)
    return len(v)-rank(derivative(w) for w in v)


def check():
    counts=Counter()
    for a in (4,5,6,7):
        b=(3*a+1)//2
        t=1
        J=1
        L=a-1
        n=L+t+2*J
        for p in (1,2,3,4):
            seen=set()
            for v in range(2,L+2):
                for levels in combinations_with_replacement(range(b+1),v):
                    u=levels[-1]
                    if u<=b-J-t:
                        continue
                    m=sum(levels)+n+1-v
                    if 2*m>a*a+2*b:
                        continue
                    free=b+p
                    left=kernel(levels,p,b)
                    mid=kernel(levels,p,free)
                    others=choices(levels[:-1],p,free)
                    right=len(others)
                    assert 0<=left<=mid<=right
                    counts["fixed lists"]+=1
                    counts["positive capped kernels"]+=left>0
                    counts["strict cap losses"]+=left<mid
                    if levels[-2]!=u:
                        assert mid==right
                        counts["unique maxima"]+=1
                    elif mid<right:
                        counts["strict tied maxima"]+=1
                    for row in others:
                        out=tuple(sorted((i-(k==0),k) for i,k in row))
                        d=sum(k>0 for i,k in out)
                        s=sum(i for i,k in out)
                        assert s==m-n+d-u<=m-a-1-(L+1-d+t)
                        assert all(0<=i<=b and i+k>0 and (i,k)!=(0,1) for i,k in out)
                        key=(u,((0,0),)*(L+2-v)+out)
                        assert key not in seen
                        seen.add(key)
                        counts["inverse records"]+=1
    assert min(counts.values())>0 and counts["strict tied maxima"]
    for k in sorted(counts):
        print(k,counts[k])


if __name__=="__main__":
    check()
