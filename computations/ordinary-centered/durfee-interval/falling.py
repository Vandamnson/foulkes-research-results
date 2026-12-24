"""Falling indices versus Jacobi-Trudi, then exact hook values with both kinds of roots."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations,permutations
from math import comb,factorial,prod
assert __debug__


def det(M):
    out=defaultdict(Q)
    for pi in permutations(range(len(M))):
        sign=(-1)**sum(a>b for a,b in combinations(pi,2))
        poly={0:sign}
        for i,j in enumerate(pi):
            v=defaultdict(Q)
            for k,x in poly.items():
                for l,y in M[i][j].items():
                    v[k+l]+=x*y
            poly=v
        for k,v in poly.items():
            out[k]+=v
    return {k:v for k,v in out.items() if v}


def jacobi(nu,C):
    @cache
    def h(k):
        return {i:sum(Q((-1)**i,prod(T)*factorial(k-i)) for T in combinations(C,i))
                for i in range(min(len(C),k)+1)}
    d=det([[h(x-i+j) for j in range(len(nu))] for i,x in enumerate(nu)])
    return {k:v/d[0] for k,v in d.items()}


def transform(nu,C,J):
    s=len(nu)
    d=len(C)
    @cache
    def a(p,j):
        # Multiply by (u)_s and set t=u-s before taking finite differences.
        n=s+j
        return Q(sum((-1)**(n-u)*comb(n,u)*(u-s)**p*
                     prod(u-s+i-x for i,x in enumerate(nu,1))
                     for u in range(n+1)), factorial(n))
    M=[[{-j:a(p,j)*Q(c)**j for j in range(-min(J,s),p+1)}
        for p in range(d)] for c in C]
    return {l+d*(d-1)//2:v/prod(y-x for x,y in combinations(C,2))
            for l,v in det(M).items()}


def hook(n,C,E):
    # One elementary and one reciprocal center on the same alphabet.
    # h and e from their generating functions at the specialization
    # p_i=1_{i=1} - C^(-i) + (-1/E)^i.
    f=[Q(1,factorial(j)) for j in range(2*n)]
    def series(c,e):
        y=[]
        for j,t in enumerate(f):
            y.append(t-f[j-1]/c-y[j-1]/e if j else t)
        return y
    h=series(C,E)
    e=series(E,C)
    value=sum((-1)**i*h[n+i]*e[n-1-i] for i in range(n))
    value*=Q(factorial(2*n-1),comb(2*n-2,n-1))
    v=prod(Q(c-n+1,c+n) for c in (C,E))
    flat=prod((1-Q(n,c))*(1-Q(1,c))**(n-1) for c in (C,E))
    return abs(value/v-1),abs(value/flat-1)


if __name__=="__main__":
    checks=changed=0
    for nu in ((4,1,1,1),(4,3,2,1),(5,3,2,2,1),(5,5,3,2,2),(6,3,2,1,1,1)):
        for C in ((11,),(12,9),(14,-13,11)):
            exact=jacobi(nu,C)
            assert exact==transform(nu,C,len(nu))
            for J in range(1,len(nu)):
                truncated=transform(nu,C,J)
                assert min(truncated)==0
                assert all(truncated.get(i,0)==exact.get(i,0) for i in range(J+1))
                changed+=int(truncated!=exact)
                checks+=1
    print("15 full determinant identities, low-degree checks",checks,"changed tails",changed)
    assert changed
    for c,e in ((2,3),(2,2)):
        previous=1
        for n in (8,16,32,64,128):
            err,flat=hook(n,c*n,e*n)
            assert err<previous and flat>Q(1,10)
            previous=err
            print("n",n,"multipliers",c,e,"relative errors content, flat",
                  format(float(err),".6g"),format(float(flat),".6g"))
