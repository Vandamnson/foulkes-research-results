"""Average products of squared binary minors over all ordered colorings."""
from functools import cache
from math import comb,factorial
from sympy import Matrix
assert __debug__


def pair_count(n):
    return factorial(n)//(2**(n//2)*factorial(n//2))


def check(s):
    # The points of each color are split between two distinct covectors.
    # Every matching with c cross pairs appears with equal multiplicity.
    # Within a color only opposite types can pair.
    counts=(s//2,s-s//2,s//2,s-s//2)
    exps=[2*i+s%2 for i in range(4)]

    @cache
    def value(v,c,t,plain):
        if c<0 or c>min(sum(v[:2]),sum(v[2:])): return 0
        if not any(v): return int(c==0)
        i=next(i for i in range(4) if v[i])
        vecs=((1,t),(1,3*t),(1,5),(1,9))
        total=0
        w=list(v)
        w[i]-=1
        for j,m in enumerate(w):
            if not m: continue
            a,b=vecs[i]
            u,z=vecs[j]
            q=1 if plain else (a*z-b*u)**2
            w[j]-=1
            total+=m*q*value(tuple(w),c-int(i//2!=j//2),t,plain)
            w[j]+=1
        return total

    X=list(range(2*s+1))
    D=Matrix([[t**k for k in X] for t in X]).inv()
    coeff=[]
    for c in exps:
        count=value(counts,c,1,True)
        assert count==comb(s,c)**2*factorial(c)*pair_count(s-c)**2
        poly=D*Matrix([value(counts,c,t,False) for t in X])
        assert all(sum(poly[k]*t**k for k in X)==value(counts,c,t,False) for t in (-2,2*s+1))
        assert next(i for i,x in enumerate(poly) if x)==s-c
        coeff.append(poly)
    r=Matrix.hstack(*coeff).rank()
    assert r==4
    print("s",s,"crossings",exps,"orders",[s-c for c in exps],"rank",r)


if __name__=="__main__":
    for s in range(8,12): check(s)
