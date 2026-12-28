"""Prove the short character comparisons in chambers by binomial bases."""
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
    ans = F(0)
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
    seq = [1, -1, 0] + [0] * ((r + 2) * period - 3)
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



from functools import cache

@cache
def init(n):
    poly=polynomial_part(n)
    return poly,envelope(n,poly)

@cache
def terms(n,q):
    return [(n-2*i-q, -n*(n+1)//2+i*(n+1)-sum(S),(-1)**i)
             for i in range(n+1) if n-2*i-q>0
             for S in combinations(range(1,n+1),i)]

def bound(n,q,x,y,sg):
    poly,err=init(n)
    return sum(u*sg*value(poly,(m-1)*x+m*y+r)-value(err,(m-1)*x+m*y-r)
        for m,r,u in terms(n,q))


def test(n,k):
    checks=0
    for q in range(k):
        y0=k*(k+1)//2 if q==k-1 else 1
        for a in (n,k):
            for m,r,sign in terms(a,q):
                assert r<=0
                # Negative coefficients in the reciprocal continuation.
                assert (m-1)*130+y0+r > 1-a*(a+1)//2
        for u,v in [(0,130),(130-y0,y0)]:
            X=[[bound(n,q,u+i,v+j,1)+bound(k,q,u+i,v+j,-1)
                for j in range(n-1)] for i in range(n-1)]
            assert X[0][0]>0
            for i in range(n-1):
                for j in range(n-1-i):
                    assert difference(X,i,j)>=0,(n,k,q,u,v,i,j)
                    checks+=1
    return checks

def mult(L,n):
    length=n*(L-n)//2
    a=[1]+[0]*length
    for i in range(1,n+1):
        for j in range(i,length+1):a[j]+=a[j-i]
        for j in range(length,L-n+i-1,-1):a[j]-=a[j-L+n-i]
    return [a[i]-(a[i-1] if i else 0) for i in range(length,-1,-1)]

if __name__=='__main__':
    for n,k in [(5,2),(5,3),(5,4),(6,5),(7,6)]:
        count=test(n,k)
        exact=0
        for h in range(130,260):
            a=mult(2*h-1,n)
            b=mult(2*h-1,k)
            assert all(u>=v for u,v in zip(a,b))
            exact+=len(b)
        print(n,k,"forward differences",count,"finite multiplicities",exact)
