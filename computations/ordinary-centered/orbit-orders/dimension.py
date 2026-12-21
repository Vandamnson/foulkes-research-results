"""Exact deletion and growth checks. No floating point log comparisons."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import prod
assert __debug__


def partitions(n,r,cap):
    if not r:
        if not n:
            yield ()
        return
    for h in range(min(cap,n), (n+r-1)//r-1,-1):
        for tail in partitions(n-h,r-1,h):
            yield (h,)+tail


@lru_cache(None)
def inv(i):
    return F(1,i)


@lru_cache(None)
def harmonic(d,n):
    return sum((inv(d+j) for j in range(1,n+1)),F())


def dimension(shape,n):
    num=den=1
    for i,j in combinations(range(n),2):
        num*=shape[i]-shape[j]+j-i
        den*=j-i
    assert num%den==0
    return num//den


def check(a,b,parts,exhaust):
    rows=parts+(0,)*(b-a)
    k=b-a
    N=sum(min(b,t) for t in rows)
    W=min(b,rows[b//2])
    cols=[sum(t>=j for t in rows) for j in range(1,W+1)]
    assert all(b//2<m<=a for m in cols)
    pairs=[(i,j,rows[i]-rows[j]+j-i) for i,j in combinations(range(b),2)]
    def cost(m):
        return sum((inv(D) for i,j,D in pairs if i<m<=j),F())
    R={m:cost(m) for m in set(cols)}
    # Harmonic sums give a rational lower bound for log(1+n/d).
    lower=sum(harmonic(b-1-i,rows[i]) for i in range(a))
    weighted=sum((R[m]/(b-m) for m in cols),F())
    assert weighted<=10*lower
    assert lower>=F(N,2*b)>=F(W,4)
    good=[i for i,m in enumerate(cols) if R[m]*W<=20*lower*(b-m)]
    assert 2*len(good)>=W
    groups={}
    for i in good:
        H=k
        while b-cols[i]>=2*H:
            H*=2
        groups.setdefault(H,[]).append(i)
    if W:
        assert max(len(group)*8*H for H,group in groups.items())>=W*k
    if not exhaust:
        return 0
    count=0
    before=dimension(rows,b)
    assert before>=dimension(rows,a)
    seen=set()
    for mask in range(1,1<<W):
        if mask & (mask>>1):
            continue
        removed=tuple(m for j,m in enumerate(cols) if (mask>>j)&1)
        if removed in seen:
            continue
        seen.add(removed)
        lengths=[sum(i<h for h in removed) for i in range(b)]
        after=dimension(tuple(v-l for v,l in zip(rows,lengths)),b)
        ratio=F(1)
        delta=F()
        for i,j,D in pairs:
            n=lengths[i]-lengths[j]
            assert 0<=2*n<=D
            if n:
                ratio*=F(D,D-n)
                # n/(D-n) bounds -log(1-n/D) from above.
                delta+=F(n,D-n)
        assert F(before,after)==ratio
        assert delta<=2*sum(R[m] for m in removed)
        count+=1
    return count


if __name__=="__main__":
    shapes=deletions=0
    for b in range(3,9):
        for a in range(1,b):
            for parts in partitions(a*b,a,a*b):
                if a>b//2 and parts[b//2]>0:
                    deletions+=check(a,b,parts,b<=7)
                    shapes+=1
    print("all shapes with tall columns, b=3..8",shapes)
    print("distinct nonempty deletion multisets per shape, b<=7, summed",deletions)
    # Include uneven tails and repeated heights concentrated near the diagonal.
    count=0
    for b in (10,20,31,60):
        for a in sorted({b-1,b-2,3*b//4}):
            for j in range(1,8):
                tail=tuple(sorted(((i*j+3)%b+1 for i in range(1,a)),reverse=True))
                check(a,b,(a*b-sum(tail),)+tail,False)
                count+=1
    print("larger shape checks",count)
