"""Expand (15), polarize the auxiliary variables and extract the even exponents."""
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scalar-labels"))
from polarize import clean, multiply, split, raising, scalar


def lift(f, p, r, a, A):
    n = len(next(iter(f)))
    def var(i,j):
        return {tuple(int(k==3*i+j) for k in range(3*(n+2))):1}

    def subtract(u,v):
        out = defaultdict(int,u)
        for k,x in v.items():
            out[k] -= x
        return clean(out)

    z = [subtract(var(n,j),var(n+1,j)) for j in range(3)]
    def sub(i,j):
        if j==0:
            return var(i,j)
        return subtract(multiply(z[0],var(i,j)),multiply(var(i,0),z[j]))

    out = defaultdict(Fraction)
    for ordered, coeff in f.items():
        # Work with monomials averaged over the original sites.
        v = {(0,)*(3*(n+2)):coeff}
        for i,triple in enumerate(ordered):
            for j,d in enumerate(triple):
                for _ in range(d):
                    v = multiply(v,sub(i,j))
        for _ in range(r*A-p):
            v = multiply(v,z[0])
        for mon,c in v.items():
            sites = tuple(mon[j:j+3] for j in range(0,3*n,3))
            for s,u in split(mon[-6:-3],r,a):
                for t,w in split(mon[-3:],r,a):
                    out[tuple(sorted(sites+s+t))] += c*u*w
    return clean(out)


def differences(q,p):
    # (x1-x2)^q (y1-y2)^p
    f = defaultdict(int)
    for i in range(q+1):
        for j in range(p+1):
            f[tuple(sorted(((i,j,0),(q-i,p-j,0))))] += (-1)**(i+j)*comb(q,i)*comb(p,j)
    return clean(f)


def area():
    # Symmetrizing x2 x3^2 times oriented Y area gives a scalar
    # Vandermonde times the area, up to a nonzero constant.
    f = defaultdict(int)
    for i,j in [(0,1),(1,2),(2,0)]:
        for l,k,sign in [(i,j,1),(j,i,-1)]:
            f[tuple((d,int(d==l),int(d==k)) for d in range(3))] += sign
    return clean(f)


def check():
    counts = terms = two = odd = 0
    z = (0,0,0)
    for a in [4,5,6,7,8]:
        A = 2*(a//2)
        for r in [1,2]:
            cases = [(differences(q,p),p) for p in range(1,5) for q in range(5)
                     if (p+q)%2==0 and p+q<A]
            cases.append((area(),2))
            for f,p in cases:
                assert f and max(sum(t) for v in f for t in v)<A
                assert all(not raising(f,s,t) for s,t in [(0,None),(1,None),(2,None),(2,1)])
                out = lift(f,p,r,a,A)
                marker = (A,0,0)
                assert out and all(sum(t)<=a for v in out for t in v)
                assert all(not raising(out,s,t) for s,t in
                           [(0,None),(1,None),(2,None),(1,0),(2,0),(2,1)])
                got = {tuple(t for t in v if t!=marker):c for v,c in out.items()
                       if v.count(marker)>=r}
                factor = scalar((0,)*r+(A,)*r,r,a)
                assert factor>0
                target = {tuple(sorted(v+(z,)*r)):c*factor for v,c in f.items()}
                assert got==target
                terms += len(out)
                counts += 1
                two += len(next(iter(f)))==3
            if a%2:
                assert not lift({(z,):1},0,1,a,a)
                odd += 1
    print("Averaged lifts, two-row examples, monomials:",counts,two,terms)
    print("Raising equations and recovered polynomials:",6*counts,counts)
    print("Odd-power cancellations:",odd)


if __name__=="__main__":
    check()
