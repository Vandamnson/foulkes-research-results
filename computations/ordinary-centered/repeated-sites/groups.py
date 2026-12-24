"""Power sums of multisets, and an independent Weyl coefficient check."""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import factorial, prod
from pathlib import Path
import sys
base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base/"common-roots"),str(base/"slot-complex")]
from full import chi, classes
from cluster import parts
from polarization import product_schur
assert __debug__


def convolve(a,b):
    out=Counter()
    for p,x in a.items():
        for q,y in b.items():
            out[tuple(sorted(p+q,reverse=True))]+=x*y
    return out


@cache
def law(d,m):
    out=Counter()
    for p,z in classes(m):
        term={():Fraction(1,z)}
        for j in p:
            term=convolve(term,{tuple(i*j for i in q):Fraction(1,w) for q,w in classes(d)})
        for q in term:
            assert d*m-len(q)>=d*(m-len(p))
        out.update(term)
    assert sum(out.values())==1
    return out


def average(m,x):
    v=sum(x**(m-len(p))/z for p,z in classes(m))
    assert v==prod(1+j*x for j in range(m))/factorial(m)
    return v


def main():
    tally=Counter()
    cases=[((e,m),) for e in (1,2,3,4) for m in range(1,12//e+1)]
    cases += [((2,m),(d,n)) for m in (1,2,3) for d in (1,2,3)
              for n in (1,2,3) if 2*m+d*n<=11]
    for groups in cases:
        coeff={():Fraction(1)}
        for d,m in groups:
            coeff=convolve(coeff,law(d,m))
        t=sum(d*m for d,m in groups)
        ordinary=product_schur(3,groups)
        for shape in parts(t):
            expected=sum(chi(shape,p)*c for p,c in coeff.items())
            assert expected.denominator==1 and expected>=0
            tally["integral Schur coefficients"]+=1
            if len(shape)<=3:
                assert ordinary[shape+(0,)*(3-len(shape))]==expected
                tally["Weyl matches"]+=1
            tally["vanishing coefficients"]+=not expected
        for Y in range(2,14):
            x=Fraction(2,Y)
            cost=sum(c*x**(t-len(p)) for p,c in coeff.items())
            envelope=prod(average(m,x) for d,m in groups)
            assert cost<=envelope
            tally["cycle cost comparisons"]+=1
            tally["strict cost comparisons"]+=cost<envelope
    for m in range(1,27):
        for Y in range(2,m+1):
            assert average(m,Fraction(2,Y))<=Fraction(9,Y)**m
            tally["product bounds"]+=1
    print("products",len(cases))
    for key,v in sorted(tally.items()):
        print(key,v)


if __name__=="__main__":
    main()
