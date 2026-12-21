"""Exact expansion of the two polarizations, before any choice of a shear."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb
from random import Random


def determinant(u, v):
    return u[0]*v[1]-u[1]*v[0]


def extra(u, v, w):
    return determinant(v,w)*u[2]-determinant(u,w)*v[2]+determinant(u,v)*w[2]


def power_coeff(a,j,D,E):
    # Both forms have bidegree at most (1,1).
    cur = {(0,0): 1}
    for base in [D]*(2*a-j)+[E]*j:
        out = Counter()
        for (x,y),k in cur.items():
            for (i,l),v in base.items():
                if v and x+i<=a and y+l<=a:
                    out[x+i,y+l] += k*v
        cur = out
    return cur.get((a,a),0)


def pair(a,j,u,A,B):
    D = {(i,l):determinant(A[i],B[l]) for i,l in product(range(2),repeat=2)}
    E = {(i,l):extra(u,A[i],B[l]) for i,l in product(range(2),repeat=2)}
    return power_coeff(a,j,D,E)


def evaluate(a,j,rows):
    # Sum over 15 configurations, omitting common polarization divisors.
    result = [0]*(a-j+1)
    for i,u in enumerate(rows):
        rest = rows[:i]+rows[i+1:]
        for l in range(1,4):
            A = (rest[0],rest[l])
            B = rest[1:l]+rest[l+1:]
            val = pair(a,j,u,A,B)
            for z in range(len(result)):
                result[z] += val*u[0]**z*u[1]**(a-j-z)
    return result


@cache
def pure_value(a):
    F = ((1,0,0),(0,1,0))
    return sum(pair(a,1,(0,0,1),A,B)
               for A in product(F,repeat=2) for B in product(F,repeat=2))


def check():
    rand = Random(98654)
    calls = nonzero = rank = 0
    for a in range(4,11):
        M = comb(2*a,a)
        exact = 2*M*M+4*(-1)**a*M
        assert pure_value(a)==exact>0
        for j in range(1,a//2+1):
            for trial in range(4):
                rows = [tuple(rand.randrange(-3,4) for i in range(3)) for l in range(5)]
                x,y = rand.randrange(1,9),rand.randrange(1,5)
                val = evaluate(a,j,rows)
                assert val==evaluate(a,j,[(i,k,z+x*i-y*k) for i,k,z in rows])
                assert val==evaluate(a,j,rows[1:]+rows[:1])
                calls += 1
                nonzero += int(any(val))
            # The degree j site has y=1. The four pure slots are contracted
            # against the sum of coordinate evaluations. In the average it
            # plays u in exactly three of the fifteen configurations.
            F = ((1,0,0),(0,1,0))
            for x in range(1,a-j):
                row = [0]*(a-j-1)
                for args in product(F,repeat=4):
                    vals = evaluate(a,j,[(x,1,1),*args])
                    row = [i+k for i,k in zip(row,vals[1:-1])]
                assert row==[3*exact*x**z for z in range(1,a-j)]
                rank += 1
    print("Symmetrized shear and permutation tests",calls,"nonzero",nonzero)
    print("Independent rows in the Vandermonde minors",rank)
    print("Double polarization constants",pure_value.cache_info().currsize)


if __name__=="__main__":
    check()
