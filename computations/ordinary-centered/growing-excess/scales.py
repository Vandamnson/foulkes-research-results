"""Numerical slack checks using exact integer powers at the stated endpoints.

A line c*X^e <= d*X^f at the cutoff propagates when e<=f.
Sums below are normalized by the right side, then checked termwise
for nonpositive exponents, with the total checked by rational arithmetic.
This checks only the indicated bounds, not the mathematical reductions.
"""
from fractions import Fraction as F


def at_cutoff():
    bits = 40000
    # Exponents below are given in units of 1/2000.
    def x(e):
        return (1 << ((bits//2000)*e)) if e>=0 else F(1,x(-e))
    checked = []
    def le(name, rhs, terms):
        coeff, power = rhs
        assert all(e<=power and c>=0 for c,e in terms)
        assert sum(c*x(e) for c,e in terms) <= coeff*x(power), name
        checked.append(name)

    le("full floor capacity", (1,780),
       [(12,82),(4,0)])  # (b−6aX^−.349)X^.39/2 > A+q
    le("quotient su and length", (1,0), [(6,-618),(9,-698)])
    le("localized u", (2,2082), [(1,2082),(10002,160),(1,80)])
    le("spare site", (1,780), [(10,80),(12,0)])
    le("dense old total", (F(1,2),2000), [(3,1980)])
    le("old count", (F(1,2),800), [(1,760),(1,0)])
    le("w", (F(1,2),2000), [(1,1960)])
    le("donor loss", (F(1,100),980), [(2,780)])
    le("record base", (1,2002), [(12,2000)])
    le("P and M", (1,81), [(4*20003,80)])
    le("h", (1,84), [(30012,80),(2,82)])
    le("dense new interval", (F(99,1000),980), [(2,780+84)])
    le("ordered separated costs", (1,782), [(2,780)])
    le("degree and count records", (1,14000), [(4**3*2**3,6000+3*84)])
    for base, U, V in [(1200,1030,970),(2000,1830,170)]:
        tag = str(base)
        le("forbidden "+tag, (F(99,100),V+base), [(8,84+2082)])
        le("free "+tag,(F(99,2000),base-168),
           [(1,U),(2,V),(2,84),(2,0)])
        f = 0 if base==1200 else 10001
        assert 10+26+F(391,1000)*f - (U-V)*F(10000,2000) <= -200
    assert 10+F(32,x(80))-F(10000,200)<=-30
    le("logarithm in the corollary",(1,2),[(2006*(bits+1),0)])
    # log(2a) <= (1+log2(a)); the ratio to a^.001 is decreasing here.
    print("power comparisons",len(checked),"at 2^40000", "pass")
    print("sparse and dense summation exponents pass")


def weight_check():
    # The independent weight lemma only needs a>2^320. Bound powers below
    # on each denominator using 2^(1/50)>1013/1000.
    assert F(1013,1000)**50 < 2
    def bound(e):   # lower bound on (2^320)^(e/2000)
        y = F(320*e,2000)
        k = int(y)
        return (2**k) * F(1013,1000)**int(50*(y-k))
    assert 4/bound(31)+F(32,27)/bound(15)+2/bound(517)<F(1,2)
    assert 10/bound(170)<F(1,2)
    assert bound(18)>=3
    assert F(8,1000)*10000-F(77,100)>=F(10000,200)
    print("independent weight bounds at 2^320 pass")


if __name__=="__main__":
    at_cutoff()
    weight_check()
