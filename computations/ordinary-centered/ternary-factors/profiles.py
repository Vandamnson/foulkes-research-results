"""Restricted raising matrices and integer schedules for Cap.md and Many.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from ternary import rank


def rows(b,n):
    if n==1:
        yield (b,)
    else:
        for j in range(b+1):
            for v in rows(b-j,n-1):
                yield (j,)+v


def cap(b,K,l,R):
    return max((l+1)*K+1,
               F(b,b-K)+l*b*sum(F(1,j) for j in range(b-K+1,b+1)),
               prod(1+F(R+l,R*j) for j in range(b-K,b)))


def columns(wt, words, l):
    for data in words:
        col=Counter()
        for i,w in enumerate(data):
            for j in range(l,len(wt)):
                if w[j]:
                    for h in range(l):
                        v=list(w)
                        v[j]-=1
                        v[h]+=1
                        col[(j,h,data[:i]+(tuple(v),)+data[i+1:])] += w[j]
        yield col


def raising(m,b,l,R):
    alphabet=list(rows(b,l+R))
    bank={}
    cut=[cap(b,K,l,R) for K in range(b)]
    for word in product(alphabet,repeat=m):
        wt=tuple(map(sum,zip(*word)))
        if sorted(wt,reverse=True)!=list(wt):continue
        t=sum(wt[l:])
        largest=max(sum(w[l:]) for w in word)
        # Use the cross-block raises alone, on dominant weights.
        for j in range(largest):
            if t<cut[j]:
                bank.setdefault((wt,j),[]).append(word)
    for (wt,K),words in bank.items():
        r=rank(columns(wt,words,l))
        assert r==len(words),(m,b,l,R,wt,K,r,len(words))
    print("m,b,l,R",m,b,l,R,"matrices",len(bank),
          "full column ranks",sum(map(len,bank.values())))


def schedule(a,b,n,M,D,k0,slots):
    m=n+16*M+D
    J=a//8
    d=b-a
    assert a>=8*n+16*D+128*M and b>=2*m*m and d>=0 and 0<=k0<=D
    assert len(slots)==a-m and sum(slots)+m*k0<=M*a
    assert max(slots)<=a-n-16*M
    s=sorted(slots,reverse=True)
    w=max(2*M,sum(k>J for k in s))
    assert 2*M<=w<8*M and s[-J]<=2*M
    s=s[:w]+s[-J:]+s[w:-J]
    flags=set()
    pp=d+n
    for i,k in enumerate(s,1):
        assert b-k>=pp
        jump=1+(i<=w)
        pp+=jump
        r=a-i
        c=b-k-pp+2
        h=r-c
        if jump==2:
            assert c>=0
            flags.add("two")
        else:
            assert c>=1 and h>=1 and pp-2>h
            if r>=3*h+1:
                flags.add("transfer")
            else:
                assert pp-2>=comb(2*h+2,2)
                flags.add("interpolate")
    v=n+w+k0
    assert v<=m and b-k0>=(v+1)**2-3 and pp==b-k0-m+v
    return flags


if __name__=="__main__":
    for pars in [(4,5,1,1),(4,3,1,2),(4,3,2,1),(4,2,2,2),(5,2,3,1)]:
        raising(*pars)
    total=0
    flags=set()
    for n in range(3,13):
        for M in range(1,5):
            for D in (0,1,4,8):
                m=n+16*M+D
                B=2*m*m
                for a,b in [(8*n+16*D+128*M,B),(B,B),(B+1,B+8)]:
                    K=a-n-16*M
                    for k0 in sorted(set([0,D])):
                        budget=M*a-m*k0
                        if budget<0:continue
                        options=[a//8+1] if a>5000 else [K,a//8+1,8*M,2*M,1]
                        for size in options:
                            count=min(a-m,budget//size)
                            slots=[size]*count+[0]*(a-m-count)
                            if count<a-m:slots[-1]=budget-count*size
                            flags.update(schedule(a,b,n,M,D,k0,slots))
                            total+=1
    print("many-row schedules",total,"branches",sorted(flags))
