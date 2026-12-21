"""Test centered gain, cap cost, and both of its upper bounds separately."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys

root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/"sum-bound"),str(root/"singleton-count")]
from characters import centered, interlace, orbits, decompose, partitions
from increments import shifts


@cache
def row(w,degree,cap):
    return orbits(tuple(sorted((i for i in w if i),reverse=True)),degree,cap)


@cache
def M(mu,n,F):
    return sum(s*sum(row(w,1,F)[:n+1]) for w,s in shifts(mu,True))


@cache
def B(j,rho):
    val=0
    for w,sign in shifts(rho,True):
        r=row(w,2,sum(rho))
        if len(r)>j:
            val+=sign*r[j]
    return val


def split(n,mu):
    return [(j,rho,B(j,rho)) for rho in interlace(mu)
            for j in (n-sum(mu)+sum(rho),) if j>=0]


@cache
def uncentered(a,m,lo):
    # All monomials of degree at least two, or at most a nonempty sites.
    def weight(w):
        row=orbits(w,lo,m)
        return sum(row if lo==2 else row[:a+1])
    return decompose(list(partitions(m,4)),weight)


def loss(a,mu):
    sums=Counter()
    for chi in interlace(mu):
        j=sum(mu)-sum(chi)
        if j<=a:
            continue
        val=centered(a,chi)
        sums[j]+=val
        assert val<=uncentered(a,sum(chi),1)[chi]
        assert val<=uncentered(a,sum(chi),2)[chi]
    return sum(sums.values())


def run():
    shapes=inequalities=strict=positive=success=negative=multiple=0
    for a in range(4,9):
        for m in range(a+4,19):
            for mu in partitions(m,4):
                if len(mu)>a-1 or mu[0]<=a or m+mu[0]>a*a or m<=a+1+len(mu):
                    continue
                d=centered(a+1,mu)-centered(a,mu)
                z=loss(a,mu)
                parts=split(a+1,mu)
                assert sum(v for _,_,v in parts)==d
                assert all(v>=0 for _,_,v in parts)
                cap=centered(a+1,mu)-M(mu,a+1,a)
                assert 0<=cap<=z
                shapes+=1
                positive+=z>0
                success+=d>z>0
                negative+=d<z
                multiple+=sum(v>0 for _,_,v in parts)>1 and z>0
                for b in sorted({a+1,a+2,max(a+1,mu[0])}):
                    s=M(mu,a,b)
                    t=M(mu,b,a)
                    assert s<=centered(a,mu)
                    assert M(mu,a+1,a)<=t
                    assert t-s>=d-z
                    inequalities+=1
                    strict+=t-s>d-z
    print("Shapes, positive Z, D > Z > 0, D < Z, multiple positive terms with cost",
          shapes,positive,success,negative,multiple)
    print("Ordinary comparisons against D-Z, strict inequalities",inequalities,strict)
    assert success and strict and multiple
    for a,mu in ((7,(10,5,1)),(8,(12,7,2)),(10,(15,13,2)),(11,(19,14,2,1))):
        d=centered(a+1,mu)-centered(a,mu)
        z=loss(a,mu)
        cap=centered(a+1,mu)-M(mu,a+1,a)
        by_count=Counter()
        for j,rho,value in split(a+1,mu):
            by_count[j]+=value
        best=max(by_count,key=by_count.get)
        assert 0<=cap<=z and sum(by_count.values())==d
        print(a,mu,"D, Z, actual cost, largest count contribution, count",
              d,z,cap,by_count[best],best)


if __name__=="__main__":
    run()
