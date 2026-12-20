"""Rank certificates with unrestricted high slot and checks outside the bounds."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb, isqrt
from signature import powers, add, weight, inverse, factor, insert, pair
from reverse import reverse

assert __debug__
prime=10009
assert all(prime%j for j in range(2,isqrt(prime)+1))


def L(u,T):
    # Work in the full output space, retaining every term outside the input.
    ans=Counter({(u,T):factor(len(T))})
    for i,v in enumerate(T):
        for (p,q),c in inverse(u,v).items():
            s,N=insert(q,T[:i]+T[i+1:])
            if s:
                ans[p,N]+=(-1)**i*s*c
    return {row:c%prime for row,c in ans.items() if c%prime}


def rank(columns):
    pivots={}
    for col in columns:
        while col:
            index=min(col)
            if index not in pivots:
                r=pow(col[index],-1,prime)
                pivots[index]={z:(c*r)%prime for z,c in col.items()}
                break
            r=col[index]
            for z,c in pivots[index].items():
                v=(col.get(z,0)-r*c)%prime
                if v:
                    col[z]=v
                else:
                    col.pop(z,None)
    return len(pivots)


def test(a,h,kind,t=None):
    B=powers(h,a-1)
    if kind=="separation":
        K=[v for v in B if v[-1]==a-1 or next(z for z in v if z)%2==0]
    elif kind=="multiplication":
        K=[]
        seen=set()
        for v in B:
            terms={add(e,v) for e in powers(h,1)}
            if terms.isdisjoint(seen):
                K.append(v)
                seen.update(terms)
        assert len(seen)==h*len(K)
    else:
        assert kind=="power" and 3*t<=a
        K=[v for v in B if sum(v[1:])<=t]
    groups=defaultdict(list)
    for T in combinations(K,a):
        w=weight(T)
        for u in powers(h,a):
            groups[add(w,u)].append((u,T))
    r=sum(rank(L(u,T) for u,T in items) for items in groups.values())
    n=comb(len(K),a)*len(powers(h,a))
    assert n==r>0 and factor(a)%prime
    print(kind,"a h =",a,h,"dim K",len(K),"columns",n,
          "rank mod",prime,r)


def reversal(a):
    # On W with three letters, all antisymmetric pairs of x-free monomials.
    # Test that differentiation by x(u) gives zero on every such inverse.
    B=[(0,)+v for v in powers(3,a-1)]
    assert len(B)>=a+1
    for u,v in combinations(B,2):
        assert pair(u,v,a-1)==pair(v,u,a-1)
    print("sign reversal a",a,"pairs",comb(len(B),2))


def density(h):
    d=h
    total=comb(d+h-1,d)
    # Partition by the position and value of the first positive exponent.
    size=1+sum(comb(d-r+j-1,j-1) for j in range(1,h)
               for r in range(2,d+1,2))
    if h<=7:
        assert size==sum(v[-1]==d or next(z for z in v if z)%2==0
                         for v in powers(h,d))
    return size/total


if __name__=="__main__":
    for a,h in [(3,4),(4,3),(4,4)]:
        test(a,h,"separation")
    test(4,4,"multiplication")
    for a,h,t in [(3,3,1),(3,5,1),(4,5,1),(6,4,2)]:
        test(a,h,"power",t)
    for a in [5,7,9]:
        reversal(a)
    assert not reverse((1,0,0),tuple(sorted(((2,0,0),(1,1,0),(0,2,0),(1,0,1)))))
    print("Verified nonzero input in the full kernel at a=3 on three letters.")
    for h in [3,4,5,6,7,20,50,100,200]:
        print("h = d =",h,"fraction of forms",format(density(h),".7f"))
