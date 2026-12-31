"""Exact comparisons for the analytic and numerical bounds of Exterior.md."""
from fractions import Fraction as Q
from math import comb


def scalar_derivatives(r, sign, top):
    # Cumulants of log(1+r(exp(w)-1)) for sign -1. For sign +1,
    # successive derivatives of the majorant -log(1-r(exp(w)-1)).
    # Differentiate f'(w) * (1-sign*r*(exp(w)-1)) = r*exp(w).
    terms = [0]
    for n in range(1, top+1):
        terms.append(r*(1+sign*sum(comb(n-1, j-1)*terms[j] for j in range(1,n))))
    return terms


def derivative_tests():
    top = 14
    cases = {Q(j,128) for j in range(1,65)} | {Q(1,2**j) for j in range(2,101)}
    for u in sorted(cases):
        v = u*(1-u)
        low = scalar_derivatives(u,-1,top)
        high = scalar_derivatives(1-u,-1,top)
        major = scalar_derivatives(u,1,top)
        assert low[2] == high[2] == v
        for n in range(2,top+1):
            assert high[n] == (-1)**n*low[n]
            assert abs(high[n]) <= major[n]
        x = Q(16,15)*u/(1+u)
        assert x <= Q(36,100) and x <= Q(1067,1000)*u
        assert x*(1+x)/(1-x)**3 <= Q(554,100)*u <= 14*v
        assert x*(1+4*x+x*x)/(1-x)**4 <= Q(164,10)*u <= 36*v
    c, d = Q(36,100), Q(1067,1000)
    assert Q(16,15) <= d and Q(16,45) <= c
    assert d*(1+c)/(1-c)**3 <= Q(554,100)
    assert d*(1+4*c+c*c)/(1-c)**4 <= Q(164,10)
    assert 14*9 <= 128 and 36*81 <= 3072
    print("Bernoulli density pairs", len(cases), "derivatives of orders 2 to", top)


def check(s,b,m,D):
    assert m == comb(2*s-1,s)
    b0 = min(b,m-b)
    assert s >= 40 and b0 >= 2**40*s**4
    assert D*2**20*s <= b0
    r, u = Q(b,m), Q(b0,m)
    h = r/(1-r)
    v = r*(1-r)
    L2 = m*v
    D0 = Q(b0,2**14*s)
    T = D0**2/L2
    A2 = L2/(128*s)**2
    # (4) and (7) of shifted-matrix/Proof.md with the new scales.
    assert L2 == b0*(1-u)
    assert 2*L2 >= b0 and 3*L2 >= b0*(1+v)
    assert b0 <= 2*b0*b0/L2 <= 4*b0
    assert 2**24*s*s <= A2
    assert 2**11*s*s <= Q(b0,2**29*s*s) <= T <= Q(b0,2**27*s*s)
    assert 4096*T <= A2
    # Displacement and local comparison estimates.
    P = s**2
    assert D0 >= 2**26*s**3 and D0 >= 64*D
    assert (2*D0+128*P/Q(95,100))*(s+1)/L2 < Q(1,100)
    assert 2*(D+D0/1024) <= D0/6
    assert 5*P*D+10*D*D <= D0**2/400
    assert (Q(1,13)+Q(1,64)+Q(1,1024))**2 <= Q(80,41)*(Q(1,12)-Q(1,64))**2
    for j in (-1,1):
        count = comb(2*s+j-1,s-1)
        assert 2*count >= m and 3*(count-D) >= m
        assert 3*s*D/(h*(count-D)) <= Q(9*s*D,b0) < Q(1,4)


def scale_tests():
    total = high = equal = 0
    for s in range(40,241):
        m = comb(2*s-1,s)
        cutoff = 2**40*s**4
        for b in {cutoff, m-cutoff, m//4, 3*m//4, m//2, (m+1)//2}:
            check(s,b,m,min(b,m-b)//(2**20*s))
            total += 1
            high += int(2*b > m)
            equal += int(2*b == m)
    print("Scale tests, above half, at half",total,high,equal)


def family_tests():
    total = 0
    for s in range(60,241):
        t = s-1
        m = comb(2*s-1,s)
        old = comb(2*t-1,t)
        e = (old+s+1)%2
        a = old-2**40*s**4-e
        b = a+1
        q = a+s
        j = 2**18*s**3
        D = 2*j
        assert q%2 == 1 and a >= 2**40*s**4
        assert a*t == a*q-a*b and a-t-2*j>0
        assert old-a >= 2**40*s**4 and 2*a > old
        assert b*t < a*s
        assert D*64*s <= m
        assert D*2**20*s <= b and D*2**20*t <= old-a
        check(s,b,m,D)
        check(t,a,old,D)
        total += 1
    print("Odd-width examples approaching full occupancy",total)


if __name__ == "__main__":
    derivative_tests()
    scale_tests()
    family_tests()
