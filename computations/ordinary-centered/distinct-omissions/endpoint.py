"""Direct weight enumeration and alternation for the small endpoint."""
from collections import Counter
from itertools import combinations_with_replacement,permutations
from math import comb
assert __debug__

def coefficient(a,b,lam):
    weights=[(i,j,b-i-j) for i in range(b+1) for j in range(b-i+1)]
    mult=Counter(tuple(map(sum,zip(*choices)))
                 for choices in combinations_with_replacement(weights,a))
    assert sum(mult.values())==comb(len(weights)+a-1,a)
    delta=(2,1,0)
    terms=[]
    for p in permutations(range(3)):
        v=tuple(lam[i]+delta[i]-delta[p[i]] for i in range(3))
        sign=(-1)**sum(k>j for i,k in enumerate(p) for j in p[i+1:])
        terms.append(sign*mult[v])
    print('outer',a,'inner',b,'lambda',lam,'signed weights',terms,'multiplicity',sum(terms))
    return sum(terms)

if __name__=='__main__':
    for lam in [(7,4,4),(6,5,4),(5,5,5)]:
        left=coefficient(3,5,lam)
        right=coefficient(5,3,lam)
        assert left==int(lam==(7,4,4)) and left<=right
