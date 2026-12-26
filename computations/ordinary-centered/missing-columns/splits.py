"""Test graph incidences in both directions and the degree estimates."""
from collections import Counter,defaultdict
from random import Random
from math import comb,prod
assert __debug__


def cutoff(M):
    a,b=0,8*M+1
    while a+1<b:
        mid=(a+b)//2
        if mid**3>=512*M**2: b=mid
        else: a=mid
    return b


def splits(row,U):
    k,*other=row
    if k<U: return
    forbidden=set(other)
    for s in range((k+3)//4,k//3):
        last=k-2*s-1
        if forbidden.intersection((s,s+1,last)): continue
        assert last>s+1>s>=2
        yield tuple(sorted((*other,s,s+1,last),reverse=True)),s


def parents(row,U):
    for s in set(row):
        if 4*s<U or row.count(s)!=1 or row.count(s+1)!=1: continue
        for t in set(row):
            if t<=s+1 or row.count(t)!=1: continue
            k=2*s+1+t
            if k>4*s or k<max(3*(s+1),U,row[0]): continue
            rest=tuple(x for x in row if x not in (s,s+1,t))
            yield (k,)+rest,s


def rows(M,cap):
    if M==0: yield ()
    for x in range(2,min(M,cap)+1):
        for t in rows(M-x,x): yield (x,)+t


def weight(row):
    # Dimension before extracting highest types, in two letters per alphabet.
    return prod(comb((k+1)**2+j-1,j) for k,j in Counter(row).items())


def small():
    count=ambiguous=0
    # Deliberately smaller cutoffs, solely to check the graph correspondence.
    for M in range(12,33):
        for U in (12,16):
            images=defaultdict(set)
            for row in rows(M,M):
                for child,s in splits(row,U):
                    assert weight(child)>=weight(row)
                    images[child].add((row,s))
                    count+=1
            for row in rows(M,M):
                assert images[row]==set(parents(row,U))
                ambiguous+=len(images[row])>1
    assert ambiguous>0
    print(count,"small edges checked both ways,",ambiguous,"ambiguous outputs")


def actual():
    rng=Random(24480)
    for M in (512,513,1000,4096,32768,125000):
        U=cutoff(M)
        assert (U-1)**3<512*M**2<=U**3
        total=inner=hits=0
        seen=set()
        for k in sorted({U,min(M,U+1),M//2,M}):
            if k<U: continue
            rest=[]
            left=M-k
            while left:
                x=rng.randint(2,min(k,left))
                if left-x==1: x=x+1 if x<k else x-1
                assert 2<=x<=k
                rest.append(x)
                left-=x
            row=(k,)+tuple(sorted(rest,reverse=True))
            n=0
            for child,s in splits(row,U):
                n+=1
                if n==1 or n%31==0:
                    incoming=set(parents(child,U))
                    assert (row,s) in incoming
                    assert len(incoming)*U**2<=12*M**2
                    hits+=1
                inner+=child[0]>=U
                assert sum(child)==M and child.count(s)==child.count(s+1)==1
                seen.add(child)
            assert n*U**2>=24*M**2 and 12*k*n>=k*k-24*k-132*M
            total+=n
        print("M U",M,U,"edges",total,"distinct",len(seen),"large destinations",inner,
              "reverse checks",hits)
    assert inner


if __name__=="__main__":
    small()
    actual()
