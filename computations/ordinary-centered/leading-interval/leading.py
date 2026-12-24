"""Arbitrary leading rank in the symmetric and exterior column expansion."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-interval"))
from interval import reference, splits, alternant, shifted_heights
assert __debug__


def sorted_tuple(x):
    return tuple(sorted(x,reverse=True))


@cache
def sites(n,F,parity,h,M,p,r):
    if min(*M,*h)<0 or max(h,default=0)>n or sum(M)+sum(h)+sum(p)-sum(r)>n*F:
        return 0
    if n==0:
        return int(not any((sum(M),sum(p),sum(r))))
    ans=0
    for t in range(1,n+1):
        choices=[tuple(j for j in (0,1) if 0<=v-t*j<=n-t) for v in h]
        for indicator in product(*choices):
            new=sorted_tuple(v-t*j for v,j in zip(h,indicator))
            size=sum(indicator)
            sign=(-1)**((parity+size)*(t-1))
            for i,a in splits(p,t):
                for k,b in splits(r,t):
                    for v,m in splits(M,t):
                        if v<=F-size+k-i:
                            ans+=sign*sites(n-t,F,parity,new,m,a,b)
    assert ans>=0 and ans%n==0
    return ans//n


@cache
def correction(T,h,p,r,mode):
    f=Counter()
    for a,t in shifted_heights(h):
        for b,v in alternant(p):
            for e,z in alternant(r):
                f[(0,)*T+a+b+e]+=t*v*z
    Y=range(T,T+len(h))
    P=range(Y.stop,Y.stop+len(p))
    R=range(P.stop,P.stop+len(r))

    def root(i,j,sign=1,inverse=False):
        for w,coeff in list(f.items()):
            if not coeff or (i>=T and w[i]==0):
                continue
            u=list(w)
            for l in range(1,(w[i] if inverse else 1)+1):
                u[i]-=1
                if j>=0:
                    u[j]+=sign
                f[tuple(u)]+=(-1)**l*coeff

    for i in (*P,*R):
        for j in range(-1,T):
            root(i,j,1 if i in P else -1)
        for j in Y:
            root(i,j,1 if i in P else -1,True)
    for i in P:
        for j in R:
            root(i,j,-1)
    for i in range(T):
        for j in range(-1,i):
            if j<1 or mode!="no-ties":
                root(i,j)
    for i in Y:
        for j in range(-1,T):
            root(i,j,1,True)
    out=Counter()
    for w,c in f.items():
        if c and min(w[T:],default=0)>=0:
            a,b,e=(sorted_tuple(w[i] for i in g) for g in (Y,P,R))
            out[w[:T],a,b,e]+=c
    return [(v,t) for v,t in out.items() if t]


def formula(lam,n,f,c,t,m,mode="full"):
    rows=lam[t:]+(0,)*(n-len(lam))
    assert min(lam[:t])>=c and sum(lam)==n*f and len(lam)<=n
    h=tuple(sum(v>=c+j for v in rows) for j in range(1,m+1))
    p=tuple(v-c-m for v in rows if v>c+m)
    r=tuple(c-v for v in reversed(rows) if v<c)
    assert not h or min(h)>0
    return sum(mult*sites(n,f-c,c%2,g,sorted_tuple(a-c+b for a,b in zip(lam[1:t],u)),w,z)
               for (u,g,w,z),mult in correction(t-1,h,p,r,mode))


def main():
    stats=Counter()
    for n,f,t in ((5,5,4),(5,6,4),(6,5,4),(6,6,4),(6,5,5)):
        prior=stats["total"]
        for rows in ((1,),(2,),(3,),(4,),(2,1),(3,1),(3,2),(2,2),(3,3)):
            if t+len(rows)>n:
                continue
            for c in range(min(3,rows[0])+1):
                for m in range(min(2,rows[0]-c)+1):
                    for q in range(rows[0],rows[0]+2):
                        for offset in range(2):
                            rest=(q+offset,)+(q,)*(t-3)+rows
                            if sum(rest)>13:
                                continue
                            for B in (rest[0],rest[0]+2):
                                tail=(B,)+rest
                                A=n*f-sum(tail)
                                if A<B:
                                    continue
                                lam=(A,)+tail
                                want=reference(lam,n,f)
                                actual=formula(lam,n,f,c,t,m)
                                assert actual==want,(lam,n,f,c,t,m,actual,want)
                                stats["total"]+=1
                                stats["positive"]+=want>0
                                stats["odd base"]+=c%2
                                stats["two columns"]+=m==2
                                stats["multiple ties"]+=len(set(lam[1:t]))<=t-3
                                stats["omitting within-block roots changes value"]+=(
                                    formula(lam,n,f,c,t,m,"no-ties")!=actual)
        print("n f t",n,f,t,"matches",stats["total"]-prior)
        sites.cache_clear()
        correction.cache_clear()
    for k,v in sorted(stats.items()):
        print(k,v)
    assert min(stats.values())>0


if __name__=="__main__":
    main()
