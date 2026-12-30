"""Check the partial-trace scalars and the inverse on a binary pair."""
from fractions import Fraction
from math import factorial,comb,prod


def compositions(k,n):
    if n==1:
        yield (k,)
        return
    for i in range(k+1):
        for q in compositions(k-i,n-1):
            yield (i,)+q


def test(n,j,c):
    # Count every diagonal term over the former z position after the swap.
    basis=list(compositions(j,n))
    assert len(basis)==comb(n+j-1,j)
    count=0
    for a in compositions(j+c,n):
        val=sum(prod(comb(x,y) for x,y in zip(a,b))*factorial(c) for b in basis)
        scalar=Fraction(val,len(basis))
        assert scalar==Fraction(factorial(j+c),factorial(j)*comb(n+j-1,j))
        if c==1:
            assert 0<scalar<=1
        elif n>=4:
            assert (-1)**j*scalar > -2
        count+=1
    return count


def inverse():
    # E_yr s_yr in the negative model has positive sign for m odd.
    # The initial y degree is 1, the initial r degree is 2.
    pairs=[(i,j) for i in range(2) for j in range(3)]
    A=[[0]*6 for _ in pairs]
    for i,(u,v) in enumerate(pairs):
        if v:
            A[pairs.index((v-1,u+1))][i]+=v
        if 2-v:
            A[pairs.index((v,u))][i]+=2-v
    # A^{-1}=(A-I)/2 and the partial trace on the quadratic factor vanishes.
    for i in range(6):
        for j in range(6):
            assert sum(A[i][k]*A[k][j] for k in range(6))==A[i][j]+2*(i==j)
    for i in range(2):
        for j in range(2):
            assert sum(A[3*i+k][3*j+k] for k in range(3))==3*(i==j)
    return A


if __name__=='__main__':
    for n in (2,3,4,5,9,11):
        top=4 if n>=9 else 7
        count=sum(test(n,j,c) for j in range(top) for c in [1,2])
        print('n =',n,'tested diagonal entries',count,flush=True)
    print('binary operator',inverse())
