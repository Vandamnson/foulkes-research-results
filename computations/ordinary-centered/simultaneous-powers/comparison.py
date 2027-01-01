"""Ordinary multiplicities at the boundary and on shorter walks.

At B+q<=2a every center loss uses only one excessive site. The exact
increments above the starting cap therefore give the sums in count().
"""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'marked-restriction'))
from boundary import centered,pleth

assert __debug__

@cache
def count(n,c,B,nu):
    assert 2*B+sum(nu)<=n*c and B+nu[0]<=2*c
    return centered(n,0,(B,)+nu)-sum(centered(n-1,j,nu) for j in range(B-c))


def check(a):
    tests=Counter()
    for k in range(4,a-2):
        B=a+k
        for q in (range(3,a-k+1) if a<=9 else (a-k,)):
            for l in range(3,k):
                for tail in combinations_with_replacement(range(1,q+1),l-1):
                    nu=(q,)+tail[::-1]
                    for b in range(a+1,min(B,a+3 if a<=9 else a+1)+1):
                        S=count(a,b,B,nu)
                        T=count(b,a,B,nu)
                        assert T>=S>=0
                        x=B-b
                        assert T-count(b-1,a,B,nu)>=S-count(a,b-1,B,nu)==centered(a-1,x,nu)
                        tests['steps']+=1
                        tests['strict steps']+=T-count(b-1,a,B,nu)>centered(a-1,x,nu)
                        if b==a+1 and q==a-k:
                            tests['boundary']+=1
                            tests['nonzero source']+=S!=0
                            prior=(all(B+i+v<=2*a+2 for i,v in enumerate(nu[:q],1))
                                   or B+q+nu[1]<=a+2*l or B+2*q<=2*a+4)
                            tests['outside three earlier tests']+=int(not prior)
                        if a<=8 and b==a+1 and q==a-k:
                            lam=(a*b-B-sum(nu),B)+nu
                            assert S==pleth(a,b,lam,0) and T==pleth(b,a,lam,0)
                            tests['direct']+=1
    assert tests['boundary']==sum(comb(a-k+l-2,l-1) for k in range(4,a-2)
                                  for l in range(3,k))
    print(a,dict(tests),flush=True)

if __name__=='__main__':
    for a in range(7,13):
        check(a)
        centered.cache_clear()
        pleth.cache_clear()
        count.cache_clear()
