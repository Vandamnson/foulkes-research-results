"""Tableau multiplicities from two independent positive counts, and partition growth."""
from collections import Counter
from functools import lru_cache
from math import isqrt


assert __debug__


def partitions(n,maximum):
    if n==0:
        yield ()
    else:
        for k in range(min(maximum,n),0,-1):
            for tail in partitions(n-k,k):
                yield (k,)+tail


@lru_cache(None)
def p(m,v):
    if v<0:
        return 0
    if v==0:
        return 1
    if not m:
        return 0
    return p(m-1,v)+p(m,v-m)


def rows(shape):
    # Row word of a standard tableau.
    if not shape:
        yield ()
        return
    for j,x in enumerate(shape):
        if j+1<len(shape) and shape[j+1]==x:
            continue
        small=shape[:j]+((x-1,) if x>1 else ())+shape[j+1:]
        for old in rows(small):
            yield old+(j,)


def comaj(word):
    return sum(len(word)-j for j in range(1,len(word)) if word[j]>word[j-1])


def semistandard(shape,limit):
    # Direct filling of a Young diagram, counting weights by sum of entries.
    count=Counter()
    cells=[(j,k) for j,n in enumerate(shape) for k in range(n)]
    values={}

    def fill(idx,total):
        if idx==len(cells):
            count[total]+=1
            return
        j,k=cells[idx]
        lo=max(values.get((j,k-1),0),values.get((j-1,k),-1)+1)
        for x in range(lo,limit-total+1):
            values[j,k]=x
            fill(idx+1,total+x)
    fill(0,0)
    return count


weights=0
extensions=0
for m in range(1,9):
    for shape in partitions(m,m):
        exact=semistandard(shape,14)
        shifts=[]
        for word in rows(shape):
            n=comaj(word)
            old=comaj(word[:-1])
            assert 0<=n-old<=isqrt(2*old)+1
            extensions+=1
            shifts.append(n)
        for v in range(15):
            assert exact[v]==sum(p(m,v-n) for n in shifts)
            weights+=1
print("comajor weights",weights,"corner steps",extensions)

tests=0
for B in (100,400,640,900,1600,2500):
    for m in (1,3,7,11,20,40,70,140,200):
        vector=[0]*(2*B+1)
        vector[0]=1
        for size in range(1,m+1):
            for s in range(size,2*B+1):
                vector[s]+=vector[s-size]
        W=16*isqrt(B)+(16*B+m-1)//m
        assert min(m,W//2)*W>=16*B
        for s in range(W,2*B+1):
            assert vector[s]>=4*vector[s-W]
            tests+=1
print("restricted partition growth tests",tests)
