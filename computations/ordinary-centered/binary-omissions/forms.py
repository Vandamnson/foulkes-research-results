"""Exterior multiplication, formal products, and the interpolation thresholds."""
from itertools import combinations, combinations_with_replacement
from math import comb
from collections import Counter
from ranks import rank
from operators import parity, clean
assert __debug__


def forms(a):
    # Coefficients of [x,y]^(a-1) times x1 y1, x1 y2+x2 y1, x2 y2.
    K=[Counter() for _ in range(3)]
    for h in range(a):
        for r,t in ((0,0),(0,1),(1,0),(1,1)):
            i,j=h+r,a-1-h+t
            if i<j:
                K[r+t][i,j]+=(-1)**h*comb(a-1,h)
    return list(map(clean,K))


def wedge(A,B):
    v=Counter()
    for x,t in A.items():
        for y,u in B.items():
            if len(set(x+y))==len(x+y):
                v[tuple(sorted(x+y))]+=t*u*parity(x+y)
    return clean(v)


def check(a):
    K=forms(a)
    N=a+1
    rows=[]
    for r in range(3):
        cols=[wedge(M,{I:1}) for M in K for I in combinations(range(N),r)]
        rk=rank(cols)
        rows.append(rk)
        if N>6*r or (a>=8 and r==2):
            assert rk==3*comb(N,r)-(3 if r==2 else 0)
    products=[wedge(M,L) for M,L in combinations_with_replacement(K,2)]
    rk=rank(products)
    if a>=8:
        assert rk==6
    print('a',a,'ranks degree 2,3,4 over Q',*rows,'order two',rk)


def bounds():
    counts=0
    for m in range(4,201):
        N=14*m-29
        assert 4*m<N and N>6*(m-1)
        q=2*m
        assert any(q>=r and (q-r)%12==0 for r in (0,4,6,8,10,14))
        for j in range(2,(m+1)//2+1):
            l=m+1-2*j
            assert 0<=l<=m-3
            assert q-l>=m+3
            assert N>6*(l+1)
            if l>=2:
                assert N-8*m>6*(l-2)
            counts+=1
    print('boundary parameters m=4..200, admissible orders checked',counts)


def overlap(d):
    # Multiply a linear family of Laurent classes by [x,s]^2.
    # Negative monomials alone represent a class on the two charts.
    cols=[]
    for i in range(d-2):
        for k in range(2):
            v=Counter()
            for j in range(3):
                # term x1^(2-j) x2^j s1^j s2^(2-j)
                p,q=-1-i+2-j,-d+2+i+j
                if max(p,q)<0:
                    v[p,q,k+j]+=(-1)**j*comb(2,j)
            cols.append(clean(v))
    r=rank(cols)
    if d>=6:
        assert r==len(cols)
    print('d',d,'overlap multiplication columns',len(cols),'rank over Q',r)


if __name__=='__main__':
    for a in range(4,18,2):check(a)
    bounds()
    for d in (4,5,6,7,8,10,12,16,24,32):overlap(d)
