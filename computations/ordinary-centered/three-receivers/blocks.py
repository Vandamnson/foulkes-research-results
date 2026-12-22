"""Small symmetric-power constituents via weights and Weyl alternation."""
from collections import Counter
from functools import cache
from itertools import permutations
from math import comb
assert __debug__

@cache
def monomials(n,d):
    if n==1:return ((d,),)
    return tuple((i,)+a for i in range(d+1) for a in monomials(n-1,d-i))

@cache
def counts(n,d,m):
    weights=[Counter() for _ in range(m+1)]
    weights[0][(0,)*n]=1
    for w in monomials(n,d):
        for r in range(1,m+1):
            for a,v in weights[r-1].items():
                weights[r][tuple(x+y for x,y in zip(a,w))]+=v
    assert sum(weights[m].values())==comb(len(monomials(n,d))+m-1,m)
    return weights[m]

def char(m,d,lam):
    n=len(lam)
    assert m*d==sum(lam)
    w=counts(n,d,m)
    return sum((-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])*
               w[tuple(l+j-i for i,(l,j) in enumerate(zip(lam,p)))]
               for p in permutations(range(n)))

if __name__=='__main__':
    for m,d,lam in [(3,3,(4,4,1)),(4,3,(6,6)),(4,3,(4,4,4)),(6,3,(6,6,6)),
                  (6,3,(8,8,2)),(4,5,(8,8,4)),(4,3,(8,4))]:
        result=char(m,d,lam)
        assert result==1
        print('outer',m,'inner',d,'shape',lam,'multiplicity',result)
