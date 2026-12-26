"""Fixed-space losses for triples of neighboring sizes at roots of unity."""
from collections import Counter
from itertools import combinations,combinations_with_replacement
from math import comb


def loss(hist,j,ratio,m):
    # Row eigenvalues and the core ratio are exponents modulo m.
    # Allow a separate scalar on each of the three sectors.
    counts = Counter()
    for a,c in hist.items():
        for b in range(j+1):
            counts[(a+b*ratio)%m] += c
    return sum(counts.values())-max(counts.values())


def test(k):
    checks=0
    margin=[10**6,10**6]
    for m in range(2,6):
        for x in combinations_with_replacement(range(m),k):
            J=sum(i!=j for i,j in combinations(x,2))
            hist=[Counter(sum(y)%m for y in combinations(x,i)) for i in range(k+1)]
            for r in range(m):
                if J==r==0:
                    continue
                for h in range(2,k-1):
                    if k%2 and min(h,k-h)==2:
                        continue
                    miss=sum(loss(hist[h-2+i],i,r,m) for i in (0,2,4))
                    cost=2*J+2*(r!=0)
                    assert miss>cost,(k,m,x,h,r,miss,cost)
                    margin[r!=0]=min(margin[r!=0],miss-cost)
                    checks+=1
            if J:
                for i in range(2,k-1):
                    lhs=comb(k,i)-max(hist[i].values())
                    assert lhs*k*(k-1)>=J*comb(k,i)
                    if i in (2,k-2):
                        assert 2*lhs>J
    return checks,margin


if __name__=="__main__":
    for k in range(6,11):
        checks,margin=test(k)
        print("k",k,"tests",checks,"minimum margins scalar and nonscalar core",*margin)
