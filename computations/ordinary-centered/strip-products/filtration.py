"""Compare the centered increment with every summand of its Pieri expansion."""
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import centered, decompose, interlace, orbits, partitions


@cache
def free(size,j):
    # h_j[h_2+h_3+...] by weight enumeration and Kostka inversion.
    def weight(w):
        row=orbits(w,2,size)
        return row[j] if j<len(row) else 0
    return decompose(list(partitions(size,5)),weight)


@cache
def B(j,rho):
    # Multiply by W using signed vertical strips.
    if j<0 or sum(rho)<2*j:
        return 0
    val=0
    for drop in product((0,1),repeat=len(rho)):
        w=tuple(x-y for x,y in zip(rho,drop))
        if any(x<y for x,y in zip(w,w[1:])):
            continue
        w=tuple(x for x in w if x)
        val+=(-1)**sum(drop)*free(sum(w),j)[w]
    return val


def split(n,mu):
    size=sum(mu)
    return [(j,rho,B(j,rho)) for rho in interlace(mu)
            for j in (n-size+sum(rho),) if j>=0]


def audit():
    total=allpos=large=largepos=low=negative=examples=0
    bad=None
    for size in range(1,18):
        for mu in partitions(size,5):
            t=len(mu)
            for n in range(3,10):
                inc=centered(n,mu)-centered(n-1,mu)
                parts=split(n,mu)
                assert sum(w for j,rho,w in parts)==inc>=0
                total+=1
                allpos+=inc>0
                for j,rho,w in parts:
                    if size>n+t:
                        assert w>=0
                        large+=1
                        largepos+=w>0
                        low+=w>0 and j<=t
                    if w<0:
                        assert sum(rho)<=j+t
                        negative+=1
                        if j>0 and not bad:
                            bad=(n,mu,j,rho,w,inc)
                examples+=size>n+t and inc>0 and sum(w>0 for j,rho,w in parts)>1
    print("Centered increment identities, positive increments",total,allpos)
    print("Terms above the size cutoff, positive, positive with j <= height",large,largepos,low)
    print("Positive increments with several positive terms above cutoff",examples)
    print("Negative terms below or at cutoff",negative)
    print("One negative term (n, lower shape, j, residual, term, increment)",bad)
    assert bad and examples and low


if __name__=="__main__":
    audit()
