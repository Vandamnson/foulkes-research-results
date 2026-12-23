"""Exact containment coupling, its increment law and the binomial bound."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import comb,prod
assert __debug__


@cache
def law(A,k):
    if len(A)==1:
        return {(k,):F(1)}
    out = {}
    for i in range(k+1):
        for u,p in law(A[1:],k-i).items():
            out[(i,)+u] = p*A[0]**i*h(A[1:],k-i)/h(A,k)
    assert sum(out.values())==1
    return out


@cache
def h(A,k):
    if k<0:
        return F(0)
    if len(A)==1:
        return A[0]**k
    return sum(A[0]**i*h(A[1:],k-i) for i in range(k+1))


@cache
def coupling(A,k):
    # From size k-1 to k. Intersect the quantile intervals of the first count.
    if len(A)==1:
        return {((k-1,),(k,)):F(1)}
    def quantiles(t):
        c = F(0)
        for i in range(t+1):
            nxt = c+A[0]**i*h(A[1:],t-i)/h(A,t)
            yield c,nxt,i
            c = nxt
        assert c==1
    out = Counter()
    for x,y,i in quantiles(k-1):
        for u,v,j in quantiles(k):
            common = min(y,v)-max(x,u)
            if common<=0:
                continue
            assert j-i in (0,1)
            if i==j:
                for (a,b),p in coupling(A[1:],k-i).items():
                    out[(i,)+a,(j,)+b] += p*common
            else:
                for a,p in law(A[1:],k-j).items():
                    out[(i,)+a,(j,)+a] += p*common
    return out


def test(A,k):
    small,large = Counter(),Counter()
    change = [F(0)]*len(A)
    rows = coupling(A,k)
    for (a,b),p in rows.items():
        delta = [y-x for x,y in zip(a,b)]
        assert min(delta)>=0 and sum(delta)==1
        small[a] += p
        large[b] += p
        change[delta.index(1)] += p
    assert dict(small)==law(A,k-1) and dict(large)==law(A,k)
    coeff = [h(A,k-j)/h(A,k)-h(A,k-j-1)/h(A,k-1) for j in range(1,k+1)]
    assert min(coeff)>=0
    for a,p in zip(A,change):
        assert p==sum(v*a**j for j,v in enumerate(coeff,1))
    for a in A:
        assert sum(p for b,p in zip(A,change) if b<=a)<=sum(b for b in A if b<=a)/sum(A)
    return len(rows)


def shifts(A,k):
    r = h(A,k-1)/h(A,k)
    assert r>=h(A,k-2)/h(A,k-1)
    for j in range(k+1):
        assert prod(F(k-i,k) for i in range(j))<=h(A,k-j)/(h(A,k)*r**j)<=1
    for m in range(1,10):
        for z in (F(1,9),F(3,5),F(3),F(19)):
            p = r/(r+z)
            shifted = sum(comb(m,j)*z**(-j)*h(A,k-j) for j in range(m+1))
            ratio = shifted/((1+r/z)**m*h(A,k))
            assert 0<=1-ratio<=m*(m-1)*p**2/(2*k)
    return 36


if __name__=='__main__':
    pairs = laws = sums = 0
    for A in ((F(1),),(F(1,4),F(3,4)),(F(1,8),F(1,2),F(1,2)),
              (F(1,2),F(1,3),F(1,4),F(1,8),F(1,6)),
              (F(3,4),F(1,8),F(9,16),F(3,32))):
        for k in range(1,9):
            pairs += test(A,k)
            sums += shifts(A,k)
            laws += 1
    print('couplings',laws,'positive pairs',pairs,'binomial estimates',sums)
