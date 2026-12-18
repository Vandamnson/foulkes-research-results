"""Exact checks of the tail path, the freed site, and joint cap probabilities."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-flags'))
from check import dim, pts, branch, ordered
from blocks import mult

assert __debug__


@cache
def survive(rho,a):
    if not rho:
        return 1
    L = a*(1+len(rho))-sum(rho)
    total = 0
    for nu in branch(rho):
        d = sum(rho)-sum(nu)
        if d<=a and L-a+d>=rho[0]:
            total += survive(nu,a)
    return total


@cache
def violations(rho,a):
    if not rho:
        return (1,)
    h = [0]*(len(rho)+1)
    for nu in branch(rho):
        offset = int(sum(rho)-sum(nu)>a)
        for j,c in enumerate(violations(nu,a)):
            h[j+offset] += c
    return tuple(h)


@cache
def high(rho,a,j):
    if j==0:
        return dim(rho)
    return sum(high(nu,a,j-1) for nu in branch(rho) if sum(rho)-sum(nu)>a)


def main():
    shapes = freed = changed = levels = strict = 0
    for n in range(3,9):
        for a in range(1,min(7,25//n)+1):
            for lam in pts(a*n,a*n,n):
                rho = lam[1:]
                k = ordered(lam,a)
                assert k==survive(rho,a)
                shapes += 1
                distribution = violations(rho,a)
                D = dim(rho)
                assert sum(distribution)==D
                partial = 0
                p = Q(high(rho,a,1),D)
                for j in range(n):
                    mass = high(rho,a,j)
                    assert mass*comb(n-1,j)==sum(comb(i,j)*c for i,c in enumerate(distribution))
                    assert Q(mass,D)<=p**j
                    partial += (-1)**j*comb(n,j)*mass
                    assert (-1)**j*(partial-k)>=0
                    levels += 1
                    strict += partial!=k
                assert partial==k
                assert sum(Q((-1)**i*c,comb(n-1,i)) for i,c in enumerate(distribution))==k
                u = (max(0,rho[0]-a)+n-2)//(n-1)
                if u<=a:
                    content = (a-u,)*(n-1)+(a+(n-1)*u,)
                    k0 = mult(lam,content)
                    assert k0==violations(rho,a-u)[0]<=k
                    freed += 1
                    changed += u>0
    print('Tail survival:',shapes,'labels,',levels,'ordered partial sums,',strict,'strict')
    print('Freed site and cap probability:',freed,'comparisons,',changed,'with a degree change')


if __name__=='__main__':
    main()

