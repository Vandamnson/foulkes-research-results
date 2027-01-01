"""Exact scalar integration under the individual caps in Section 3."""
from itertools import combinations_with_replacement,product
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'site-differentiation'))
from differential import insert

assert __debug__

def test(caps):
    r=len(caps)
    x=2
    assert min(caps)>=x+1 and sum(caps)-max(caps)>=2*(x+r)-1
    # The simultaneous derivative and the product of site derivatives.
    piv={}
    image={}
    total=0
    for w in product(*(range(c+1) for c in caps)):
        if sum(w)!=r+x:
            continue
        total+=1
        first={w[:j]+(v-1,)+w[j+1:]:v for j,v in enumerate(w) if v}
        last={tuple(t-1 for t in w):prod(w)} if min(w) else {}
        row=insert(piv,first,last)
        if row:
            insert(image,row)
    # The centered quadratic space in r-1 independent differences.
    assert len(image)==(r-1)*r//2
    print(caps,'monomials',total,'centered',total-len(piv),'image',len(image))

if __name__=='__main__':
    for r in (4,5):
        for c in combinations_with_replacement(range(3,7),r):
            if sum(c)-max(c)<2*(2+r)-1:
                continue
            # Test all minimal cap patterns in componentwise order.
            if any(c[i]>3 and sum(c)-1-max(c[:i]+(c[i]-1,)+c[i+1:])>=2*(2+r)-1
                   for i in range(r)):
                continue
            test(c)
