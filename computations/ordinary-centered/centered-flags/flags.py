"""Exact checks of the flag formula at a one-coordinate stretch and shape tests."""
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb, factorial, prod
from check import W, dim, interlace, parts

assert __debug__


def flag_polynomial(shape, r):
    # Expand product_j (1 + z sum_{i<=h_j} P_i), with P Dirichlet(1,...,1).
    poly=Counter({(0,)*r:1})
    for j in range(1,shape[0]+1):
        out=poly.copy()
        for idx,row in enumerate(shape):
            if row<j:
                break
            for mon,c in poly.items():
                out[mon[:idx]+(mon[idx]+1,)+mon[idx+1:]]+=c
        poly=out
    ans=Counter()
    for e,c in poly.items():
        k=sum(e)
        ans[k]+=Fraction(c*prod(factorial(t) for t in e)*factorial(r-1),
                         factorial(r+k-1))
    return ans


def branch_polynomial(shape,r):
    ans=Counter()
    for eta in interlace(shape,r):
        degree=sum(shape)-sum(eta)
        count=dim(eta,r-1)
        for j in range(degree+1):
            ans[j]+=Fraction(count*comb(degree,j),dim(shape,r))
    return ans


def rank_tests():
    cases=0
    integrals=0
    for l in range(1,7):
        for t in range(1,16):
            for rho in parts(t,l):
                if l>=2 and t<=9:
                    assert flag_polynomial(rho,l)==branch_polynomial(rho,l)
                    integrals+=1
                for r in range(l+1,l+7):
                    k=r-l
                    heights=[sum(x>=j for x in rho) for j in range(1,rho[0]+1)]
                    selected=sorted(heights,key=lambda h:min(h,r-h),reverse=True)[:r]
                    tall=sum(2*h>l for h in selected)
                    A=sum(min(x,r) for x in rho)
                    assert A>=W(rho,r)
                    assert W(rho,r)*l<=r*W(rho,l)+k*tall*l
                    assert 2*A>=tall*l
                    cases+=1
    print("Exact flag polynomial identities",integrals)
    print("Rank and column inequalities",cases)


def family():
    getcontext().prec=45
    a=Decimal(2**17)
    b=a+1
    assert a>=5120*(2*a).ln()
    assert a>=2000*(a+1).ln()
    assert a/2-1>=1000*(a+1).ln()
    assert a*a/16>=384*(a+1)*(a+1).ln()
    print("Endpoint a=131072, b=131073")
    print("Target column sum versus threshold", a*a/2, (1000*a*b.ln()).quantize(Decimal("0.01")))
    print("Target squared distance versus threshold", a*a/16,
          (320*a*b.ln()).quantize(Decimal("0.01")))
    print("Source and interval endpoint tests passed")


if __name__=="__main__":
    rank_tests()
    family()
