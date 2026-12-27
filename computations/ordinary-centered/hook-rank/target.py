"""Common-column divisibility and the scalar exchange after polarization."""
from fractions import Fraction
from math import comb,factorial
from random import Random
from source import order
assert __debug__


def determinant(M):
    A=[list(row) for row in M]
    sign=divisor=1
    for j in range(len(A)-1):
        t=next((s for s in range(j,len(A)) if A[s][j]),None)
        if t is None: return 0
        if t!=j:
            A[j],A[t]=A[t],A[j]
            sign=-sign
        for i in range(j+1,len(A)):
            for k in range(j+1,len(A)):
                value=A[j][j]*A[i][k]-A[i][j]*A[j][k]
                A[i][k],rest=divmod(value,divisor)
                assert rest==0
        divisor=A[j][j]
    return sign*A[-1][-1]


def test(m,r,rng):
    # First m columns have negative inputs 0,...,m-1. The remaining m
    # use pairs (0,r-m),...,(0,r-1), including (0,0) if r=m.
    def draw(): return rng.randint(-9,9)
    A=[[draw() for i in range(2*m)] for j in range(2*m)]
    V=[[draw() for i in range(r)] for j in range(2*m)]
    f=draw() or 1
    b=[draw() or 2 for i in range(r)]
    def row(j,Q):
        lo=[f*V[j][i] for i in range(m)]
        hi=[b[0]*V[j][i]+b[i]*V[j][0] for i in range(r-m,r)]
        return [Q*x-y for x,y in zip(A[j],lo+hi)]
    values=[determinant([row(j,Q) for j in range(2*m)]) for Q in range(2*m+1)]
    power=order(values)
    assert power>=max(0,2*m-r)
    return power


def pairing(m,R):
    # Coefficient polynomials restricted to the two test directions.
    # Direct factorial pairing of
    #   D0^(R-m) (D0 E1 - D1 E0)^m
    # with the same polynomial on the dual coordinates.
    c=Fraction(0)
    for i in range(m+1):
        monomial_norm=factorial(R-i)*factorial(i)**2*factorial(m-i)
        c+=Fraction(comb(m,i)**2*monomial_norm,factorial(m)*factorial(R))
    assert c==sum(Fraction(comb(m,i),comb(R,i)) for i in range(m+1))
    assert c==Fraction(R+1,R-m+1)
    return c


if __name__=="__main__":
    rng=Random(72458)
    for d in (2,3,4):
        m=4*d
        for r in (m,m+1,m+d,2*m-1):
            R=max(m+d,r)
            R+=R%2
            power=test(m,r,rng)
            print('d m r R',d,m,r,R,'order',power,'required for division',
                  2*m-R,'pairing',pairing(m,R))
    for m in range(1,41):
        for R in range(m,3*m): pairing(m,R)
    print("1640 positive exchange factors")
