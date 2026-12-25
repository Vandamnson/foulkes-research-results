"""Check the three finite-cap identities at every individual power-sum monomial."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import prod, factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import parts
assert __debug__


@cache
def types(r):
    return [(tuple(t),Q(1,prod(i**m*factorial(m) for i,m in Counter(t).items())))
            for t in parts(r)]


def test(c,F,k,cnt):
    def weight(bit,u):
        return Q((-1)**((c+bit)*(k-1)),k)*(Q(3,5)**k)*(Q(2,7)**(u*k))*(Q(4,9)**(bit*k))
    for r in range(5):
        for s in range(4):
            for lam,p in types(r):
                for mu,q in types(s):
                    for bit in (0,1):
                        for u in range(5):
                            if u>F-bit+s-r:
                                continue
                            val=p*q*weight(bit,u)
                            cnt["site monomials"]+=1
                            # Remove i units of that letter, differentiating q_(+,ki).
                            row=Q(0)
                            for i in range(1,u+1):
                                term=next(x for t,x in types(r+i)
                                          if t==tuple(sorted(lam+(i,),reverse=True)))
                                assert u-i<=F-bit+s-r-i
                                row+=k*i*(lam.count(i)+1)*term*q*weight(bit,u-i)*Q(2,7)**(k*i)
                            assert row==k*u*val
                            # Transfer the bit into an extra positive cycle, or the
                            # absent bit into a negative one, at the original cap.
                            for missing in (0,1):
                                actual=k*val*(bit!=missing)
                                # For the given output bit power, the derivative
                                # requires an input bit equal to missing.
                                if bit==missing:
                                    cnt["zero derivatives"]+=1
                                    continue
                                degree=F-missing+s+missing-r-(1-missing)
                                assert degree==F-bit+s-r
                                ix=mu if missing else lam
                                typ=next(x for t,x in types(sum(ix)+1)
                                         if t==tuple(sorted(ix+(1,),reverse=True)))
                                kterm=k*(ix.count(1)+1)*typ*(p if missing else q)
                                kterm*=weight(missing,u)*Q(4,9)**(k*(-1)**missing)
                                rhs=(-1)**(k-1)*kterm
                                assert rhs==actual
                                cnt["reverse" if missing else "forward"]+=1
                                cnt["failures without the parity factor"]+=kterm!=actual
                            # For every larger or smaller resulting bit power, the
                            # two base bit choices must cancel.
                            for missing in (0,1):
                                for m in range(2,6):
                                    total=Q(0)
                                    for b in (0,1):
                                        i=m-(1-b if missing else b)
                                        shift=i if missing else -i
                                        if u>F-b+s-r+shift:
                                            continue
                                        ix=mu if missing else lam
                                        typ=next(x for t,x in types(sum(ix)+i)
                                                 if t==tuple(sorted(ix+(i,),reverse=True)))
                                        v=k*i*(ix.count(i)+1)*typ*(p if missing else q)
                                        v*=weight(b,u)*Q(4,9)**(k*i*(-1)**missing)
                                        total+=(-1)**(k*i-1)*v
                                    assert total==0
                                    cnt["cancelled powers tested"]+=1


if __name__=="__main__":
    cnt=Counter()
    for c in range(2):
        for F in (0,1,4):
            for k in range(1,5):
                test(c,F,k,cnt)
    for name,v in sorted(cnt.items()):
        print(name,v)
