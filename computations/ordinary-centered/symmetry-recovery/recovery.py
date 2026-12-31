"""Check both character estimates with the additional input rectangle."""
from collections import Counter
from fractions import Fraction
from itertools import accumulate, product
from math import comb, factorial, prod
from tworow import K, trace, partitions, projected


def correction(n):
    w = 31*(n-1)-36
    D = 2*w*(n-3)
    gamma = [w*(n-3)]*3+[w]*(n-3)
    assert max(gamma)<=D and sum(gamma)==2*D
    return D, gamma


def old_spaces(init, r, u):
    # The old r-2 equal entries start after the two largest positions.
    a, b = init[:2]
    t = r-2
    assert len(set(init[2:r]))==1
    sym = alt = 0
    for cy in partitions(t):
        size = factorial(t)//prod(d**z*factorial(z) for d,z in Counter(cy).items())
        value = trace([(a,1),(b,1)]+[(init[2],d) for d in cy]
                      +[(w,1) for w in init[r:]],u)
        sym += size*value
        alt += size*value*(-1)**(t-len(cy))
    assert sym%factorial(t)==alt%factorial(t)==0
    return sym//factorial(t),alt//factorial(t)


def trial(r,m,s,J):
    n = r+m
    ell = 2*(m//2)
    D0, target = correction(n)
    D1, source = correction(r)
    H = D0+D1+ell*J*(s+1)
    c = 40*H
    u = n*c//2
    rest = [c]*(r-2)+[s]*m
    big = 2*u-sum(rest)
    initial = [(big+1)//2, big//2]+rest
    assert (u-m*s-1)//H >= 2*(2*r-1)
    assert min(v-c*i for i,v in enumerate(list(accumulate(initial))[:-1],1))>=2*H
    sym,alt = old_spaces(initial,r,u)
    dim = K(initial,u)
    large = K([x+y for x,y in zip(initial,source+[0]*m)],u+D1)
    small = K([c-y for y in target],u-D0)
    assert 0<min(sym,alt)<=max(sym,alt)<=dim
    assert large>=factorial(r-2)*max(sym,alt)
    b = ell-2
    W = Fraction((2*J+1)**b,b*(J*b+1))
    assert small*2*comb(r,2)>=large*W
    for order, mult in projected(n,c,u)[:2]:
        assert order*mult>=small
        assert mult*2*comb(r,2)*order>=factorial(r-2)*max(sym,alt)*W
    return min(sym,alt),max(sym,alt),large,small


if __name__=="__main__":
    rows = [trial(r,m,s,J) for r,m,(s,J) in product(
        (5,6,7), (4,5,6), ((0,1),(1,3),(2,19)))]
    print("Two-sided tests",len(rows),"character pairs",4*len(rows))
    print("Last pair of input character dimensions and ordered intermediate dimensions")
    print(*rows[-1])
