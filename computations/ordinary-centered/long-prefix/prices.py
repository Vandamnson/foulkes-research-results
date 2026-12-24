"""Exact fractional occupations, including partial ties on coordinate faces."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from collections import Counter
assert __debug__


def shell(t, bound):
    if not t:
        yield (),bound
        return
    for u in range(bound//t[0]+1):
        for v,c in shell(t[1:],bound-u*t[0]):
            yield (u,)+v,c


def check(t,b):
    m=len(t)
    mass=slack=ties=0
    moments=[0]*m
    low=[0]*m
    shifted=[0]*m
    active=[0]*m
    for u,s in shell(t,b):
        weight=6 if s else (sum(i*x for i,x in enumerate(u,1))+3)%7
        mass+=weight
        slack+=s
        ties+=int(0<weight<6)
        for i,x in enumerate(u):
            moments[i]+=weight*x
            active[i]+=x*(s>0)
            shifted[i]+=max(0,(s-1)//t[i])
            low[i]+=int(s>0)
    assert active==shifted
    assert mass*b==6*slack+sum(p*x for p,x in zip(t,moments))
    assert (m+1)*6*slack>=mass*b
    for p,x,n in zip(t,moments,low):
        assert p*x<=6*slack<=p*(x+6*n)<=p*(x+mass)
        assert p*x*(m+1)*(x+mass)>=mass*b*x
    return bool(ties),sum(p*x==6*slack for p,x in zip(t,moments))


def main():
    counts=Counter()
    for m in range(1,7):
        for b in (7,11,19):
            for t in combinations_with_replacement(sorted({1,2,3,b//2,b-1,b}),m):
                if sum(p<=2 for p in t)>3:
                    continue
                partial,equal=check(t,b)
                counts[m]+=1
                counts[0]+=partial
                counts[-1]+=equal
    print("price grids by dimension",[(m,counts[m]) for m in range(1,7)])
    print("grids with partial ties",counts[0],"upper equalities",counts[-1])
    assert counts[0] and counts[-1]


if __name__=="__main__":
    main()
