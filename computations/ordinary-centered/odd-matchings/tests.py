"""Cubic relations on a Lagrangian and the dual of the moving quotient."""
from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random
from edges import rank
assert __debug__


def check(a):
    # L has generators u^a+v^a and u^(a-i)v^i for even i between 2 and a-1.
    L=[(0,a)]+[(i,) for i in range(2,a,2)]
    g=(a+1)//2
    assert len(L)==g
    assert not any(i+j==a for M,N in combinations(L,2) for i in M for j in N)
    dim=[]
    for t in (2,3):
        cols=[{i+j:1 for i in M} for M in L for j in range(t+1)]
        assert rank(cols)==a+t+1
        dim.append(len(cols)-(a+t+1))
        if t==3:
            for u,v in [(1,0),(0,1),(1,1),(2,-3)]:
                evaluated=[{**c,a+t+1+k//4:u**(t-k%4)*v**(k%4)}
                           for k,c in enumerate(cols)]
                assert rank(evaluated)-rank(cols)==g-1
    assert dim[1]-dim[0]==g-1
    print('a',a,'quadratic and cubic nullities',*dim,'evaluated span',g-1)


def det(M):
    if len(M)==0:return 1
    return sum((-1)**i*v*det([b[:i]+b[i+1:] for b in M[1:]])
               for i,v in enumerate(M[0]))


def span(g,q):
    # In coordinates e_i,f_i use the hyperplane with e_0 coefficient zero.
    # The Lagrangian graphs are e_i + sum_j A_ij f_j with A symmetric.
    rng=Random(1000*g+q)
    want=comb(2*g-1,q)-(comb(2*g-1,q-2) if q>=2 else 0)
    columns=[]
    points=0
    while len(columns)<2*want+4:
        points+=1
        A=[[0]*g for _ in range(g)]
        for i in range(g):
            for j in range(i,g):
                A[i][j]=A[j][i]=rng.randrange(-5,6)
        L=[[int(i==j) for j in range(g)]+A[i] for i in range(1,g)]
        assert all(sum(u[i]*v[i+g]-u[i+g]*v[i] for i in range(g))==0
                   for u,v in combinations(L,2))
        for B in combinations(L,q):
            columns.append({I:det([[u[j] for j in I] for u in B])
                            for I in combinations(range(1,2*g),q)})
    actual=rank(columns,10009)
    assert actual==want
    print('g',g,'degree',q,'graphs',points,'span mod 10009',actual,'expected',want)


if __name__=='__main__':
    for a in (5,7,9,11,19,25,31,59):check(a)
    for g,q in ((3,1),(3,2),(4,2),(4,3),(5,2),(5,3),(6,3)):span(g,q)
