"""Unsigned source checks with no old even variables or old degree zero."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "two-sided-complement"))
from check_identity import add, comp, direct, dual, extract, parts, unit


def odd_only(t, a, k, ext):
    # Two variables in each auxiliary alphabet. A monomial is determined by
    # a subset of the odd alphabet and the two auxiliary symmetric monomials.
    f = [unit(k+4)] + [Counter() for _ in range(a)]
    for odd in product((0,1),repeat=k):
        for h in range(3):
            l = t+h-sum(odd)
            if not 0<=l<=2:
                continue
            for z,r in product(comp(l,2),comp(h,2)):
                val = odd+z+r
                power = (range(a,0,-1) if ext^(sum(odd)%2) else range(1,a+1))
                for j in power:
                    for x,coef in f[j-1].items():
                        if sum(x[-4:-2])+l<=2 and sum(x[-2:])+h<=2:
                            f[j][add(x,val)] += coef
    return f[-1]


def check():
    count = Counter()
    for a,b in [(2,3),(2,4),(3,4),(3,5),(4,5),(4,6)]:
        for t in range(4):
            q = b+t
            for k in range(5):
                F = odd_only(t,a,k,q%2)
                for lam in parts(a*b,a):
                    theta = tuple(q-x for x in lam[::-1] if q>x)
                    kappa = tuple(x-q for x in lam if x>q)
                    beta = tuple(x-k for x in theta if x>k)
                    if max(sum(beta), sum(kappa))>2:
                        continue
                    v = (dual(theta)+(0,)*k)[:k]
                    actual = direct(b,a,0,tuple(x for x in lam if x))
                    upper = extract(F,(),v,beta+(0,)*(2-len(beta)),
                                    kappa+(0,)*(2-len(kappa)))
                    assert actual<=upper
                    count[t] += 1
                    count[10+t] += int(actual>0)
    for t in range(4):
        print("old degree",t,"unsigned comparisons",count[t],"positive",count[t+10])


if __name__=="__main__":
    check()
