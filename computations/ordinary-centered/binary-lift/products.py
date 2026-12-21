"""Compare binary characters at integer z, using horizontal strips and product ratios."""
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import interlace, partitions


@cache
def tableau(shape,rank,z):
    # Schur character on 1, z^2, ..., z^(2(rank-1)).
    if not shape:
        return 1
    if len(shape)>rank:
        return 0
    return sum(tableau(s,rank-1,z)*z**(2*(rank-1)*(sum(shape)-sum(s)))
               for s in interlace(shape))


def char(s,d,z):
    return Fraction(tableau(s,d+1,z),z**(d*sum(s)))


def q(d,z):
    if z==1:
        return Fraction(d)
    return Fraction(z**(2*d)-1,(z*z-1)*z**(d-1))


def boxes(shape):
    for i,row in enumerate(shape):
        for j in range(row):
            yield j-i,row-j+sum(x>j for x in shape[i+1:])


def hook(shape,d,z):
    v = Fraction(1)
    for c,l in boxes(shape):
        v *= q(d+1+c,z)/q(l,z)
    return v


def product_at(n,f,groups,z):
    left = n-sum(sum(s) for s in groups.values())
    v = char((left,) if left else (),f,z)
    for k,s in groups.items():
        v *= char(s,f-k,z)
    return v


def ratio(a,b,groups,z):
    d = sum(sum(s) for s in groups.values())
    ans = Fraction(1)
    for j in range(d):
        ans *= q(b-j,z)/q(a-j,z)
    for k,s in groups.items():
        for c,l in boxes(s):
            ans *= q(a-k+1+c,z)/q(b-k+1+c,z)
    return ans


def check():
    hooks = pairs = gains = losses = same = 0
    for m in range(1,9):
        for s in partitions(m,m):
            for d in range(len(s)-1,13):
                for z in (1,2,3):
                    assert char(s,d,z)==hook(s,d,z)
                    hooks += 1
    for a in range(4,9):
        b = 2*a
        for c,d in product(range(a+1),repeat=2):
            if c+d>a or c+d==0:
                continue
            for first,second in product(partitions(c,c),partitions(d,d)):
                if len(second)>a-1:
                    continue
                groups = {1:first,2:second}
                for z in (1,2):
                    v = ratio(a,b,groups,z)
                    S = product_at(a,b,groups,z)
                    T = product_at(b,a,groups,z)
                    assert S*v==T
                    pairs += 1
                    gains += int(v>1)
                    losses += int(v<1)
                    same += int(v==1)
    assert ratio(6,12,{2:(1,1,1)},1)<1
    assert gains+losses+same==pairs
    print("Specializations by horizontal strips",hooks)
    print("Complete ratio checks",pairs,"gains ties losses",gains,same,losses)
    print("Finite loss at a=6 b=12 column of three degree-two sites",ratio(6,12,{2:(1,1,1)},1))


if __name__=="__main__":
    check()
