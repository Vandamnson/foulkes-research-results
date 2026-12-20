"""Check the truncated inverse, the symmetric sum, and both normalizations over Q."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations,combinations_with_replacement
from math import prod
from random import Random
assert __debug__


def mult(U,V,limit=None):
    ans=Counter()
    for a,c in U.items():
        for b,d in V.items():
            if limit is None or len(a)+len(b)<=limit:
                ans[tuple(sorted(a+b))]+=c*d
    return {i:c for i,c in ans.items() if c}


def split(points):
    # Coordinates in the symmetric algebra. Suppress powers of e_0.
    U={():1}
    for v in points:
        U=mult(U,{(() if i==0 else (i,)):z for i,z in enumerate(v)})
    return U


def basis(n,r):
    for j in range(n+1):
        for w in combinations_with_replacement(range(1,r),j):
            yield w


def evalform(T,W):
    return sum(T.get(i,0)*c for i,c in W.items())


def invlow(U,m):
    X=U[()]
    non={i:c for i,c in U.items() if i}
    S=Counter()
    z={():1}
    for j in range(m+1):
        for i,c in z.items():
            S[i]+=(-1)**j*X**(m-j)*c
        z=mult(z,non,m)
    assert mult(U,S,m)=={():X**(m+1)}
    return S


def averaged(rows,m):
    # Assign the m old positions bijectively to chosen tests.
    @cache
    def visit(i,mask):
        if i==len(rows):
            return int(mask==0)
        val=rows[i][-1]*visit(i+1,mask)
        for j in range(m):
            if mask>>j&1:
                val+=rows[i][j]*visit(i+1,mask^(1<<j))
        return val
    return visit(0,(1<<m)-1)


def run(a,m,g,r,seed,c):
    rng=Random(seed)
    def draw():
        return tuple(rng.randint(1,4) for _ in range(r))
    v=[draw() for _ in range(a-m)]
    z=[draw() for _ in range(m)]
    y=draw()
    V=split(v)
    Z=split(z)
    L=mult(V,Z)
    A=[split([p]*a) for p in z]
    X=V[()]
    Y=prod(sum(x*t for x,t in zip(p,y)) for p in v)
    I=invlow(V,m)
    D=m*(m+1)
    small=list(basis(m,r))
    large=list(basis(a,r))
    def powery(n):
        return {w:y[0]**(n-len(w))*prod(y[j] for j in w) for w in basis(n,r)}
    M=powery(m)
    forms=[{w:rng.randint(-5,5) for w in large} for _ in range(c)]+[powery(a)]*(m+g-c)
    def lift(R):
        return {w:evalform(R,mult(I,{w:1},m)) for w in small}
    def restrict(T):
        return {w:evalform(T,mult(V,{w:1})) for w in small}
    def row(B):
        return tuple(evalform(B,T) for T in A)+(evalform(B,L),)
    def hrow(R):
        T=lift(R)
        assert restrict(T)=={w:X**(m+1)*R[w] for w in small}
        return tuple(Q(evalform(T,H),X**(m+1)) for H in A)+(evalform(R,Z),)
    H=[]; part=[]; raw=[]
    for i,T in enumerate(forms):
        R=restrict(T)
        if i>=c:
            assert R=={w:Y*t for w,t in M.items()}
        W=row(T)
        P=hrow(R)
        Qrow=tuple(u-v for u,v in zip(W,P))
        assert Qrow[-1]==0
        raw.append(W)
        part.append(Qrow)
        H.append(P)
    count=0
    # Start with k prescribed projected tests. Group all ways to project more.
    for k in range(m+1):
        direct=X**D*averaged(part[:k]+raw[k:],m)
        total=0
        for j in range(m-k+1):
            for more in combinations(range(k,m+g),j):
                S=set(more)|set(range(k))
                K=X**D*averaged([part[i] if i in S else H[i] for i in range(m+g)],m)
                assert K.denominator==1
                total+=K
                count+=1
        assert total==direct
    # Second direction y, g+ m-c pure tests. Strip Y only on the unprotected tests.
    Hr=hrow(M)
    norm=0
    for j in range(m+1):
        for S in combinations(range(m+g),j):
            active=sum(i<c for i in S)
            rows=[part[i] if i in S else H[i] if i<c else Hr for i in range(m+g)]
            term=X**D*Y**(m-j+active)*averaged(rows,m)
            assert term.denominator==1
            norm+=term
    assert norm==Q(X**D*Y**c,Y**g)*averaged(raw,m)
    assert norm
    return count


if __name__=="__main__":
    for a,m,g,r in [(4,1,3,3),(5,2,1,3),(6,2,5,3),(7,3,2,3),(8,3,7,2),(8,4,3,2)]:
        n=sum(run(a,m,g,r,1000*seed+m,c) for seed in (1,2) for c in range(m+1))
        print("a m g letters",a,m,g,r,"tuples",2*(m+1),"grouped terms",n,flush=True)
