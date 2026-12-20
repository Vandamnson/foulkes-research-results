"""Actual two-strip Pieri lines and order-dependent upper bounds."""
from collections import Counter, defaultdict
from functools import cache
from itertools import permutations
from tableaux import (pivots, paths, previous, straight, steps, mult, partitions,
                      reduce_column, pair_cap)
from math import comb, gcd
from flags import combine


def content(w):
    return sum(t*(t-1-2*i)//2 for i,t in enumerate(w))


def dominates(m,n):
    return all(sum(m[:i])>=sum(n[:i]) for i in range(1,len(m)+1))


def cross(F,nu):
    out=Counter()
    for mon,v in F.items():
        for i,t in enumerate(nu):
            out[mon]+=v*t*mon[2*i]
            for p in range(i+1,len(nu)):
                out[mon]-=v*(mon[2*i]+1)*mon[2*p]
                if mon[2*i] and mon[2*p+1]:
                    z=list(mon)
                    z[2*p]+=1;z[2*i+1]+=1
                    z[2*p+1]-=1;z[2*i]-=1
                    out[tuple(z)]-=v*mon[2*i]*mon[2*p+1]
    return {k:c for k,c in out.items() if c}


def pieri(lam,m,n,a):
    # Remove the lower terms by interpolation. Incomparable labels need
    # not have distinct contents and never appear below this tableau.
    u=straight(lam,(m,n))
    for q in previous(a,lam):
        if q!=m and dominates(m,q) and n in previous(a,q):
            u=combine(cross(u,n),1,u,content(n)+comb(a,2)-content(q))
    assert u and cross(u,n)==combine(u,content(m)-content(n)-comb(a,2),{},0),(lam,m,n)
    g=gcd(*u.values())
    return {k:c//g for k,c in u.items()}


def swap(z):
    return {tuple(k[i^1] for i in range(len(k))):v for k,v in z.items()}

@cache
def relations(a,w):
    D=defaultdict(dict)
    for m,n in paths(a,w,2):
        D[n][m]=pieri(w,m,n,a)
    rel=defaultdict(list)
    for n,M in D.items():
        ker={}
        for m in M:
            z=combine(M[m],1,swap(M[m]),1)
            v=reduce_column(ker,z,{m:1})
            if v: rel[n].append(v)
    labels = {(max(v),n) for n,R in rel.items() for v in R}
    assert labels==pivots(a,w,2,True)
    return rel


def adjusted(a,b,w,order,side='X'):
    # Absent shapes may be put before the active ones.
    assert len(set(order))==len(order)
    assert not any(mult(side,a,b-1,m) for m in previous(a,w) if m not in order)
    total=sum(mult(side,a,b-1,m) for m in order)
    pos={m:i for i,m in enumerate(order)}
    for n,R in relations(a,w).items():
        piv={}
        for v in R:
            reduce_column(piv,{pos[m]:c for m,c in v.items() if m in pos})
        for i in piv:
            total-=steps(side,a,b-1,order[i])[n]
    return total

def examine(a,b,w):
    active=[m for m in previous(a,w) if mult('X',a,b-1,m)]
    if not active:return None
    orig=sum(pair_cap('X',a,b,w,m)for m in active)
    assert orig==adjusted(a,b,w,previous(a,w))
    ways=[active,active[::-1], sorted(active,key=lambda m:(pair_cap('X',a,b,w,m),m),reverse=True)]
    ans=[adjusted(a,b,w,order)for order in ways]
    assert mult('X',a,b,w)<=min(ans)
    return orig,*ans

def example():
    w=(8,6,1)
    n=(6,3,0)
    seq=[(7,4,1),(6,6,0),(8,4,0)]
    assert [mult('X',3,4,m) for m in seq]==[1,1,1]
    assert [steps('X',3,4,m)[n] for m in seq]==[0,1,1]
    pos={m:i for i,m in enumerate(seq)}
    piv={}
    for v in relations(3,w)[n]:
        reduce_column(piv,{pos[m]:c for m,c in v.items() if m in pos})
    print("restricted relation basis in order",seq)
    for j in sorted(piv):
        v=piv[j][0]
        print([v.get(i,0) for i in range(3)])
    assert set(piv)=={1,2} and adjusted(3,5,w,seq)==1


if __name__=='__main__':
    example()
    w=(9,8,3)
    active=[m for m in previous(4,w) if mult('X',4,4,m)]
    hist=Counter(adjusted(4,5,w,perm) for perm in permutations(active))
    assert len(active)==5 and hist=={2:96,3:24}
    assert mult('X',4,5,w)==mult('Y',4,5,w)==1
    print("all active orders",w,sorted(hist.items()))
    print('lambda   original   active   reverse-active   sorted-by-pair-bound')
    for a,b,w in [(3,5,(8,6,1)),(3,4,(6,4,2)),(4,5,(13,6,1)),
                  (4,5,(12,8)),(3,6,(8,8,2))]:
        print(w,examine(a,b,w))
    print('a b h  with active predecessor, tight minimum, improved')
    for a,b,h in [(3,4,3),(3,5,3),(3,6,3),(4,5,3)]:
        c=Counter()
        for w in partitions(a*b,h):
            if len(w)!=h:
                continue
            u=examine(a,b,w)
            if u is None:
                continue
            c['total']+=1
            c['tight']+=int(min(u)==mult('X',a,b,w))
            c['improve']+=int(min(u)<u[0])
        print(a,b,h,c['total'],c['tight'],c['improve'])
