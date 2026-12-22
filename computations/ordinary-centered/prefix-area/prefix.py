"""Test the column estimate on all nested diagrams and a large admissible shape."""
from math import log
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import parts

assert __debug__


def subshapes(columns, index=0, cap=None):
    if index == len(columns):
        yield ()
        return
    bound = columns[index] if cap is None else min(columns[index],cap)
    for j in range(bound+1):
        for tail in subshapes(columns, index+1, j):
            yield (j,)+tail


def exhaustive():
    print("size nested tests positive-overflow sharper-bound-equality")
    for size in range(1,18):
        nested = tests = overflow = sharp = 0
        # The outer columns belong to the product of a singleton shape
        # and k rows. k is taken as small as the column differences allow.
        for outer in parts(size):
            for inner in subshapes(outer):
                nested += 1
                k = max(x-y for x,y in zip(outer,inner))
                E = sum(y*(y-1)//2 for y in inner)
                W = size-sum(inner)
                for D in range(1,5):
                    P = sum(min(x,k+2*D) for x in outer)
                    assert (4*D-1)*(size-P) <= E
                    tests += 1
                    if size>P:
                        overflow += 1
                        sharp += (4*D-1)*(size-P)==E
                    # Adding N further generators of size at least two
                    # gives this strongest test when they are all pairs.
                    N = D+1
                    j = sum(inner)+W+N
                    p = size+2*N
                    assert 4*D*j <= 2*D*(p+P)+E
        print(size,nested,tests,overflow,sharp)


def costs():
    tests=equal=0
    for r in range(1,13):
        for h in range(13):
            for mask in range(1<<r):
                depths=[i+1 for i in range(r) if (mask>>i)&1]
                H=h+len(depths)
                energy=(H*(H-1)-h*(h-1))//2
                charge=energy+sum(depths)
                assert charge <= r*H
                tests+=1
                equal+=charge==r*H
    print("strip tests, equalities",tests,equal)


def scale():
    # Concrete integer parameters in (2), without expanding the partition.
    a = 2**200
    L = 10000
    B = 2*(a*a//(2*L*L))
    delta = (a+99)//100
    D = (B+delta-1)//delta
    w = 2*(a//2000)
    h = 1+(2*a-6*delta-w)//4
    p = w+4*(h-1)
    pref = w+4*min(h-1,34*D-1)
    assert a*a >= L*L*B and a*a <= (L+1)**2*B
    assert L+1 < log(a)**2 and log(L+1)**2 < 100
    assert B*100**2 <= delta**2 and 4*delta<=a
    assert w <= B and 2*B+p <= a*(a+1)
    assert h+2 <= a and h > a/log(a)**3
    assert a < p and p+pref <= 2*a-4*delta
    assert (B-w)//2 <= (a//2)*((a+1-w)//2)
    print("a=2^200 B=2*floor(a^2/(2*10^8))")
    print("p/a, h/a, prefix/a, slack/a in parts per million")
    print(*(v*10**6//a for v in (p,h,pref,2*a-4*delta-p-pref)))


if __name__=="__main__":
    exhaustive()
    costs()
    scale()
