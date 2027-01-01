"""Finite checks of Concentration.md and the scalar count in Spread.md."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import prod, exp, log


@lru_cache(None)
def dim(shape):
    num = den = 1
    for i,x in enumerate(shape):
        for j in range(i+1,len(shape)):
            num *= x-shape[j]+j-i
            den *= j-i
    z,rem = divmod(num,den)
    assert not rem
    return z


def variation(shape):
    return sum(abs(x-shape[len(shape)//2]) for x in shape)


def alternant(b,y):
    # Common factor (n-1)! * log(y)^(1-n) cancels in the ratio.
    return sum(y**x/prod(x-z for z in b if z!=x) for x in b)


def one_coordinate():
    n_branch = n_shape = 0
    # y=15/16 gives 1/16 < t < 1/15 for t=-log(y).
    y = Q(15,16)
    for n in range(2,8):
        rho = tuple(reversed(range(n)))
        base = alternant(rho,y)
        for rev in combinations_with_replacement(range(n+1),n):
            nu = rev[::-1]
            delta = tuple(n-x for x in rev)
            d = dim(nu)
            assert d==dim(delta)
            D = Q(sum(delta),n)
            variation0 = variation(nu)
            counts = [0]*(n+1)
            ranges = [range(nu[i+1],nu[i]+1) for i in range(n-1)]
            for sig in product(*ranges):
                assert variation(sig)>=variation0-2*n
                r = sum(nu)-sum(sig)
                assert 0<=r<=nu[0]
                counts[n-r] += dim(sig)
                n_branch += 1
            assert sum(counts)==d
            assert sum(i*m for i,m in enumerate(counts))==D*d
            got = sum(y**i*m for i,m in enumerate(counts))/d
            b = tuple(x+r for x,r in zip(delta,rho))
            assert got==alternant(b,y)/base
            assert float(got)<=exp(log(float(y))*(1+3*log(float(y)))*float(D))+1e-13
            bad = sum(m for i,m in enumerate(counts) if 8*i<=7*D)
            assert bad/d <= exp(-float(D)/768)+1e-13
            n_shape += 1
    print("Exact alternant ratios, means and complement dimensions",n_shape)
    print("Interlacings and median variation inequalities",n_branch)


def scalar():
    # Compute actual SL2 invariant dimensions by finite differences.
    count = 0
    worst = 0
    for j in range(4,25):
        for x in range(1,3*j+1):
            l,r = divmod(2*x,j)
            caps = [l+1]*r+[l]*(j-r)
            f = [1]
            for c in caps:
                new = [0]*(len(f)+c)
                for i,m in enumerate(f):
                    for a in range(c+1):
                        new[i+a] += m
                f = new
            inv = f[x]-f[x-1]
            assert inv*(caps[0]+1)**3*(x+1)**3>=prod(c+1 for c in caps)
            count += 1
    for j in range(500,100001):
        k = j/1000
        m = (2*j)//1000
        w = 2*k-m
        log_p = (1-w)*log(m+1)+w*log(m+2)
        log_h = log(2+k)+(1+k)*log(1+1/(1+k))
        worst = max(worst,exp(log_h-log_p))
    assert worst<=27/8
    print("Balanced-cap binary invariant dimensions",count)
    print("Sampled H(1+k)/P(k) for k=0.500,...,100.000 below 27/8")


if __name__=="__main__":
    one_coordinate()
    scalar()
