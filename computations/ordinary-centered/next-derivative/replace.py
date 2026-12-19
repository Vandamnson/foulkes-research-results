"""Two or three quadratic positions, two equal high degrees, and the ensuing strips."""
from itertools import combinations_with_replacement,combinations
from collections import Counter
from math import comb
from detect import Eliminate,P

def low(r,k,y):
    # Symmetry between the r-k singletons and separately among k double
    # positions. The donor's y letters occupy a uniformly chosen subset.
    def entry(a,b):
        row=Counter()
        for t in range(k+1):
            if not 0<=a-t<=r-k:continue
            for S in combinations(range(k),t):
                v=tuple(sorted(int(i<b)+int(i in S) for i in range(k)))
                row[(a-t,v)]+=comb(r-k,a-t)
        return row
    ambient={(y-sum(v),v) for v in combinations_with_replacement(range(3),k)
                          if 0<=y-sum(v)<=r-k}
    A=Eliminate()
    for b in range(k+1):
        if not 0<=y-b<=r:continue
        col=entry(y-b,b)
        assert set(col)<=ambient
        A.add(col)
    return len(ambient),len(A.rows)

def interlaces(x,y):
    return all(i>=j>=l for i,j,l in zip(x,y,x[1:]+(0,)))

def check(p):
    r=p-2
    k=2+r%2
    d=(r+2-k)//2
    assert d>=3 and 2*d+k==r+2
    assert 2*(-1)**d!=0
    lowprev=low(r,k,k-1)
    ambient,rank=low(r,k,k)
    assert (ambient-lowprev[0],rank-lowprev[1])==(2,1)
    assert interlaces((p,p-2),(r,k)) and 2*p-2==r+k+2*d
    count=0
    for B in (p-2,p-1):
        for C in range(p-1):
            shape=(3*p-1-B-C,B,C)
            assert interlaces(shape,(p-1,p-2))
            assert interlaces(shape,(p,p-2))
            count+=1
    return k,d,ambient,rank,count

if __name__=='__main__':
    print('prime',P)
    print('p double-count high-degree ambient-weight image-weight strips')
    total=0
    for p in range(9,513):
        vals=check(p)
        if p<=14 or p>=511:print(p,*vals)
        total+=vals[-1]
    print('p=9..512 multiplicity and strip checks',total)
