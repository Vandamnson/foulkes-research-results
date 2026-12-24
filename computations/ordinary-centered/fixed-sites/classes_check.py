"""Giambelli assignments on fixed-point-free classes, compared with the character rule."""
from math import factorial, prod, comb
from itertools import permutations
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from full import chi
from cluster import parts
assert __debug__


def frobenius(lam):
    a=tuple(x-i-1 for i,x in enumerate(lam) if x>i)
    b=tuple(sum(x>j for x in lam)-j-1 for j in range(len(a)))
    return a,b


@cache
def hook_character(arm,leg,cycles):
    # Trace on the leg-th exterior power of the standard representation.
    pol=[1]+[0]*leg
    for t in cycles:
        for j in range(leg,t-1,-1):
            pol[j]-=(-1)**t*pol[j-t]
    for j in range(1,leg+1):
        pol[j]-=pol[j-1]
    assert abs(pol[-1])<=comb(arm+leg,leg)
    return pol[-1]


@cache
def assign(hooks,cycles):
    if not hooks:
        return int(not cycles),int(not cycles)
    arm,leg=hooks[0]
    v=number=0
    for s in range(1,1<<len(cycles)):
        p=tuple(j for i,j in enumerate(cycles) if s>>i&1)
        if sum(p)!=arm+leg+1:
            continue
        q=tuple(j for i,j in enumerate(cycles) if not (s>>i&1))
        w,r=assign(hooks[1:],q)
        v+=w*hook_character(arm,leg,p)
        number+=r
    return v,number


def main():
    terms=checks=nonzero=0
    for n in range(2,15):
        cnt=0
        cycles=[p for p in parts(n) if min(p)>=2]
        for lam in parts(n):
            a,b=frobenius(lam)
            d=prod((i+j+1)**(i+j+1) for i,j in zip(a,b))
            dim=chi(lam,(1,)*n)
            assert dim*d>=factorial(n)
            for rho in cycles:
                value=0
                for perm in permutations(range(len(a))):
                    h=tuple((u,b[j]) for u,j in zip(a,perm))
                    sign=(-1)**sum(i>j for p,i in enumerate(perm) for j in perm[p+1:])
                    c,m=assign(h,rho)
                    value+=sign*c
                    sizes=prod((i+j+1)**(i+j+1) for i,j in h)
                    assert m**2*sizes<=n**n and d<=2**n*sizes
                    terms+=1
                assert value==chi(lam,rho)
                nonzero+=value!=0
                cnt+=1
        print("size",n,"character matches",cnt)
        checks+=cnt
        assign.cache_clear()
    print("total",checks,"nonzero",nonzero,"determinant terms",terms)


if __name__=="__main__":
    main()
