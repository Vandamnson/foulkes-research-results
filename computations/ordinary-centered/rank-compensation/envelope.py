"""Lower bounds for binary Gaussian multiplicities of four fixed degrees."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, lcm


def times_linear(poly, a, b):
    out = [F(0)] * (len(poly) + 1)
    for i, v in enumerate(poly):
        out[i] += a * v
        out[i + 1] += b * v
    return out


def value(poly, x):
    ans = 0
    for a in reversed(poly):
        ans = ans * x + a
    return ans


def polynomial_part(n):
    # At q=1 write H(q) = (1-q)^(1-n) / prod_h [h]_q.
    d = n - 2
    den = [1] + [0] * d
    for h in range(1, n + 1):
        den = [sum((-1)**j * comb(h, j + 1) * den[i - j]
                   for j in range(i + 1)) for i in range(d + 1)]
    inv = [F(1, den[0])]
    for i in range(1, d + 1):
        inv.append(-sum(den[j] * inv[i - j] for j in range(1, i + 1)) / den[0])
    out = [F(0)] * (d + 1)
    choose = [F(1)]
    for i in range(d + 1):
        for j, v in enumerate(choose):
            out[j] += v * inv[d - i] / factorial(i)
        choose = times_linear(choose, i + 1, 1)
    return out


def envelope(n, poly):
    period = lcm(*range(1, n + 1))
    r = n // 2 - 1
    seq = [1, -1] + [0] * ((r + 2) * period - 2)
    for h in range(1, n + 1):
        for i in range(h, len(seq)):
            seq[i] += seq[i - h]
    bound = [F(0)] * (r + 1)
    for j in range(period):
        nodes = [j + i * period for i in range(r + 2)]
        ys = [seq[v] - value(poly, v) for v in nodes]
        coeffs = [F(0)] * (r + 1)
        basis = [F(1)]
        for i in range(r + 1):
            for h, v in enumerate(basis):
                coeffs[h] += v * ys[0] / (factorial(i) * period**i)
            basis = times_linear(basis, -nodes[i], 1)
            ys = [b - a for a, b in zip(ys, ys[1:])]
        assert ys == [0]
        bound = [max(x, abs(y)) for x, y in zip(bound, coeffs)]
    return bound


def difference(values, i, j):
    return sum(comb(i, r) * comb(j, s) * (-1)**(i + j - r - s) * values[r][s]
               for r in range(i + 1) for s in range(j + 1))



def check(l):
    K=100000 if l<=7 else 5000
    p=polynomial_part(l)
    b=envelope(l,p)
    den=lcm(*(v.denominator for v in p+b))
    p,b=[[int(v*den) for v in q] for q in (p,b)]
    d=l-2
    for a in range((l+1)//2):
        parts=[(i,sum(s),(-1)**i) for i in range(a+1)
               for s in combinations(range(1,l+1),i)]
        def lower(x,y):
            if a==0:
                n=x+200
                z=n-y
            else:
                n=(2 if 2*a+1==l else 1)*x+y
                z=a*n+x
            e=l*n-2*z
            return K*sum(sgn*value(p,z-i*n-j)-value(b,z-i*n+j)
                         for i,j,sgn in parts)-den*(e+1)*n**3
        bases=[(0,j) for j in range(1,11)] if a==0 else [(0,200),(200,0)]
        tests=0
        for r,t in bases:
            vs=[[lower(r+x,t+y) for y in range(1 if not a else d+1)]
                for x in range(d+1)]
            for i in range(d+1):
                for j in range(1 if not a else d-i+1):
                    assert difference(vs,i,j)>=0,(l,a,r,t,i,j)
                    tests+=1
        print("degree",l,"sector",a,"nonnegative differences",tests)


if __name__=="__main__":
    for l in range(6,10):
        check(l)
