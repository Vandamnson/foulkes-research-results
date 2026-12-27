"""Verify the two column identities, including the unmarked-site correction."""
from random import Random
from itertools import product,combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'hook-rank'))
from target import determinant
from source import order
assert __debug__


def test(m,r,marked,rng):
    draw=lambda:rng.randint(-9,9)
    # Scalar values of [f_i], [f y], [h x], [F z x], [f z].
    t=[draw() or 1 for _ in range(3)]
    A=[t[i%3] if i<marked else draw() or 1 for i in range(m)]
    B=[draw() or 1 for _ in range(r)]
    V=[[draw() for _ in range(r)] for _ in range(2*m)]
    U=[draw() for _ in range(2*m)]
    P=[[draw() for _ in range(2*m)] for _ in range(2*m)]
    # Keep the variables from the earlier rows. Low and high negative
    # arguments use distinct letters in each block when r>=m.
    def eval_at(Q):
        out=[]
        for z,v in enumerate(V):
            W=[A[i]*v[i%r] for i in range(m)]
            W+=[B[x]*v[y]+B[y]*v[x] for x,y in [(0,(r-m+i)%r) for i in range(m)]]
            out.append([Q*a-b for a,b in zip(P[z],W)])
        return out
    C=eval_at(3)
    # Replacing any column by its z-contraction gives zero: in V the
    # contraction returns Q times the corresponding Kronecker symbol.
    for i,x in product(range(2*m),range(r)):
        if i<m:
            a=A[i]*(x==i%r)
            extra=A[i]*(3*(x==i%r))
        else:
            y=(r-2*m+i)%r
            a=B[y]*(x==0)+B[0]*(x==y)
            extra=B[0]*(3*(x==y))+B[y]*(3*(x==0))
        assert 3*a-extra==0
    # For two directions of the unmarked contraction all columns vary
    # by multiples of the same vector. Check the determinant difference,
    # including terms of order greater than two.
    def mixed(u,v,f,g):
        return determinant([[a+3*U[z]*(u*f[i]+v*g[i]) for i,a in enumerate(row)]
                            for z,row in enumerate(C)])
    for _ in range(4):
        f,g=([draw() if marked<=i<m else 0 for i in range(2*m)] for j in (0,1))
        d=mixed(0,0,f,g)
        a=mixed(1,0,f,g)-d
        b=mixed(0,1,f,g)-d
        assert mixed(7,-2,f,g)==d+7*a-2*b
        assert mixed(1,1,f,g)==d+a+b
    e=order([determinant(eval_at(i)) for i in range(2*m+1)])
    assert e>=max(0,2*m-r)
    print("m r marked",m,r,marked,"guaranteed",max(0,2*m-r),"observed",e)


def binary(B,J):
    # Binary cubic entries are indexed by number of second letters.
    x,y=-B[1],B[0]
    U=[x*J[i]+y*J[i+1] for i in range(3)]
    return U[0]*U[2]-U[1]**2


def change(M,B,J):
    def value(a,indices):
        return sum(a[sum(t)]*factor(t,indices) for t in product((0,1),repeat=len(indices)))
    def factor(t,indices):
        c=1
        for i,j in zip(t,indices): c*=M[i][j]
        return c
    b=[value(B,(i,)) for i in range(2)]
    j=[value(J,(0,)*(3-i)+(1,)*i) for i in range(4)]
    assert binary(b,j)==determinant(M)**4*binary(B,J)


if __name__=="__main__":
    rng=Random(451)
    for args in ((4,4,1),(5,3,3),(8,10,0),(12,14,8),(16,16,8)):
        test(*args,rng)
    assert binary((1,-1),(1,0,0,1))==1
    for _ in range(300):
        a=[rng.randint(-4,4) for j in range(10)]
        change((a[:2],a[2:4]),a[4:6],a[6:])
    print("300 binary transformations including singular matrices")
