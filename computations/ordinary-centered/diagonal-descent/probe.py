"""Check the shorter obstruction by expanding a determinant power and all terms of U."""
from family import determinant
from math import factorial,prod
from random import Random
assert __debug__


def coefficient(D,linear,m):
    # Repeatedly multiply by D+sum_j linear[j]*s_j, retaining squarefree terms.
    n=len(linear)
    L=[1]+[0]*((1<<n)-1)
    for _ in range(m):
        L=[D*v+sum(c*L[t^(1<<j)] for j,c in enumerate(linear) if t&(1<<j))
           for t,v in enumerate(L)]
    return L[-1]


def test(n,rng):
    total=0
    nonzero=0
    for _ in range(8):
        Y=[tuple(rng.randrange(-4,5) for j in range(n)) for i in range(n+1)]
        p=[(-1)**i*determinant(Y[:i]+Y[i+1:]) for i in range(n+1)]
        assert all(sum(v[j]*q for v,q in zip(Y,p))==0 for j in range(n))
        for i,y in enumerate(Y):
            Z=Y[:i]+Y[i+1:]
            linear=[determinant(Z[:j]+[y]+Z[j+1:]) for j in range(n)]
            c=coefficient(determinant(Z),linear,n+2)
            got=(-1)**i*y[0]*c
            assert got==(-1)**n*(factorial(n+2)//2)*y[0]*p[i]*prod(p)
            nonzero+=int(got!=0)
            total+=got
        assert total==0
    assert nonzero
    print('n',n,'frames',8,'nonzero signed terms',nonzero,'sums zero')


if __name__=='__main__':
    for n in (3,5,7,9):test(n,Random(n*113))
