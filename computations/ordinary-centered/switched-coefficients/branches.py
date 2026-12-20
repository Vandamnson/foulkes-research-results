"""Use only square data and the lower bound from multiplication on the surviving parts."""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import prod,factorial,gcd,lcm
from square import TABLES,high,transfer,split,exps,E,K
from weights import pieri
assert __debug__


def null(rows,n):
    a=[[Fraction(x) for x in r] for r in rows]
    piv={}
    for r in a:
        for j,t in piv.items():
            r[:]=[x-r[j]*y for x,y in zip(r,t)]
        if not any(r):
            continue
        i=next(k for k,x in enumerate(r) if x)
        s=r[i]
        r[:]=[x/s for x in r]
        piv[i]=r
    assert len(piv)==n-1
    x=[1]*n
    for i,t in reversed(list(piv.items())):
        x[i]=0
        x[i]=-sum(u*v for u,v in zip(t,x))
    q=lcm(*(t.denominator for t in x))
    x=[int(t*q) for t in x]
    assert all(sum(u*v for u,v in zip(row,x))==0 for row in rows)
    return x


def get(mu):
    cols=[transfer(high(mu,t)) for t in TABLES[mu]]
    eqs=[]
    for i in range(8):
        d=split(i+100)
        eqs.append([sum(z*prod(d[t] for t in M) for M,z in u.items()) for u in cols])
    x=null(eqs,len(cols))
    out=Counter()
    for t,f in zip(x,cols):
        for M,w in f.items():
            out[M]+=t*w
    # Convert orbit sums to ordered coefficients up to a common factor.
    ans={M:w*prod(factorial(i) for i in Counter(M).values()) for M,w in out.items() if w}
    q=gcd(*ans.values())
    assert q
    return {M:x//q for M,x in ans.items()}


def cas(x):
    return sum(v*(v+len(x)-1-2*i) for i,v in enumerate(x))


def test(mu,lam,alpha,P):
    h=len(mu)
    @cache
    def den(beta):
        if beta==alpha:
            return -1
        wt=tuple(x-y for x,y in zip(lam,beta))
        if min(wt)<0 or any(sum(beta[:j])<sum(alpha[:j]) for j in range(1,h)):
            return 0
        if any(sum(sorted(wt,reverse=True)[:j])>sum(mu[:j]) for j in range(1,h)):
            return 0
        v=cas(mu)-cas(wt)
        assert v>0 and v%2==0
        return v//2

    @cache
    def coord(beta,M):
        d=den(beta)
        if d<=0:
            return P.get(M,0) if d else 0
        result=0
        for i,e in enumerate(E):
            if beta[i]==0:
                continue
            for j in range(i+1,h):
                prev=list(beta)
                prev[i]-=1; prev[j]+=1
                prev=tuple(prev)
                if not den(prev):
                    continue
                t=0
                for pos,n in enumerate(M):
                    if n//E[j]%8:
                        N=tuple(sorted(M[:pos]+(n+e-E[j],)+M[pos+1:]))
                        t+=(n//e%8+1)*coord(prev,N)
                result-=(beta[j]+1)*t
        return Fraction(result,d)
    a=sum(e*v for e,v in zip(E,alpha))
    # Try the cheapest words first. Every nonzero ordered coefficient of
    # the averaged polynomial certifies nonvanishing of the whole branch.
    def cost(M):
        return sum((sum(i*r for i,r in enumerate(alpha))-sum(i*r for i,r in enumerate(exps(x)))+1)
                   for x in M if den(exps(x))>0)
    for M in sorted(P,key=cost):
        N=(a,)+M
        val=sum(coord(exps(x),tuple(sorted(N[:k]+N[k+1:]))) for k,x in enumerate(N))
        if val:
            print(lam,"alpha",alpha,"certificate",N,val,"coordinates",coord.cache_info().currsize,flush=True)
            coord.cache_clear()
            return 1
    print("unresolved",lam,flush=True)
    return 0


if __name__=="__main__":
    shapes=set()
    for mu in [K[0],K[-1]]:
        P=get(mu)
        print("square type",mu,"nonzero words",len(P),flush=True)
        for lam,alpha in sorted(pieri(mu,5),reverse=True):
            assert lam not in shapes
            shapes.add(lam)
            assert test(mu,lam,alpha,P)==1
    assert len(shapes)==113
    print("total",len(shapes))
