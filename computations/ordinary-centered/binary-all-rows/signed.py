"""Test the signed sum and its change with the degree on multirow models."""
from collections import Counter
from functools import cache
from transfer import check,base,sys
sys.path.insert(0,str(base/"binary-jets"))
from threshold import G,subset
assert __debug__


@cache
def cohomology(n,c):
    return check(n,c,0,n+1)[0]


def signed(n,c,N):
    out = Counter()
    for (s,ell,w),z in cohomology(n,c).items():
        if ell>=0 or s>N:
            continue
        for j,mult in enumerate(G(c,N-s)):
            out[w+j] += z*mult*(-1)**(-ell-1)
    return out


def marked(n,c0,c,N):
    out = Counter()
    for (s,ell,w),z in cohomology(n,c0).items():
        if ell<0 or s>N:
            continue
        for j,mult in subset(N-s,c,ell+1,c0+1).items():
            out[w+j] += z*mult
    return out


def main():
    equal = coeffs = rectangles = nonzero = 0
    for n in (2,3,4):
        c0 = n+1
        old = Counter()
        for N in range(10):
            value = signed(n,c0,N)
            assert all(value[w]>=old[w] for w in value.keys()|old.keys())
            old = value
            for c in range(c0+1,c0+5):
                result = signed(n,c,N)
                delta = marked(n,c0,c,N)
                for w in value.keys()|result.keys()|delta.keys():
                    assert result[w]==value[w]+delta[w]
                    coeffs += 1
                equal += 1
        # Relative site counts start at zero, the initial cluster has c0 sites.
        for a in range(c0,c0+5):
            for b in range(a+1,c0+5):
                S = signed(n,b,a-c0)
                T = signed(n,a,b-c0)
                sub = marked(n,c0,b,a-c0)
                add = marked(n,c0,a,b-c0)
                for w in S.keys()|T.keys()|sub.keys()|add.keys():
                    assert T[w]-S[w]>=add[w]-sub[w]>=0
                    nonzero += int(add[w]>sub[w])
                rectangles += 1
    print("signed tails versus marked expressions",equal)
    print("coefficient comparisons",coeffs)
    print("pairs of rectangles",rectangles)
    print("strict lower-bound coefficients",nonzero)


if __name__=="__main__":
    main()
