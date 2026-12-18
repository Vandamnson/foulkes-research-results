"""Test the entire block map in the capped quotient, including mixed profiles."""
from collections import Counter
from itertools import product
from math import comb
from quotient import Eliminate,P,profiles
from increments import ordinary,weight
from functools import cache

def eligible(n,extra):
    d=[sum(v) for v in extra]
    return n-2*len(d)-sum(j%2 for j in d)>=max([0]+[j-j%2 for j in d])

@cache
def inputs(n,a,D,unrestricted=False):
    for_x=[[] for _ in range(D+1)]
    for l in range(min(D//2,n//2)+1):
        for X in range(D+1):
            for v in profiles(l,a-1,X,D-X):
                if min(map(sum,v),default=2)<2 or (D>n-1 and not unrestricted and not eligible(n,v)):continue
                for_x[X].append(v)
    return for_x

def relation(n,a,x,y):
    basis=profiles(n,a,x,y)
    index={v:i for i,v in enumerate(basis)}
    e=Eliminate()
    for i,j in [(0,1),(1,0)]:
        for old in profiles(n,a,x-i,y-j):
            row=Counter()
            for t,(u,v) in enumerate(old):
                if u+v<a:
                    m=tuple(sorted(old[:t]+((u+i,v+j),)+old[t+1:]))
                    row[index[m]]+=1
            e.add(row)
    return index,e

def test(n,a,D,y,unrestricted=False):
    x=n+D-y
    index,e=relation(n,a,x,y)
    assert (n-1)*a>=2*(x+y)
    def total(r):
        return sum(ordinary(r,a,tuple(filter(None,(r*a-x-y,x+y-i,i))))
                   for i in range(y+1))
    q=len(index)-len(e.rows)
    assert q==total(n)-total(n-1)
    count=odd=last=lost=0
    for X,words in enumerate(inputs(n,a,D,unrestricted)):
        b=x-X
        if not 0<=b<=n:continue
        for v in words:
            # Multiply a symmetric tensor of n singletons with b first
            # letters by the orbit sum of the extra powers on the sites.
            col=Counter()
            l=len(v)
            for subset in product((0,1),repeat=l):
                left=b-sum(subset)
                if left<0 or left>n-l:continue
                main=tuple((u+t,w+1-t) for (u,w),t in zip(v,subset))
                m=tuple(sorted(main+((1,0),)*left+((0,1),)*(n-l-left)))
                col[index[m]]+=comb(n-l,left)
            if not e.add(col):
                assert unrestricted,(n,a,D,y,v)
                lost+=1
            count+=1
            ds=[sum(z) for z in v if sum(z)%2]
            odd+=bool(ds)
            last+=bool(ds and n-2*l-len(ds)==max(ds)-1)
    if unrestricted:return count,lost
    assert count<=q
    return len(index),q,count,odd,last

if __name__=='__main__':
    print('prime',P)
    print('a n D weights ambient quotient inputs with-odd borderline')
    for a,n,D in [(5,6,4),(6,7,5),(7,8,6),(8,9,7),(9,10,8),
                  (10,11,9),(11,12,10),(5,9,6),(6,10,8),(7,11,9),(5,6,5),(6,7,6),(7,8,7),(8,9,8),
                  (9,10,9),(10,11,10),(5,5,4)]:
        rows=[test(n,a,D,y) for y in range((n+D)//2+1)]
        print(a,n,D,len(rows),*(sum(c) for c in zip(*rows)),flush=True)
        profiles.cache_clear();weight.cache_clear()
