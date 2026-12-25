"""Evaluate (17) before specializing, then compare to (19) in exact integers."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import factorial as fac, prod
from random import Random
from square import P, det, value, shells

assert __debug__
V=tuple(v for v in product(range(2),repeat=3) if any(v))
zero={(0,0,0):1}


def mul(A,B):
    C=Counter()
    for (i,j,k),a in A.items():
        for (r,s,t),b in B.items():
            C[i+r,j+s,k+t]+=a*b
    return {q:c for q,c in C.items() if c}


def linear(v):
    return {k:c for k,c in zip(((1,0,0),(0,1,0),(0,0,1)),v) if c}


def cross(v,w):
    return tuple(v[i-2]*w[i-1]-v[i-1]*w[i-2] for i in range(3))


def del1(v,j):
    return v[:j]+(v[j]-1,)+v[j+1:]


def first(v):
    return next(i for i,x in enumerate(v) if x)


def product_maps(V):
    # Group identical columns, preserving multiplicities of labelled pairings.
    @lru_cache(None)
    def match(n):
        if not any(n):
            return zero
        i=first(n)
        r=del1(n,i)
        C=Counter()
        for j,m in enumerate(r):
            if j!=i and m:
                L=linear(cross(V[i],V[j]))
                for t,c in mul(mul(L,L),match(del1(r,j))).items():
                    C[t]+=m*c
        return {q:c for q,c in C.items() if c}

    @lru_cache(None)
    def derivatives(n):
        if not any(n):
            return zero
        i=first(n)
        return mul(linear(V[i]),derivatives(del1(n,i)))

    def B(n):
        Z=match(n)
        return sum(prod(map(fac,t))*c*Z.get(t,0) for t,c in derivatives(n).items())
    return B


def counts(n,m):
    if m==1:
        yield (n,)
    else:
        for i in range(n+1):
            for t in counts(n-i,m-1):
                yield (i,)+t


def direct(B,a):
    # P is the alternating subset sum of the seven nonzero Boolean cubes.
    ans=0
    for n in counts(a,len(V)):
        s=sum(i*(3-sum(v)) for i,v in zip(n,V))
        ans+=(-1)**s*(fac(a)//prod(map(fac,n)))*B(n)
    return ans


def compare():
    B=product_maps(V)
    q={(2,0,0):-1,(0,2,0):-1,(0,0,2):-1,(1,1,0):2,(1,0,1):2,(0,1,1):2}
    h=zero
    for k in range(1,41):
        h=mul(h,q)
        moment=sum(prod(map(fac,t))*c for t,c in h.items())
        assert moment==0 if k==1 else (-1)**k*moment>0
        if k<=5:
            calc=direct(B,2*k)
            assert calc==fac(2*k)//fac(k)*moment
            print('a',2*k,'direct',calc,'factorial sum',moment)
    print('moment signs checked to k = 40')


def evaluate(a):
    gen=Random(8*a+3)
    n=a-3
    Y=[tuple(gen.randrange(1,P) for _ in range(a)) for i in range(a)]
    # Top rows Z = [I | M], dual columns [-M^t | I].
    M=[tuple(gen.randrange(1,P) for j in range(3)) for i in range(n)]
    for i in range(a):
        Y[i]=tuple(int(i==j) if i<n else M[j][i-n] for j in range(n))+Y[i][n:]
    cols=[tuple(-x for x in r) for r in M]+[tuple(int(i==j) for j in range(3)) for i in range(3)]
    # Preserve all maximal minors of Z, but mix its rows so that
    # the first coordinates do not annihilate a quadratic evaluation row.
    for i in range(n):
        for j in range(n):
            if i!=j:
                t=gen.randrange(1,P)
                Y=[tuple((u+t*x[j])%P if l==i else u for l,u in enumerate(x)) for x in Y]
    H=det([[x[i]*x[j] for i,j in shells(a)] for x in Y])
    R=product_maps(cols)((1,)*a)%P
    expected=det(Y)*H*R%P
    actual=value([tuple(int(i==n) for i in range(a))]+Y)
    assert expected==actual!=0
    print('a',a,'complement coefficient',R,'direct lift',actual,'mod',P)


if __name__=='__main__':
    compare()
    for a in (8,10):
        evaluate(a)
