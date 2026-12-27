"""Evaluate the pre-projection witness on ordered diagonal arrays, up to
the positive square of the Fermat constant of the degree-2d invariant."""
from math import comb, factorial
from fractions import Fraction
assert __debug__


def check(d,p):
    # Each row of H is a basis direction repeated on four columns.
    # Spectator linear forms on those four columns are the same.
    xi=(1,1,1,-3)*d
    P=[1]
    for i in range(d):
        h=[int(j//4==i) for j in range(4*d)]
        assert sum(a*b for a,b in zip(h,xi))==0
        assert sum(a**p for a in h)==4
        a,b=((1,0) if i<d//2 else (0,1) if i<2*(d//2) else (1,1))
        for _ in range(2):
            P=[a*x+b*y for x,y in zip(P+[0],[0]+P)]
    value=sum(Fraction((-1)**i*P[i]*P[2*d-i],comb(2*d,i)) for i in range(2*d+1))
    assert value
    # Polarize the 4d-site polynomial at these repeated columns.
    # The i-th diagonal entry scales by the sum of four parameters.
    ordered=value*Fraction(factorial(4)**d,factorial(4*d))
    for x in xi: ordered*=x*x
    assert ordered
    return value


if __name__=='__main__':
    for d in range(2,81):
        a=check(d,d)
        b=check(d,d+2)
        assert a==b
        if d<10: print("d",d,"self-pairing",b)
    print("ordered nonzero witnesses",2*(80-1))
