"""Integer character calculations and rational bounds for Sections 4 and 5."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import prod, factorial, comb


def parts(n, cap=None):
    if not n:
        yield ()
    else:
        for k in range(min(cap or n,n),0,-1):
            for rest in parts(n-k,k):
                yield (k,)+rest


def mult(pi):
    return factorial(sum(pi))//prod(k**r*factorial(r) for k,r in Counter(pi).items())


def det(a):
    a = [row[:] for row in a]
    denom = sign = 1
    for i in range(len(a)):
        t = next((j for j in range(i,len(a)) if a[j][i]),None)
        if t is None:
            return 0
        if i!=t:
            a[i],a[t]=a[t],a[i]
            sign *= -1
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                val = a[i][i]*a[j][k]-a[j][i]*a[i][k]
                assert not val%denom
                a[j][k] = val//denom
        denom = a[i][i]
    return sign*denom


@cache
def complete(n,pi,m):
    # Pi acts on sum(pi) positions, with all other positions fixed.
    extra = n-sum(pi)
    h = [1]+[comb(extra+i-1,i) for i in range(1,m+1)]
    for r in pi:
        for i in range(r,m+1):
            h[i] += h[i-r]
    return h


@cache
def trace(n,nu,pi=()):
    if not nu:
        return 1
    h = complete(n,pi,nu[0]+len(nu))
    return det([[h[x-i+j] if x-i+j>=0 else 0 for j in range(len(nu))]
                for i,x in enumerate(nu)])


def dim(n,nu):
    # Hook-content product, in single-row blocks.
    if len(nu)>n:
        return 0
    l = len(nu)
    numerator = prod(nu[i]-nu[j]+j-i for i in range(l) for j in range(i+1,l))
    denom = prod(factorial(x+l-1-i) for i,x in enumerate(nu))
    for i,x in enumerate(nu):
        numerator *= factorial(n-i-1+x)//factorial(n-i-1)
    assert numerator%denom == 0
    return numerator//denom


def test():
    character_tests = sign_tests = 0
    for n in [256,384,512]:
        for nu in [(n,), (n,n-1), (3*n,n,20,6), (16,)*8, (6,)*20,
                   (n//2,)*3+(19,7,1), (128,64,32,16,8,4,2,1)]:
            assert len(nu)<=n//4
            D=dim(n,nu)
            assert trace(n,nu)==D
            # alpha=1/4, t=4/5, rho=1/8
            beta=1-F(37,40)**2
            V=prod(1+beta*x/(4*n) for x in nu)
            for j in range(2,9):
                error=17**(2*j)*(F(64,25)*F(12,25)**3)**(n//4)
                assert error<F(1,10**12)
                signed=total=0
                major=0
                for pi in parts(j):
                    tr=trace(n,nu,pi)
                    rank=j-len(pi)
                    assert F(abs(tr),D)<=error+V**(-rank)
                    signed+=(-1)**rank*mult(pi)*tr
                    major+=mult(pi)*V**(-rank)
                    total+=mult(pi)
                    character_tests+=1
                assert signed>=0 and signed%factorial(j)==0
                assert total==factorial(j) and major==prod(1+i/V for i in range(j))
                assert F(signed,D)<=major+error*total
                sign_tests+=1
    print("Permutation character inequalities at ranks 256, 384 and 512:",character_tests)
    print("Sign projector traces and cycle products:",sign_tests)
    print("All exceptional probability bounds are below 10^-12.")


if __name__=="__main__":
    test()
