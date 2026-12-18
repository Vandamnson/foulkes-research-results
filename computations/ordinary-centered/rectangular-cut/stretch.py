"""Exact small Schur coefficients via power sums and Weyl alternants.
Run from this folder. No floating point evaluations or positive-only truncation.
"""
from collections import Counter
from functools import cache
from itertools import product
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'omission-count'))
from newton import partitions


def z(lam):
    return prod(r**n*factorial(n) for r,n in Counter(lam).items())


@cache
def adams(d,r,exterior):
    # Scale by d! so the inner expansion has integer coefficients.
    return [(tuple(r*i for i in mu),(-1 if exterior and (d-len(mu))%2 else 1)
             *factorial(d)//z(mu)) for mu in partitions(d,d)]


@cache
def trace(lam,mon):
    # Character of a product of Adams operations, scaled by the inner factorials.
    if not mon:
        return int(not lam)
    if sum(lam)!=sum(d*r for d,r,_ in mon):
        return 0
    d,r,exterior=mon[0]
    total=0
    for steps,m in adams(d,r,exterior):
        curr={lam:1}
        for s in steps:
            nxt=Counter()
            for row,n in curr.items():
                for v,k in down(row,s):
                    nxt[v]+=k*n
            curr={row:n for row,n in nxt.items() if n}
        total+=m*sum(n*trace(row,mon[1:]) for row,n in curr.items())
    return total


@cache
def down(row,degree):
    # Remove a power sum by moving a bead in the alternant.
    N=len(row)
    beta=[v+N-j-1 for j,v in enumerate(row)]
    ans=[]
    for i,v in enumerate(beta):
        x=v-degree
        if x<0 or x in beta:
            continue
        j=i
        while j+1<N and beta[j+1]>x:
            j+=1
        b=beta[:i]+beta[i+1:j+1]+[x]+beta[j+1:]
        nu=tuple(v+i+1-N for i,v in enumerate(b) if v+i+1>N)
        ans.append((nu,(-1)**(j-i)))
    return ans


def schur(lam,pi,groups):
    # triples (i,j,n) of the symmetric powers of h_i tensor e_j
    ans=0
    denom=1
    for i,j,n in groups:
        denom*=factorial(n)*(factorial(i)*factorial(j))**n
    for lists in product(*(partitions(n,n) for _,_,n in groups)):
        scale=prod((factorial(n)//z(l))*(factorial(i)*factorial(j))**(n-len(l))
                   for l,(i,j,n) in zip(lists,groups))
        def factor(row,k):
            mon=tuple(sorted(((g[k],r,k==1) for g,l in zip(groups,lists)
                               for r in l if g[k]),reverse=True))
            return trace(row,mon)
        if (v:=factor(lam,0)):
            ans+=scale*v*factor(pi,1)
    val,rem=divmod(ans,denom)
    assert not rem and val>=0,(lam,pi,groups,ans,denom)
    return val


def colored(lam,f,mu):
    # s_mu[h_f] via S_n character and cycle expansion
    scale=factorial(sum(mu))
    total=0
    for cls in partitions(sum(mu),sum(mu)):
        m=trace(mu,tuple((1,r,False) for r in cls))
        if m:
            total+=m*(scale//z(cls))*factorial(f)**(sum(mu)-len(cls))*trace(
                lam,tuple((f,r,False) for r in cls))
    v,rem=divmod(total,scale*factorial(f)**sum(mu))
    assert not rem and v>=0
    return v


def scale(row,m):
    return tuple(m*v for v in row)


def shift_cases():
    # A multiple is needed for some of the simplest examples.
    checks=0
    for i in [1,2,3]:
        for j in [0,1,2]:
            for n in [1,2]:
                g=[(i,j,n)]
                lam=(i*n,)
                pi=(n,)*j
                assert schur(lam,pi,g)==1
                target=tuple(sorted(lam+(n,),reverse=True))
                vals=[schur(scale(target,m),scale(pi,m),[(i+1,j,n*m)]) for m in [1,2]]
                assert vals[1]>0 and (vals[0]>0)==(n%2==0)
                checks+=1
    print("Basic degree increases by one",checks)
    for i,j in [(1,1),(1,2),(2,1),(2,2)]:
        target=(i,1,1)
        vals=[schur(scale(target,m),(m,)*j,[(i+2,j,m)]) for m in range(1,7)]
        assert vals[0]==0 and vals[-1]>0
        print("Two new letters, shifts of",i,j,"at m=1..6",vals)


def merge():
    for i in [0,1]:
        for j in [0,1]:
            n0,n1=1,1
            eta=(2*i+1,)
            for pi in ([()] if j==0 else [(2,),(1,1)]):
                assert schur(eta,pi,[(i,j,n0),(i+1,j,n1)])==1
                target=tuple(sorted((5,5,5,3*eta[0]),reverse=True))
                vals=[schur(scale(target,m),scale(pi,3*m),[(i+3,j,6*m)])
                      for m in [1,2]]
                assert vals[1]>0
                print("Merged degree",i+3,"lower",pi,"at m=3,6",vals)
        trace.cache_clear()


def forms():
    # Small exact values. The existence proof in (46) need not use
    # the minimal possible multiple.
    for f in (2,3,4):
        for r,d in [(2,1),(2,2),(3,1),(3,3),(4,2)]:
            widths=[1,2,3,4] if r<=3 else [1,2,3]
            vals=[colored((f*k,)*r,f,(r*k//d,)*d) for k in widths]
            assert max(vals)>0
            print("Color and output rectangles f,r,d",f,r,d,"at multiples",widths,vals)
            trace.cache_clear()


def compare():
    from restriction import pair_weights,skew_mult,partitions as parts
    total=0
    for i,j,n in product(range(3),range(4),range(1,4)):
        weights=pair_weights(2,3,i,j,n,j%2==1,True)
        for lam in parts(n*i,2,n*i):
            for pi in parts(n*j,3,n*j):
                val=skew_mult(weights,lam,pi,2,3)
                assert val==schur(lam,pi,[(i,j,n)])
                total+=1
    print("Cross-checks against direct monomials",total)


if __name__=="__main__":
    assert __debug__
    compare()
    shift_cases()
    merge()
    forms()

