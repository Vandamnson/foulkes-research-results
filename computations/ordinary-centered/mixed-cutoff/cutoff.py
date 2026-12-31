"""Check local contraction commutators, the scalar estimate and (2) in Profiles.

Everything is evaluated exactly. For the matrix identity use a formal
two-term coefficient (weights at i and i-1). For the exponential test
take exp(t)=101/100 and compare rational quantities before taking logs.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import prod


def tuples(total,n):
    if n==1:
        yield (total,)
        return
    for h in range(total+1):
        for y in tuples(total-h,n-1):
            yield (h,)+y


def replace(x,a,inc):
    return x[:a]+(x[a]+inc,)+x[a+1:]


def identity():
    # Compare both products in (2) on monomials, including truncation.
    checks = 0
    for p,r in ((2,2),(2,3),(3,2)):
        for C in range(1,6):
            for i in range(C+1):
                for j in range(i+1):
                    for x,y in product(tuples(i,p),tuples(j,r)):
                        for a,b,k,l in product(range(p),range(p),range(r),range(r)):
                            # Row (a,k), column (b,l).
                            left,right = Counter(),Counter()
                            if i<C:
                                x1,y1 = replace(x,b,1),replace(y,l,1)
                                if x1[a] and y1[k]:
                                    left[0,replace(x1,a,-1),replace(y1,k,-1)] += x1[a]*y1[k]
                            if x[a] and y[k]:
                                left[1,replace(replace(x,a,-1),b,1),
                                     replace(replace(y,k,-1),l,1)] -= x[a]*y[k]
                            P = {replace(replace(x,a,-1),b,1): x[a]} if x[a] else {}
                            Q = {replace(replace(y,k,-1),l,1): y[k]} if y[k] else {}
                            for z,u in P.items():
                                for w,v in Q.items():
                                    right[1,z,w] -= u*v
                            if i<C:
                                if a==b:
                                    P[x] = P.get(x,0)+1
                                if k==l:
                                    Q[y] = Q.get(y,0)+1
                                for z,u in P.items():
                                    for w,v in Q.items():
                                        right[0,z,w] += u*v
                            assert left==right
                            checks += 1
    print('formal commutator entries',checks)


def local():
    checks = 0
    for K in (2,3,9,57,1000):
        for i in range(1,301):
            # ratio u_i/u_{i-1} bounded from below by (2i+1)/(2i+2)
            assert (K+i-1)*(2*i+2)**2 >= (K+i)*(2*i+1)**2
            for j in range(i+1):
                for a,b in product((i,-1),(j,-1)):
                    # multiply through (3) by 4*(2i+2)/u_{i-1}
                    lhs=4*(2*i+1)*(1+a)*(1+b)-4*(2*i+2)*a*b
                    assert lhs >= (2*i+2)*(2+3*(a+b))
                    checks += 1
    print('local inequality eigenvalue pairs',checks)


@cache
def dimension(mu):
    n = len(mu)
    den = prod(j-i for j in range(n) for i in range(j))
    num = prod(mu[i]-mu[j]+j-i for j in range(n) for i in range(j))
    assert num%den==0
    return num//den


def shapes(n,top):
    if not n:
        yield ()
        return
    for m in range(top+1):
        for tail in shapes(n-1,m):
            yield (m,)+tail


def signed_moment():
    cases = strict = mixed = 0
    y = Fraction(101,100)
    for a in range(2,6):
        for g in (1,2):
            r = a+g-1
            for parts in shapes(a-1,2*a):
                mu = parts+(0,)*g
                assert len(mu)==r
                if sum(mu)>a*r or mu[0]<a:
                    continue
                u = [((y-1)*max(h-a,0)-(1-1/y)*max(a-h,0))/r for h in mu]
                bound = 1/prod(1-h for h in u)
                hist = Counter()
                for eta in product(*(range(t,s+1) for s,t in zip(mu,mu[1:]))):
                    hist[sum(mu)-sum(eta)] += dimension(eta)
                assert sum(hist.values())==dimension(mu)
                actual = sum(count*y**(k-a) for k,count in hist.items())/dimension(mu)
                assert actual<=bound
                cases += 1
                strict += actual<bound
                mixed += min(u)<0<max(u)
    print('signed flag bounds',cases,'strict',strict,'both signs',mixed)


if __name__=='__main__':
    identity()
    local()
    signed_moment()
