"""Inverse moments near the end of the support and the entropy transfer."""
from fractions import Fraction as Q
from math import prod, factorial, log, exp, lgamma
from collections import Counter
from itertools import product
from functools import cache
assert __debug__


@cache
def moment(d,k):
    return Q(d**k*factorial(d-k),factorial(d))


def main():
    cnt=Counter()
    for ns in [(11,7,3,4),(16,16,16,16),(20,1,2,5),(9,7,5,2,1)]:
        D=sum(ns)
        for hs in product(*(range(n+1) for n in ns)):
            h=sum(hs)
            r=moment(D,h)/prod(moment(n,k) for n,k in zip(ns,hs))
            assert r<=prod(3*n for n in ns)
            assert moment(D,h)<=3**h
            cnt["split factorials"]+=1
            cnt["above half"]+=2*h>D
            cnt["needs a prefactor"]+=r>1
    for D in (3,31,128,670):
        for h in range(D+1):
            n=D-h
            for l in sorted({0,n,n//2,min(n,1),min(n,2),min(n,3),max(0,n-2)}):
                assert moment(D,h+l)==moment(D,h)*Q(D**l*factorial(n-l),factorial(n))
                cnt["two-stage moments"]+=1
                cnt["last site degree"]+=h+l==D
                if not l:
                    continue
                for q in (1/16,1/64,1/128):
                    cost=l*log(D*q)+lgamma(n-l+1)-lgamma(n+1)
                    bound=l*log(2*exp(1)*q) if 2*h<=D else D*q
                    assert cost<=bound+1.e-8
                    cnt["log bounds"]+=1
                    if cost>0 and h>D/2:
                        cnt["near-end losses"]+=1
    for d in (128,512,2048,8192):
        # D=dm equal rows of length d. Delete all m horizontal strips.
        m=3
        D=m*d
        log_hook=sum(lgamma(d+i+1)-lgamma(i+1) for i in range(m))
        err=log_hook + D*log(m) - lgamma(D+1)
        assert 0<err<m*m*log(2*D)
        crude=D*log(D)-lgamma(D+1)
        assert crude>.98*D
        print("rectangle",d,"by",m,"log costs",round(crude,4),round(err,4))
    for k,v in cnt.items():
        print(k,v)
        assert v


if __name__=="__main__":
    main()
