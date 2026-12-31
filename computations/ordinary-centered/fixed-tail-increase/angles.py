"""Exact finite checks for Angles.md with binary slots, using only the standard library.

These check the maximal projection, orthogonal decomposition, norm estimate
and endpoint arithmetic. They do not check cohomology or the conjecture.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial
from random import Random


def choose(a,b):
    return comb(a,b) if 0 <= b <= a else 0


def maximal(i,k,e,x,y):
    """Split [U,v]^e U1^(i-e) v1^(k-e) into A,Y,v and read Y1^y."""
    t = i+k-x-y
    assert 0 <= e <= k <= t and e <= x and e <= i
    scalar = choose(i-e, x+y-e)
    assert scalar > 0
    inner = 0
    for j in range(e+1):
        # n second letters in U, split as j,0,n-j
        val = sum((-1)**n * comb(e,n) * choose(n,j) * choose(i-n,y)
                  * choose(i-n-y,x-j) for n in range(j,e+1))
        target = (-1)**j * comb(e,j)
        assert val == scalar*target*choose(x+y-j,y)
        inner += val*target*factorial(x-j)*factorial(j)*factorial(t-e+j)*factorial(e-j)
    assert inner > 0


def rank(a):
    a = [list(map(Fraction,row)) for row in a]
    r = 0
    for col in range(len(a[0])):
        pivot = next((j for j in range(r,len(a)) if a[j][col]),None)
        if pivot is None:
            continue
        a[r],a[pivot] = a[pivot],a[r]
        for j in range(r+1,len(a)):
            factor = a[j][col]/a[r][col]
            a[j] = [x - factor*y for x,y in zip(a[j],a[r])]
        r += 1
    return r


@lru_cache(None)
def pair_projection(T,y,r0,n):
    """Discarded fraction on w1^(T-n) w2^n Y1^y."""
    assert T >= y >= r0 >= 1 and 0 <= n <= T
    rows = list(range(max(0,n-y),n+1))
    cols = list(range(max(0,n-y+r0),n+1))
    # Columns of E_{Y,w}^{(r0)} at this weight.
    transfer = [[choose(u,u-j)*choose(T+r0-u,r0-u+j)
                 for j in rows] for u in cols]
    assert rank(transfer) == len(cols)
    metric = [factorial(j)*factorial(T-j)*factorial(n-j)*factorial(y-n+j)
              for j in rows]

    def dot(a,b):
        return sum(x*y*m for x,y,m in zip(a,b,metric))

    # The p-th vector is the (n-p)-th divided lowering of the two-row highest
    # line [w,Y]^p w1^(T-p) Y1^(y-p).
    basis = []
    discard = Fraction()
    complete = Fraction()
    for p in range(min(y,n)+1):
        z = [sum((-1)**l * comb(p,l) * choose(T-p,j-l)
                 * choose(y-p,n-p-j+l) for l in range(p+1)) for j in rows]
        assert dot(z,z) > 0 and all(dot(z,b) == 0 for b in basis)
        basis.append(z)
        weight = Fraction(z[-1]**2 * metric[-1],dot(z,z))
        complete += weight
        if p > y-r0:
            assert all(dot(z,b) == 0 for b in transfer)
            discard += weight
    assert complete == 1
    assert len(basis) == len(rows) and len(cols) == min(y-r0,n)+1
    return discard


def tail(T,e,y,r0):
    norm = [comb(e,n)**2 * factorial(T-n)*factorial(n)**2*factorial(e-n)
            for n in range(e+1)]
    total = sum(norm)
    discarded = sum(a*pair_projection(T,y,r0,n) for n,a in enumerate(norm))
    bound = Fraction(e,T)**(y-r0+1)
    assert discarded/total <= Fraction(sum(norm[y-r0+1:]),total) <= bound
    return int(discarded > 0)


def endpoints():
    rng = Random(20261231)
    n = 0
    for L in (5120*640,2**22,2**30,2**140):
        for rem,offset,jmode,ellmode,interval in product(
                (0,31),(1,2),range(3),range(3),range(3)):
            a = 32*L+rem
            g = 1 if offset == 1 else a//2048
            i = a+g
            j = (L,a,rng.randrange(L,a+1))[jmode]
            ell = (L,j,rng.randrange(L,j+1))[ellmode]
            ylo,yhi = ((L//4+1,5*L//8) if j+1 <= 2*L
                       else (L//2+1,7*L//8))
            y = (ylo,yhi,rng.randrange(ylo,yhi+1))[interval]
            k,x,t = j-ell,j+1-y,i-ell-1
            H = L//32
            for e in (k,max(0,k-H)):
                T = t+x-e
                D0 = i-T
                r0 = 9*D0//10
                assert t >= k >= e and k < x
                assert 5*D0 > L and 8*D0 <= 7*L and y-H <= D0 <= y
                assert 6*r0 >= L and 264*e <= 263*T
                assert 3*(H+D0-r0) <= r0 <= y and 7*y <= T+r0
                assert 8*x > 3*L and 4*y > L
                assert x+a//512 <= i-L//4
                assert 50*(y-r0+1) >= L
                n += 1
    minimum = 5120*640
    assert (Fraction(minimum,26400)**4)/24 > Fraction(3*minimum,8)
    incoming_ratio = Fraction(1,8)/((1-Fraction(96,249))*Fraction(249,1000))
    assert incoming_ratio < 1
    print("Case A endpoint inequalities",n)
    print("Taller-tail ratio upper bound",incoming_ratio)


if __name__ == "__main__":
    count = 0
    for i in range(3,18):
        for x in range(1,i):
            for y in range(1,i-x+1):
                for k in range(x):
                    for e in range(k+1):
                        maximal(i,k,e,x,y)
                        count += 1
    print("Maximal projected components",count)
    n = positive = 0
    for T in range(2,14):
        for y in range(1,min(T,8)+1):
            for r0 in range(1,y+1):
                for e in range(T+1):
                    positive += tail(T,e,y,r0)
                    n += 1
    print("Norm comparisons",n,"positive discarded fraction",positive)
    print("Weight projections checked",pair_projection.cache_info().currsize)
    endpoints()
