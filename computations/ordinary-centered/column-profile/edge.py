"""Exact arithmetic for the maximum, the width-one subtraction and finite gaps."""
from fractions import Fraction as Q
from math import comb, prod
from itertools import combinations_with_replacement
from functools import cache

assert __debug__


def top(a, b, nu, j):
    def side(n, f):
        p = [max(0, r-j) for r in nu]
        l = [max(0, j-r) for r in nu+(0,)*(n-2-len(nu))]
        F = f-j
        R = n-sum(p)-sum(l)
        # The exterior maximum plus the Schur maxima computed by summing
        # the initial strings in the individual columns.
        w = (R*(F+1-R)+sum(x*(F-x) for x in p)+sum(x*(F+2-x) for x in l))
        threshold = j+comb(R,2)+sum(comb(i,2) for i in p+l)
        assert w+2*threshold+sum(nu) == a*b
        return w, R, F+1-R

    (s, r, h), (t, u, k) = side(a,b), side(b,a)
    g = b-a
    assert r-u == (j-1)*g and k-h == (j-2)*g
    assert t-s == (j-1)*g*(2*u+(j-1)*g-1-j)
    return int(t > s), int(t == s)


def check_top():
    tests = strict = zero = 0
    for a in (20, 40, 150):
        for j in (1, 3, 5):
            for t in range(5):
                for p in combinations_with_replacement(range(1,5),t):
                    for ell in range(4):
                        for l in combinations_with_replacement(range(1,j+1),ell):
                            nu = tuple(j+x for x in reversed(p))+(j,)*(a-2-t-ell)+tuple(j-x for x in l)
                            for g in [1,2,4]:
                                if sum(p)+sum(l)+g*j > a-4:
                                    continue
                                s, e = top(a, a+g, nu, j)
                                assert e == (j == 1) and s == (j > 1)
                                tests += 1
                                strict += s
                                zero += e
    print("top shifts, strict, equal", tests, strict, zero)


def gain(q):
    @cache
    def r(i):
        assert i >= 1
        return (1-q**i)/(1-q) if q != 1 else Q(i)

    @cache
    def fac(k):
        return r(k)*fac(k-1) if k else Q(1)

    def rect(u,v):
        return fac(u+v)/(fac(u)*fac(v))

    tests = 0
    for a in [9,14,25,100]:
        for g in [1,2,5]:
            for d in range(1, min(12, a//2)):
                for D in [0,1,2,a//3]:
                    G = a-D-d
                    b = a+g
                    shifts = [-1-(i % 2) for i in range(d)]
                    if a+min(shifts) <= D+d:
                        continue
                    x = rect(G, a-G)*rect(a, g+D)
                    y = rect(G, b-G)*rect(b, D)
                    direct = y/x*prod(r(b+l)/r(a+l) for l in shifts)
                    calc = prod(1-q**(D+i)*r(g)*r(a+l-D-i)/(r(D+i+g)*r(a+l))
                                for i,l in enumerate(shifts, 1))
                    assert direct == calc and 0 < calc < 1
                    tests += 1
    print("q", q, "paired ratios", tests)


def shift():
    def parts(limit, r):
        v = [1]+[0]*limit
        for h in range(1,r+1):
            for i in range(h,limit+1):
                v[i] += v[i-h]
        return v
    tests = 0
    for D in range(50):
        for g in (1,2,5,12):
            T, S = parts(100,D+g), parts(100,D)
            for i, (t,s) in enumerate(zip(T,S)):
                assert t-s >= (T[i-D-1] if i>D else 0)
                assert (t>s) == (i>D)
                tests += 1
    print("width-one step bounds", tests)


if __name__ == "__main__":
    check_top()
    for x in (Q(1), Q(3,4), Q(24,25)):
        gain(x)
    shift()
