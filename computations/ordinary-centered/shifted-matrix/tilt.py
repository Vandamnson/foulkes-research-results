"""Exact checks of orbital identities, explicit constants and both families."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, prod
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "first-order-torus"))
from branching import partitions


@lru_cache(None)
def gt(shape):
    if not shape:
        return ((),)
    terms = []
    for row in product(*(range(b, a+1) for a,b in zip(shape, shape[1:]))):
        for head in gt(row):
            terms.append(head + (sum(shape)-sum(row),))
    return tuple(terms)


def delta(x):
    return prod(a-b for i,a in enumerate(x) for b in x[i+1:])


def orbital(x, shape, K):
    """Taylor coefficients of the normalized orbital determinant in Sec. 3."""
    n = len(x)
    rho = tuple(range(n-1, -1, -1))
    z = tuple(i+j for i,j in zip(shape, rho))
    f = F(delta(rho), delta(x)*delta(z))
    shift = n*(n-1)//2
    coeff = [0]*(K+shift+1)
    for perm in permutations(range(n)):
        v = sum(x[i]*z[j] for i,j in enumerate(perm))
        sg = (-1)**sum(a>b for i,a in enumerate(perm) for b in perm[i+1:])
        for j in range(len(coeff)):
            coeff[j] += sg*v**j
    assert all(y==0 for y in coeff[:shift])
    return tuple(f*coeff[j]/factorial(j) for j in range(shift,len(coeff)))


def compare_orbits():
    K = 8
    for n in range(2, 6):
        cnt = total = 0
        for size in range(6):
            for a in partitions(size,n):
                for shift in (0,-1,-3):
                    wt = tuple(i+shift for i in a)
                    x = tuple(i*i-3 for i in range(n))
                    z = orbital(x, wt, K)
                    empty = orbital(x, (0,)*n, K)
                    weights = gt(wt)
                    dots = [sum(i*j for i,j in zip(x, u)) for u in weights]
                    mom = [F(sum(xi**j for xi in dots), len(dots)*factorial(j))
                           for j in range(K+1)]
                    assert z[0] == 1
                    assert all(z[j] == sum(mom[i]*empty[j-i] for i in range(j+1))
                               for j in range(K+1))
                    cnt += 1
                    total += len(weights)
        print("Rank",n,"orbital Taylor comparisons through degree",K,cnt,"GT weights",total)


def constants():
    # Rational endpoint and monotone ratio checks from (1), (4), (7), (11).
    # 1.07 may be replaced by 16/15 by exp(x)<=1/(1-x) at x=1/16.
    assert F(16,15) < F(107,100)
    assert F(107,100)*2*F(8,7)**3 < 14
    assert F(107,100)*F(26,74) < F(2,5)
    assert F(107,74)*F(7,5)/F(3,5)**3 < 14*F(93,100)
    assert 14*9 <= 128
    assert F(525,16000)-F(1,12) <= -F(1,20)
    assert 9*(F(1,64)+F(1,2**20)) < F(1,4)
    assert F(9999,10000)-F(40,158) > F(746,1000)
    tests = 0
    for s in range(40,1001):
        P = s*s
        m = comb(2*s-1,s)
        low = 2**40*s**4
        assert 4**s >= low*(4*s+2) and m >= low
        assert 4*(4*s+2)*s**4 >= (4*s+6)*(s+1)**4
        assert 2*(2**20*s)**2 <= 64**2*low
        assert F(s,4*s-2)+F(1,64*s)+F(s,m) <= F(26,100)
        assert F(128*2,128*s) <= F(5,100)
        assert (F(2*(s+1),2**13*s) +
                F(P*128*2*(s+1),low)/F(95,100)) < F(1,100)
        D = low//(2**14*s)
        assert D == 2**26*s**3
        assert 3*s*s*1024<=D
        assert 4*P*D//64+8*(D//64)**2 <= D**2//500
        assert F(500-14**2,500) > F(3,5)
        assert (F(1,12)-F(1,64))**2*F(80,41) > (F(1,14)+F(1,64)+F(1,1024))**2
        assert F(9*P, (2**30)*s**3) < F(1,100000)
        for b in [low,m//100,m//4,m,17*m,10**7*m]:
            if b < low:
                continue
            for eps in [1,-1]:
                r = F(b,m)
                if eps == -1 and r > F(26,100):
                    continue
                M = min(b,m)
                L2 = b*(1+eps*r)
                v = r*(1+eps*r)
                assert M <= 2*b*b/L2 <= 4*M
                assert M*(1+r)**2 <= 4*L2
                assert b*(1+r) <= 2*L2
                assert M*(1+v) <= 3*L2
                A2 = L2/(128*s*(1+r))**2
                T = F(b,2**14*s)**2/L2
                assert A2 >= (2**12*s)**2
                assert T >= 2**11*s**2
                assert T <= F(M,2**27*s**2) and 4096*T <= A2
                tests += 1
    print("Parameter tests",tests,"plus onset estimates for s=40 through 1000")


def families():
    count = [0,0]
    for s, u in product(range(61,241,2), (4,5,6)):
        t=s-1
        m=comb(2*s-1,s)
        D=(2**40*s**u)//t+1
        a=t*D-1
        b=a+1
        q=a+s
        j=b//(2**20*s*t)
        B=j*t
        assert 2**40*s**u<=a<=2**41*s**u and m>b
        assert q%2==q%t==0 and 2*j<=(q-s*t)//t
        assert B*64*s<=m and B*2**20*s<=b
        assert B*B*64**2*m>b*(m+b)
        assert (s+j)*(t-1)+((q-s*t)//t-2*j)*t+j*(t+1)==a
        count[0]+=1
    for t in range(60,241):
        s=t+1
        m=comb(2*s-1,s)
        h=comb(2*t-1,t)
        n=comb(2*t-3,t-1)
        j=h//(2**21*s)
        j+=(h+j+s+1)%2
        a=h+j
        b=a+1
        assert q_odd(a+s) and 2**40*s**4<=a
        assert 2**40*(t-1)**4<=min(j,n) and 100*j<=26*n
        assert 4*(t-1)**3*(2**14*(t-1))**2<=j**2
        assert j*64*s<=m and j*2**20*s<=b
        assert j*j*64**2*m>b*(m+b)
        assert a*(t-1)+h+j==a*t and a>=h>=j
        count[1]+=1
    print("Beyond square-root bound, symmetric and exterior examples",count)


def q_odd(q):
    return q%2 == 1


if __name__=="__main__":
    compare_orbits()
    constants()
    families()
