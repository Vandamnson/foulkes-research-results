"""Test the formal series past the end of the finite binary strings."""
from collections import Counter
from pathlib import Path
from math import comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-jets"))
from threshold import subset, G, mul
assert __debug__


def series(L,v,n,c):
    # Single-shift piece starting at m=L, offset 2-v, from the
    # shape (3^v,2^(L-v-2)) below the first two rows.
    d,p = 2-v,2*L-4+v
    P = p+2*d
    assert P==2*L-v
    formal = Counter({d+t:u for t,u in subset(n-L,c,v+1,1).items()})
    # Compute the signed negative part in finite strings, including
    # their second endpoints. Also assemble the formal part directly.
    real = Counter()
    total = Counter()
    for j in range(v+1,min(c,n-L)+1):
        offset = d+comb(j+1,2)
        last = L*c-P-j
        assert last>=0
        sign = (-1)**(j-v-1)
        poly = mul(G(c-j,j),G(c,n-L-j))
        for k,x in enumerate(poly):
            total[offset+k] += sign*x
            real[offset+k] += sign*x
            real[offset+k+last+1] -= sign*x
    assert formal==+total and min(total.values(),default=0)>=0
    # Independently use the nonnegative cohomology and remove the
    # fixed vertical row, with its multiplicity one at each m >= L.
    small = Counter({d:(-1)**(v+1)})
    for j in range(min(c,n-L,v)+1):
        offset = d+comb(j+1,2)
        for i,x in enumerate(mul(G(c-j,j),G(c,n-L-j))):
            small[offset+i] += (-1)**(v-j)*x
    assert all(small[i]==formal[i] for i in small.keys()|formal.keys())
    return formal,real,p


def main():
    C = Counter()
    first = None
    for L in range(4,9):
        for v in range(1,L-2):
            for c in (L,L+2,2*L):
                prev = Counter()
                for n in range(L,4*L+5):
                    formal,real,p = series(L,v,n,c)
                    assert all(formal[i]>=prev[i] for i in formal.keys()|prev.keys())
                    C["formal series comparisons"] += 1
                    prev = formal
                    for B in range(3,(n*c-p)//2+1):
                        assert real[B]>=0
                        if B<L*c-p-3+v+2:
                            assert formal[B]==real[B]
                            C["inside the endpoint allowance"] += 1
                        if formal[B]!=real[B]:
                            if first is None:
                                first = L,v,n,c,B,formal[B],real[B]
                            C["unequal at nonnegative binary highest weight"] += 1
                            if B>L*L:
                                C["unequal above height squared"] += 1
    assert C["unequal above height squared"]>0
    print("first difference L v n c B formal finite",*first)
    for key in sorted(C):
        print(key,C[key])


if __name__=="__main__":
    main()
