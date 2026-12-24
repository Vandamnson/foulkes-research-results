"""Exact support thresholds for repeated parts and both ordinary coefficients."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb
from shell import multiplicity
assert __debug__


@cache
def hull(H,m):
    # Project (5) to (total later degree, first moment).
    # For each fixed total later degree on one unit of mass, the first
    # coordinates are filled in order. Use a dynamic program for the
    # integer H-subsets, then take the lower convex hull.
    F=[{} for i in range(H+1)]
    F[0][0]=0
    for j in range(H):
        g=comb(m+j-1,j)
        for i in range(H-j):
            for size in range(H,0,-1):
                for t in range(1,min(size,g)+1):
                    for x,y in F[size-t].items():
                        a,b=x+t*j,y+t*i
                        F[size][a]=min(b,F[size].get(a,b))
    h=[]
    for x,y in sorted(F[H].items()):
        while len(h)>=2:
            a,b=h[-2]
            c,d=h[-1]
            if (y-d)*(c-a)>(d-b)*(x-c):
                break
            h.pop()
        h.append((x,y))
        if not y:
            break
    return h


def primal(H,m,q):
    X=m*(q-1)
    h=hull(H,m)
    for (x,y),(v,w) in zip(h,h[1:]):
        if X<=v:
            return Q(y*(v-X)+w*(X-x),v-x)
    return Q(0)


@cache
def handles(H):
    return sorted({Q(i,j) for i in range(H+1) for j in range(1,H+1)})


@cache
def dual_forms(H,m):
    terms=[]
    for p in handles(H):
        # No total degree cutoff here. Work in the full coordinate box.
        g=[1]
        for t in range(m):
            nxt=[0]*(len(g)+H-1)
            for j,x in enumerate(g):
                for i in range(H):
                    nxt[j+i]+=x
            g=nxt
        layers=sorted((i*p.denominator+p.numerator*j,v)
                      for i in range(H) for j,v in enumerate(g))
        S=0
        rem=H
        for price,num in layers:
            t=min(num,rem)
            S+=t*price
            rem-=t
            if not rem:
                break
        terms.append((Q(S,p.denominator),p))
    return terms


def dual(H,m,q):
    return max(x-p*m*(q-1) for x,p in dual_forms(H,m))


if __name__=="__main__":
    totals=frac=0
    for H in range(3,12):
        for q in range(1,10):
            last=Q(comb(H,2))
            for m in range(1,H-1):
                minimum=primal(H,m,q)
                assert minimum==dual(H,m,q)<=last
                frac+=int(minimum.denominator!=1)
                last=minimum
                totals+=1
    print("projected hull versus independent box prices",totals,"nonintegral optima",frac)
    grid=below=zeros=gaps=later=0
    for H,q,B in product(range(3,8),range(2,5),range(2,12)):
        if B<q:
            continue
        req=[comb(H,2)]+[primal(H,m,q) for m in range(1,H-1)]
        m0=next((m for m,z in enumerate(req) if z<=B-1),H)
        for m in range(H-1):
            mu=(B,)+(q,)*m+(1,)*(H-2-m)
            if sum(mu[1:])>12:
                continue
            a=max(H,5)
            if a*(a+1)<sum(mu)+B:
                continue
            s=multiplicity(mu,a,a+1)
            t=multiplicity(mu,a+1,a)
            grid+=1
            if m<m0:
                assert s==t==0
                below+=1
            elif m==m0:
                zeros+=int(s==0)
                gaps+=int(s<t)
            else:
                assert s<=t
                later+=1
    assert frac and zeros and gaps and below and later
    print("ordinary pairs",grid,"below threshold",below,"later",later)
    print("first feasible with zero source",zeros,"with strict inequality",gaps)
