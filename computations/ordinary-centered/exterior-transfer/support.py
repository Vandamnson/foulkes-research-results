"""Exhaust small monomial supports by generating all upper triangular stable sets."""
from collections import Counter
from itertools import combinations
from math import isqrt
from reverse import powers, add, insert, evaluation, reverse

assert __debug__


def move(t,i,j):
    u=list(t)
    u[i]-=1
    u[j]+=1
    return tuple(u)


def parents(t):
    return {move(t,i,i-1) for i in range(1,len(t)) if t[i]}


def supports(a):
    # Any stable set can be built in a linear extension of its replacement order.
    d=a-1
    h=a+1
    level={frozenset({(d,)+(0,)*(h-1)})}
    for size in range(2,a+3):
        after=set()
        for K in level:
            candidates={move(t,i,i+1) for t in K for i in range(h-1) if t[i]}
            for t in candidates-K:
                if parents(t)<=K:
                    after.add(K|{t})
        level=after
        if size>=a+1:
            yield [tuple(sorted(K)) for K in sorted(level,key=lambda K:sorted(K))]


def column(letter,T):
    # First impose the vanishing of the slice, then all simple raising equations.
    v=Counter({(0,k):c for k,c in evaluation(letter,T).items()})
    for j in range(1,len(letter)):
        if letter[j]:
            v[j,move(letter,j,j-1),T]+=1
        for i,t in enumerate(T):
            if t[j]:
                s,M=insert(move(t,j,j-1),T[:i]+T[i+1:])
                if s:
                    v[j,letter,M]+=s*t[j]
    return v


def check(a,K):
    p=10009
    assert all(p%k for k in range(2,isqrt(p)+1))
    pivot={}
    for T in combinations(K,a+1):
        for e in powers(a+1,1):
            v={k:c%p for k,c in column(e,T).items() if c%p}
            while v:
                k=min(v)
                if k not in pivot:
                    pivot[k]={z:b*pow(v[k],-1,p)%p for z,b in v.items()}
                    break
                c=v[k]
                for z,b in pivot[k].items():
                    v[z]=(v.get(z,0)-c*b)%p
                    if not v[z]:
                        del v[z]
            else:
                raise AssertionError((a,K))
    return len(pivot)


def boundary(a):
    h=a+2
    units=powers(h,1)
    K=tuple(add(t,(a-2,)+(0,)*(h-1)) for t in units)
    relation=Counter()
    for i,e in enumerate(units):
        T=K[:i]+K[i+1:]
        for j,b in enumerate(T):
            relation[add(e,b),T[:j]+T[j+1:]]+=(-1)**(i+j)
    assert not any(relation.values())


if __name__=='__main__':
    assert not reverse((1,0,0),tuple(sorted([(2,0,0),(1,1,0),(0,2,0),(1,0,1)])))
    print('a = 3 boundary verified by the entire reverse operator')
    for a in range(4,13):
        small,large=supports(a)
        n=sum(check(a,K) for K in small+large)
        boundary(a)
        print('a',a,'supports of sizes a+1 and a+2',len(small),len(large),'columns',n)
    print('All support tests injective. All dimension a+2 boundary relations vanish.')
