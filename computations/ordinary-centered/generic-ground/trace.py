"""Full Schur decomposition versus the Casimir mean, in small dimensions."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, permutations
from math import comb, prod


def shapes(n,d,cap):
    if d==0:
        if n==0:
            yield ()
        return
    for i in range(min(n,cap),(n-1)//d,-1):
        for z in shapes(n-i,d-1,i):
            yield (i,)+z


def test(d,degree):
    r = comb(2*d-1,d)
    monomials = [tuple(m.count(i) for i in range(d))
                 for m in combinations_with_replacement(range(d),d)]
    assert len(monomials)==r

    @cache
    def weight(n,alpha):
        # The symmetric-power cycle recurrence, with weights sorted for caching.
        if min(alpha)<0:
            return 0
        if n<=1:
            return 1
        ans = 0
        for beta in monomials:
            limit = min([n]+[a//b for a,b in zip(alpha,beta) if b])
            for l in range(1,limit+1):
                w = tuple(sorted((a-l*b for a,b in zip(alpha,beta)),reverse=True))
                ans += weight(n-l,w)
        assert ans%n==0
        return ans//n

    signs = [(tuple(x-i for i,x in enumerate(p)),
              (-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:]))
             for p in permutations(range(d))]
    total = types = trace = within = low = 0
    mean = Q(2*d*(d-1)*degree*(r+degree),r+1)
    for shape in shapes(d*degree,d,d*degree):
        mult = sum(s*weight(degree,tuple(sorted((a+b for a,b in zip(shape,z)),reverse=True)))
                   for z,s in signs)
        assert mult>=0
        if not mult:
            continue
        dim = prod(Q(shape[i]-shape[j]+j-i,j-i) for i in range(d) for j in range(i+1,d))
        assert dim.denominator==1
        mass = int(dim)*mult
        eig = sum(a*(a+d-1-2*i) for i,a in enumerate(shape))-d*degree**2
        gap = shape[0]-shape[-1]
        assert gap**2<=2*eig
        total += mass
        types += 1
        trace += mass*eig
        if eig<=2*mean:
            low += mass
        if gap**2*r<=9*d*d*degree*(r+degree):
            within += mass
    assert total==comb(degree+r-1,degree)
    assert trace==total*mean and 2*within>=2*low>=total
    print('d, N, types, dimension, trace, mass at twice mean, mass at spread cutoff:',
          d,degree,types,total,trace,low,within)


if __name__=='__main__':
    for d,n in ((2,5),(3,0),(3,10),(3,20),(4,8),(4,12),(4,16),(5,5),(5,8),(5,12)):
        test(d,n)
