"""Exact squarefree Taylor coefficients on a one-row balanced incidence variety."""
from math import prod
from itertools import combinations


def mul(P,Q):
    # The bitmask for a subset represents the corresponding squarefree monomial.
    R={}
    for a,c in P.items():
        for b,d in Q.items():
            if not a&b:R[a|b]=R.get(a|b,0)+c*d
    return {a:c for a,c in R.items() if c}


def plus(P,Q):
    R=dict(P)
    for a,c in Q.items():R[a]=R.get(a,0)+c
    return {a:c for a,c in R.items() if c}


def elementary(z):
    out=[{0:1}]+[{} for _ in z]
    for j,x in enumerate(z):
        for i in range(j+1,0,-1):out[i]=plus(out[i],mul(out[i-1],x))
    return out


def solve(K,d,shift,fix_positive):
    # Same ordinary point, two different ways to impose sum X_i B_i=0.
    x=[1]*K
    y=list(range(1,K))+[-K*(K-1)//2]
    w=list(range(1,d+1))
    v=[j+3 for j in range(d)]
    X=[{0:a} for a in x]+[{1<<j:a} for j,a in enumerate(w)]
    Y=[{0:a} for a in y+v]
    for j in range(d):
        if fix_positive:
            assert y[shift]==1
            X[shift][1<<j]=-v[j]*w[j]
        else:
            Y[shift][1<<j]=-v[j]*w[j]
    F=elementary([mul(a,b) for a,b in zip(X,Y)])
    assert not F[1]
    checks=0
    for t in range(d+1):
        # Choose t of d marked sites. The first nonzero coefficient at
        # every such subset comes only from the values at ordinary sites.
        expected={sum(1<<j for j in I):prod(y)*prod(v[j]*w[j] for j in I)
                  for I in combinations(range(d),t)}
        got={a:c for a,c in F[K+t].items() if bin(a).count('1')<=t}
        assert got==expected
        checks+=len(got)
    return F,checks


if __name__=='__main__':
    for K,d in [(14,2),(18,4),(20,6),(24,8)]:
        A,n=solve(K,d,0,False)
        B,m=solve(K,d,K-1,False)
        C,l=solve(K,d,0,True)
        assert n==m==l==2**d and A!=B and C==A
        print('K d',K,d,'leading tests',3*n,'higher coefficients differ',A!=B)
