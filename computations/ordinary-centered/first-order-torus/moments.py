"""Exact supplementary checks for Proof.md. No numerical quadrature."""
from fractions import Fraction as F
from math import comb, factorial, isqrt


def compositions(n, d):
    if d == 1:
        yield (n,)
        return
    for i in range(n+1):
        for v in compositions(n-i, d-1):
            yield (i,) + v


def exp_lower(q, n=24):
    return sum(q**j / factorial(j) for j in range(n+1))


def moments(s):
    m = comb(2*s-1, s)
    c = F(2*s, s+1)
    a = list(compositions(s,s))
    assert len(a) == m
    coeff = [comb(2*s+3-j, s-j) if j <= s else 0 for j in (1,2,3)]
    assert all(v <= m*u for v,u in zip(coeff,(8,4,2)))
    for power in (1,2,3):
        w = [(j+1)**power for j in range(s)]
        w = [s*z - sum(w) for z in w]
        assert sum(w) == 0
        p2 = sum(x**2 for x in w)
        p3 = sum(x**3 for x in w)
        p4 = sum(x**4 for x in w)
        values = [sum(x*y for x,y in zip(v,w)) for v in a]
        assert sum(values) == 0
        assert sum(x*x for x in values) == m*c*p2
        third = sum(x**3 for x in values)
        assert third == m*p3*F(6*s*s,(s+1)*(s+2))
        fourth = sum(x**4 for x in values)
        assert fourth == (coeff[0]+4*coeff[1]+coeff[2])*p4 + 3*coeff[1]*p2*p2
        assert fourth <= 38*m*p2**2
        for z in (-7,0,13):
            q2 = z*z+c*p2
            assert sum((z+x)**4 for x in values) <= F(81,4)*m*q2*q2


def partitions(n,k,limit):
    if n == 0:
        yield ()
    elif k > 0:
        for j in range(1,min(n,limit)+1):
            for t in partitions(n-j,k-1,j):
                yield (j,)+t


def sampled_eigenvalues(shape, xi):
    cells = [(i,j) for i,r in enumerate(shape) for j in range(r)]
    tableau = {}
    def fill(k, total):
        if k == len(cells):
            yield total
            return
        i,j = cells[k]
        lo = max(tableau.get((i-1,j),-1)+1,tableau.get((i,j-1),0))
        for x in range(lo,len(xi)):
            tableau[i,j] = x
            yield from fill(k+1,total+xi[x])
    yield from fill(0,0)


def verify_schur(shape,xi):
    n,d = len(xi),sum(shape)
    assert n >= 2 and sum(xi)==0
    val = list(sampled_eigenvalues(shape,xi))
    assert val and sum(val)==0
    ci = sum(t*(t+n-1-2*i) for i,t in enumerate(shape))
    variance = (ci-F(d*d,n))*sum(x*x for x in xi)/(n*n-1)
    assert sum(x*x for x in val) == len(val)*variance
    return variance


for s in range(2,10):
    moments(s)
print("24 triples of composition moment identities, 72 shifted fourth moment bounds OK")

tests = 0
for n in range(2,8):
    xi = [2*i-(n-1) for i in range(n)]
    for d in range(1,8):
        for shape in partitions(d,n,d):
            verify_schur(shape,xi)
            tests += 1
print(tests,"Schur variances via semistandard tableaux OK")

tests = 0
for s in range(3,6):
    w = [2*i-(s-1) for i in range(s)]
    norm = sum(i*i for i in w)
    for j in range(1,min(3,s)):
        xi = [sum(x*y for x,y in zip(w,a)) for a in compositions(j,s)]
        assert sum(x*x for x in xi) == len(xi)*F(j*(j+s),s*(s+1))*norm
        for d in range(1,5):
            for shape in partitions(d,len(xi),d):
                var = verify_schur(shape,xi)
                assert var <= (4*d+F(8*d*d,s*s))*norm
                tests += 1
print(tests,"composed Schur variances OK")

# Check the most restrictive endpoint of the inequalities in the proof.
s = 24
c = F(2*s,s+1)
assert 4**s >= (4*s+2)*65536*s**4
assert F(4*(4*s+2),4*s+6) > F(s+1,s)**4
assert (F(24,94) + F(1,64*s) + F(1,65536*s**3)) <= F(2,5)
assert F(3,64)*(1+F(2,256*s)) < F(1,10)
assert F(2,c) <= F(11,10)**2
assert 1+F(s*s,c) <= s*s
assert 38 < (F(7,2)*c)**2
assert F(7,3) < F(8,5)**2
assert F(65536,3) > (29*5)**2
assert (1-F(1,600))**2 >= F('.99')
assert F('.99')*(1-F(1,50)) >= F('.96')
assert 1+F(1,48) <= F('1.04')
assert F('.44')**2/24 <= F('.1')
assert F('4.5')**2/2*F('1.5')**4*3 < 154
assert F(154,65536) < F('.01')
assert F(25*(1+14*2+36*4+24*8),120) <= 80
assert 80*F('4.5')**2*F('1.5')**5*8/256**3 < F('.006')
assert 2*23*F('1.5')**2/(3*256)+F('.006') < F('.15')
assert (2+15*F('1.5')**2)/40**2+9*F('1.5')**2/(F('.6')*65536) < F('.024')
assert 3*F(3,2)+18 <= 23
assert F('.15')**2+F('.024') < F('.05')
assert exp_lower(F('.78')) > F(13,6)
assert exp_lower(F(9)) > 201
assert F('.15')*s*s > 9
assert F('4.5')**2 / 36 <= F('.6')
assert F('.08')/(1+F('14.4')/4) >= F('.016')
assert exp_lower(2*(F('.008')*29**2-4)) > 65
assert (F(22,7))**2 < 10
assert exp_lower(2*(F(65536*s,61440)-1)) > 2560*s**3
assert F(65536,61440) > F(3,2*s)
# Check the cost of the fixed denominator in (17).
assert 16*s >= 384
assert 9*10000 < 4096*s
assert F(9999,10000)-F(24,94) > F(744,1000)
print("Size, central phase, shell and final exponent inequalities OK")


def verify_shape(s, t, a, sigma, exterior):
    b = a + s - t
    q = a + s
    m = comb(2*s-1, s)
    assert s >= 24 and 2 <= t < s and a >= 65536*s**4
    assert q % 2 == int(exterior)
    assert list(sigma) == sorted(sigma, reverse=True)
    assert q >= sigma[0] and sigma[-1] >= 0 and len(sigma) <= a-2
    assert sum(sigma) == a*t
    theta = (q,)*(s-t) + tuple(sigma)
    assert sum(theta) == b*s
    B = sum(sigma[t:])
    assert B == sum(theta[s:])
    assert 64*s*B <= m and (64*B)**2*m <= b*(m+b)
    assert t+B+2 <= a
    return B


s, t = 25, 24
a = comb(2*t-1, t)
assert a == 16123801841550
assert verify_shape(s, t, a, (a,)*t, True) == 0
print("Exterior example (s, t, a)", s, t, a)

tests = 0
for s in range(25, 80, 2):
    t = s-1
    for D in (65536*s**4//t+1, 2*comb(2*s-1, s)//t+1):
        a = t*D-1
        q = a+s
        m = comb(2*s-1, s)
        C, rem = divmod(q-s*t, t)
        assert rem == 0
        max_j = min(C//2, isqrt(min(a,m))//(64*t))
        assert max_j >= 2
        for j in (0, 1, max_j):
            counts = (s+j, C-2*j, j)
            assert min(counts) >= 0
            assert sum((t-1+k)*u for k,u in enumerate(counts)) == a
            sigma = tuple(t*sum(u for k,u in enumerate(counts) if i<t-1+k)
                          for i in range(t+1))
            assert sigma == (q,)*(t-1) + (q-s*t-j*t, j*t)
            assert verify_shape(s,t,a,sigma,False) == j*t
            tests += 1
print(tests, "symmetric determinant examples including positive tails OK")
