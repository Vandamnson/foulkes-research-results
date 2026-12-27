"""Small exhaustive patterns and larger compressed counts after column removal."""
from itertools import combinations_with_replacement,product
from random import Random
from collections import Counter
assert __debug__


def check(row):
    # Rows describe multiplicities of (s,t,positive flag,negative flag).
    def count(fn): return sum(n*fn(*slot) for slot,n in row.items())
    K=sum(row.values())
    ell=count(lambda s,t,i,j:i)
    r=count(lambda s,t,i,j:j)
    h=count(lambda s,t,i,j:s)
    v=count(lambda s,t,i,j:t)
    g=h-ell
    n=count(lambda s,t,i,j:t==1)
    B=count(lambda s,t,i,j:max(0,t-2))
    D=2*g+v-h-ell
    m=K-ell
    y=g-n
    J=D+ell-r
    L=2*m+ell-r
    assert D==2*m+y+B and D<=2*J and min(y,m,B,L)>=0
    low=row.get((2,1,1,1),0)
    high=row.get((1,2,1,1),0)
    assert low>=n-L and high>=K-n-L-m-y-B
    assert v-r-(K-n-L-m-y-B)==2*J-y
    # Maximum possible tails by Pieri.
    a=g-low
    b=v-r-high
    assert 0<=a<=J and 0<=b<=2*J
    assert K-low-high<=J
    assert a+b<=2*J-m
    # Each tail letter can prevent at most one removal.
    l1=max(0,low-a)
    l2=max(0,high-b)
    assert K-l1-l2<=3*J
    assert g-l1<=2*J and v-r-l2<=4*J
    assert count(lambda s,t,i,j:s==t+1)-l1<=2*J


if __name__=='__main__':
    shapes=[(s,t,i,j) for t in (1,2,3) for s in (range(t+2) if t>1 else [2])
            for i,j in product((0,1),repeat=2) if i<=s]
    n=0
    for k in range(1,5):
        for row in combinations_with_replacement(shapes,k):
            check(Counter(row))
            n+=1
    print("exhaustive column patterns",n)
    rng=Random(4708)
    for _ in range(12000):
        c=Counter({(2,1,1,1):rng.randrange(10**18),(1,2,1,1):rng.randrange(10**18)})
        for j in range(10):
            t=rng.randrange(1,200)
            s=2 if t==1 else rng.randrange(t+2)
            c[s,t,rng.randrange(min(s,1)+1),rng.randrange(2)]+=rng.randrange(10**10)
        check(c)
    print("compressed large patterns",12000)
