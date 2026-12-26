"""Reduced integer budgets and greedy splitting, plus the narrower hook family."""
from fractions import Fraction
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-brackets"))
from determinants import pair
assert __debug__
rng=Random(43278)


def budget():
    accepted=0
    cases=[0,0,0]
    for _ in range(150000):
        g=rng.randint(7,500)
        e=rng.randint(0,1)
        y=rng.randint(0,g)
        n=g-y
        x=rng.randint(0,(2*g+1-e-y)//2)
        u=rng.randint(0,min(n,x))
        N=n-u
        Rmax=2*g+2-e-2*x-y-max(1,N)
        if Rmax<0: continue
        R=rng.randint(0,Rmax)
        m=rng.choice([1,rng.randint(2,(g+2)//2)])
        z=0 if m==1 else rng.randint(0,g+2-2*m)
        A=g+2-z-m
        L=A-m
        f=rng.randint(max(0,N-g+L),min(N,L))
        t=rng.randint(0,min(u,L-f))
        j=f//2
        k=(L-f-t)//2
        p=A-j-k
        M=N-2*j
        r=min(M,1 if m==1 else z+2)
        v=3*g+4-2*e-2*x-R-y
        site=v+u+j+r
        b=2*((9*g+21)//4)+1
        assert 2*p+M+2*r+8+R<=4*g+16<=b+1
        cap=site+2*p+[5,3,2][min(j,2)]+R+x-u
        if j<2: assert cap<=4*g+15
        else: assert 2*cap<=9*g+20
        assert cap<=b
        accepted+=1
        cases[min(j,2)]+=1
    return accepted,cases


def placement():
    for _ in range(10000):
        start=rng.randrange(200)
        extra=rng.randrange(50)
        last=rng.randrange(3)
        sizes=[rng.randint(1,5+extra) for _ in range(rng.randrange(50))]
        gap=start
        for a in sizes+[2]*last:
            gap=abs(gap-a)
        assert gap<=max(start-sum(sizes)-2*last,[5,3,2][last]+extra)


if __name__=="__main__":
    print("Relaxed budgets and counts by number of reserved pairs",budget())
    placement()
    print("10000 placements of even blocks")
    c=pair(4,{1:1,2:2,3:1},{1:1,2:2,3:1})
    assert c==Fraction(1,6)
    print("Quartic contraction",c)
    for i in range(1,101):
        g=8*i
        b=36*i+11
        assert 4*g+4<=b-2 and 4*g+6<=b<5*g+10
        assert g+2+3*g//2+2*(g+2)+5==b
        assert g+2+4*(g//4)+20*i+10==b+1
    print("100 widths in the hook family")
