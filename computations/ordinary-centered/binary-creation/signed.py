"""Direct alternating Koszul tails and the positive change-of-cap expression."""
import sys
from pathlib import Path
from collections import Counter
from functools import cache
from cutoff import homology

base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-jets"))
from threshold import G,subset

assert __debug__


def accumulate(dest,a,b,sign=1):
    terms = b.items() if isinstance(b,dict) else enumerate(b)
    for w,v in terms:
        if v:
            for k,u in a.items():
                dest[k+w] += sign*u*v


@cache
def signed(q,v,c,n):
    # n is the number of sites in excess of the initial cluster size.
    out = Counter()
    for j in range(v+1,n+1):
        for t in range(n-j+1):
            accumulate(out,homology(q,t,j,c),G(c,n-j-t),(-1)**(j-v-1))
    return out


def marked(q,v,cap,c,n):
    value = Counter()
    for j in range(v+1):
        for t in range(n-j+1):
            accumulate(value,homology(q,t,j,cap),subset(n-j-t,c,v-j+1,cap+1))
    return value


def main():
    coeffs = profiles = signs = 0
    for q in (3,4):
        for v in (1,2,3):
            cap = q+v
            for n in range(1,8):
                old = signed(q,v,cap,n)
                prev = signed(q,v,cap,n-1)
                assert all(old[w]>=prev[w] for w in old.keys()|prev.keys())
                for c in range(cap+1,cap+4):
                    current = signed(q,v,c,n)
                    gain = marked(q,v,cap,c,n)
                    for w in current.keys()|old.keys()|gain.keys():
                        assert current[w]==old[w]+gain[w],(q,v,n,c,w)
                        coeffs += 1
                    profiles += 1
                    if n>=v+2:
                        signs += 1
    print("signed tails versus marked expressions",profiles)
    print("with at least two exterior orders",signs)
    print("weight coefficients",coeffs)


if __name__=="__main__":
    main()
