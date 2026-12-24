"""Test the normalized trace without falling factorials and the gamma integral."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import permutations
from math import factorial, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'common-roots'))
from cluster import parts
assert __debug__


def hook(g):
    return factorial(sum(g))//prod(w-j+sum(x >= j for x in g[i+1:])+1
                                   for i,w in enumerate(g) for j in range(1,w+1))


@cache
def weight(g, rho):
    if not rho:
        return int(not sum(g))
    j = rho[0]
    return sum(weight(tuple(sorted(g[:i]+(s-j,)+g[i+1:], reverse=True)),rho[1:])
               for i,s in enumerate(g) if s >= j)


@cache
def chi(g, rho):
    v = 0
    for p in permutations(range(len(g))):
        u = tuple(w-i+p[i] for i,w in enumerate(g))
        if min(u,default=0) >= 0:
            v += (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])*weight(
                tuple(sorted(u,reverse=True)),rho)
    return v


def expansion(blocks, D):
    e = {(): Q(1)}
    for rho,b in blocks:
        f = Counter()
        for r,c in e.items():
            for i in range((D-sum(r))//sum(rho)+1):
                f[tuple(sorted(r+i*rho,reverse=True))] += c*b**i/factorial(i)
        e = f
    return e


def main():
    cnt = Counter()
    for D in range(2,12):
        for g in parts(D):
            if len(g)>5:
                continue
            dim = hook(g)
            assert dim == chi(g,(1,)*D)
            cnt["hook dimensions"] += 1
            for i in (-2,1,3):
                blocks=[((2,),Q(i,7)),((3,),Q(-1,9)),((2,2),Q(i+2,11)),
                        ((3,2),Q(1,13)),((4,3,2),Q(-1,23))]
                z = Counter()
                direct = Q(0)
                for rho,c in expansion(blocks,D).items():
                    l = sum(rho)
                    tr = chi(g,rho+(1,)*(D-l))
                    direct += c*tr/dim
                    cnt["characters"] += 1
                    cnt["negative characters"] += tr<0
                    # Coefficient from exp(p1), homogeneous specialization v/D.
                    z[l] += c*tr*factorial(D)/(dim*factorial(D-l)*D**l)
                result=sum(c*D**l*factorial(D-l)/factorial(D) for l,c in z.items())
                assert result == direct
                cnt["gamma identities"] += 1
                cnt["nonzero top coefficient"] += z[D] != 0
                cnt["changed with t fixed at mean scale D"] += sum(z.values()) != direct
                for l in z:
                    assert Q(D**l*factorial(D-l),factorial(D)) <= Q(68,25)**l
                    cnt["moment bounds"] += 1
    for k,v in cnt.items():
        assert v>0
        print(k,v)


if __name__ == "__main__":
    main()
