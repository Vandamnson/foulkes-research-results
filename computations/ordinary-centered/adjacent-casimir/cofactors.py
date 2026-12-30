"""Direct test of N on sum_i x_i^b det(X_except_i)^b at a=b-1.
All calculations use actual (b-2)-dimensional letter columns and integer
arithmetic. We compare the answer against the planar bracket expression.
Neither transfer is divided by the number of receivers."""

import math
import random
from functools import lru_cache


def multiply(v, w):
    a,b,c,d = v
    e,f,g,h = w
    return a*e, a*f+b*e, a*g+c*e, a*h+b*g+c*f+d*e


def power(v, m):
    z = (1,0,0,0)
    for _ in range(m):
        z = multiply(z,v)
    return z


def check(b, seed=20261230):
    rng = random.Random(seed + b)
    n = b-2
    labels = list(range(b))
    X = [[rng.randrange(-3,4) for _ in labels] for _ in range(n)]

    @lru_cache(None)
    def det(cols):
        if len(set(cols)) < len(cols):
            return 0
        if not cols:
            return 1
        k = n-len(cols)
        return sum((-1)**i * X[k][j] * det(cols[:i]+cols[i+1:])
                   for i,j in enumerate(cols))

    M = N = 0
    for u in labels:
        for j in labels:
            if u == j:
                continue
            # Coefficients after application of
            # exp(r E_{u,j}) exp(s E_{j,u}), r^2=s^2=0.
            def col(i):
                return (X[0][i], X[0][u] if i==j else 0,
                        X[0][j] if i==u else 0, X[0][u] if i==u else 0)

            def minor(cols):
                c = det(cols)
                if u in cols and j in cols:
                    return (c,0,0,0)
                if u in cols:
                    return (c,0,det(tuple(j if t==u else t for t in cols)),c)
                if j in cols:
                    return (c,det(tuple(u if t==j else t for t in cols)),0,0)
                return (c,0,0,0)
            for i in labels:
                if i==u:
                    continue
                A = tuple(t for t in labels if t not in (u,i))
                z = multiply(col(u),power(col(i),b-1))
                z = multiply(z,power(minor(A),2))
                for t in A:
                    z = multiply(z,minor(tuple(u if h==t else h for h in A)))
                M += z[0]
                N += z[3]
    assert M == 0
    c=b*math.factorial(b)//2
    def bracket(i,j):
        if i==j:
            return 0
        k=i+j-int(i<j)
        return (-1)**k*det(tuple(t for t in labels if t not in (i,j)))

    # P_ij are signed complementary minors. Dividing by product x_i has
    # already been done symbolically, so zero first entries are harmless.
    terms = []
    for u in labels:
        for i in labels:
            if i==u:
                continue
            for l in labels:
                if l in (i,u):
                    continue
                rest = math.prod(bracket(k,i) for k in labels if k not in (u,i,l))
                terms.append(X[0][i]**(b-2)*X[0][u]**2*bracket(u,i)**2*bracket(l,u)*rest)
    assert N==-(b-1)*sum(terms), (b,N,sum(terms))
    return N*c


if __name__ == '__main__':
    for b in range(4,14,2):
        z = check(b, 0 if b==4 else 20261230)
        print(f'b={b}, M=0, N={z}',flush=True)
        assert z != 0
