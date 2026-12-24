"""Exact cancellation at tied heights in a model for the alternating integral."""
from fractions import Fraction as R
from functools import cache
from itertools import permutations
from math import comb, prod
assert __debug__


@cache
def binomial(L,t):
    return comb(L,t)


def test(L,h):
    m=len(h)
    # Coefficient of y^(h+delta) in Vandermonde(y) * prod (1+y_i)^L.
    shifted=[v+m-i-1 for i,v in enumerate(h)]
    coeff=0
    for p in permutations(range(m)):
        sign=(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        coeff+=sign*prod(binomial(L,h[i]+j-i) for i,j in enumerate(p))
    # Dual Cauchy and the hook-content formula for the transposed diagram.
    ref=R(1)
    for i,v in enumerate(h):
        for j in range(v):
            ref*=R(L+i-j,v-j+sum(t>j for t in h[i+1:]))
    assert coeff==ref and coeff>0
    # Compare with the alternant at the shifted saddle times exact scalar masses.
    y=[R(k,L-k) for k in shifted]
    det=prod(x-t for i,x in enumerate(y) for t in y[i+1:])
    estimate=det*prod(binomial(L,k) for k in shifted)
    assert estimate>0
    return abs(coeff/estimate-1)


def main():
    count=0
    for m in range(2,7):
        maxes=[]
        for L in (120,480,1920):
            samples=[(L//3,)*m, (L//2,)*m, (2*L//3,)*m,
                     tuple(L//2-i//2 for i in range(m)),
                     tuple(L//2-i*(L//30) for i in range(m))]
            errors=[test(L,h) for h in samples]
            maxes.append(max(errors))
            count+=len(samples)
        assert all(x>y>0 for x,y in zip(maxes,maxes[1:]))
        print("rank",m,"worst relative errors at 120, 480, 1920",*(f"{float(z):.6f}" for z in maxes))
    print("exact alternant and hook-content matches",count)


if __name__=="__main__":
    main()
