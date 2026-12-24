"""Transposition of both auxiliary alphabets in (10), tested against cycle traces.
The order of root extraction follows leading-interval/leading.py.
"""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"leading-interval"))
from leading import reference, alternant, shifted_heights, sorted_tuple, splits
assert __debug__


def transpose(lam):
    return tuple(sum(v>=j for v in lam) for j in range(1,1+max(lam,default=0)))


@cache
def bits(v,l,n):
    return tuple((sum(I),sorted_tuple(w-l*i for w,i in zip(v,I)))
                 for I in product(*(tuple(i for i in (0,1) if 0<=w-l*i<=n-l)
                                     for w in v)))


@cache
def newton(n,F,c,h,M,p,q):
    if min(*M,*h,*p,*q)<0 or sum(M)+sum(h)+sum(p)-sum(q)>n*F:
        return 0
    if not n:
        return int(not any(M+h+p+q))
    total=0
    for l in range(1,n+1):
        for size,H in bits(h,l,n):
            for i,P in bits(p,l,n):
                for j,Q in bits(q,l,n):
                    sign=(-1)**((c+size+i+j)*(l-1))
                    for count,m in splits(M,l):
                        if count<=F-size+j-i:
                            total+=sign*newton(n-l,F,c,H,m,P,Q)
    assert total>=0 and total%n==0
    return total//n


@cache
def roots(t,h,p,q,contract):
    out=Counter()
    for H,d in shifted_heights(h):
        for P,u in alternant(p):
            for Q,v in alternant(q):
                out[(0,)*t+H+P+Q]+=d*u*v
    Y=range(t,t+len(h))
    P=range(Y.stop,Y.stop+len(p))
    Q=range(P.stop,P.stop+len(q))

    def factor(i,j,shift=1,inverse=False):
        for w,a in list(out.items()):
            if not a or (i>=t and w[i]==0):
                continue
            z=list(w)
            for l in range(1,(w[i] if inverse else 1)+1):
                z[i]-=1
                if j>=0:
                    z[j]+=shift
                out[tuple(z)]+=a*(-1)**l

    for i in (*P,*Q):
        for j in range(-1,t):
            factor(i,j,1 if i in P else -1,True)
        for j in Y:
            factor(i,j,1 if i in P else -1)
    if contract:
        for i in P:
            for j in Q:
                factor(i,j,-1)
    for i in range(t):
        for j in range(-1,i):
            factor(i,j)
    for i in Y:
        for j in range(-1,t):
            factor(i,j,1,True)
    grouped=Counter()
    for w,a in out.items():
        if a and min(w[t:],default=0)>=0:
            H,U,V=(sorted_tuple(w[i] for i in group) for group in (Y,P,Q))
            grouped[w[:t],H,U,V]+=a
    return tuple((w,a) for w,a in grouped.items() if a)


def run():
    cases=Counter()
    distinct=set()
    for n,f,t in ((5,5,3),(5,6,3),(6,5,3),(6,6,3),(6,5,4)):
        for rows in ((2,),(3,),(4,),(5,),(2,1),(3,2),(3,1),(4,1),(4,2),(3,3)):
            if len(rows)>n-t or sum(rows)+rows[0]*(t-2)>12:
                continue
            for extra in (0,1,3):
                tail=(rows[0]+extra,)+(rows[0],)*(t-2)+rows
                lam=(n*f-sum(tail),)+tail
                if lam[0]<lam[1]:
                    continue
                ref=reference(lam,n,f)
                for c in (0,1,2):
                    for m in (1,2):
                        if rows[0]<c+m:
                            continue
                        padded=rows+(0,)*(n-t-len(rows))
                        h=tuple(sum(r>=c+j for r in padded) for j in range(1,m+1))
                        p=transpose(tuple(r-c-m for r in padded if r>c+m))
                        q=transpose(tuple(c-r for r in reversed(padded) if r<c))
                        if sum(p)+sum(q)>4 or not (p or q):
                            continue

                        def calc(contract):
                            return sum(a*newton(n,f-c,c%2,H,
                                     sorted_tuple(u-c+v for u,v in zip(lam[1:t],z)),P,Q)
                                       for (z,H,P,Q),a in roots(t-1,h,p,q,contract))

                        got=calc(True)
                        assert got==ref,(lam,n,f,c,m,ref,got)
                        distinct.add((n,f,lam))
                        cases["comparisons"]+=1
                        cases["positive"]+=ref>0
                        cases["both diagrams nonempty"]+=bool(p and q)
                        cases["nontrivial transpose"]+=p!=transpose(p) or q!=transpose(q)
                        cases["two columns"]+=m==2
                        cases["odd base"]+=c%2
                        cases["four leading rows"]+=t==4
                        cases["omitting contraction changes value"]+=bool(p and q and calc(False)!=ref)
        roots.cache_clear()
        newton.cache_clear()
    assert min(cases.values())>0
    print("distinct ordinary coefficients",len(distinct))
    for k,v in sorted(cases.items()):
        print(k,v)


if __name__=="__main__":
    run()
