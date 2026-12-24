"""Deletion of a full row in the two normalizations, via branching dimensions."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"middle-area"))
from cycles import parts
assert __debug__


@cache
def dim(g):
    if not g:
        return 1
    return sum(dim(tuple(x for x in (g[:j]+(v-1,)+g[j+1:]) if x))
               for j,v in enumerate(g) if j==len(g)-1 or v>g[j+1])


def main():
    counts=Counter()
    for D in range(1,23):
        for xi in parts(D):
            c=xi[0]
            z=xi[1:]
            ratio=Q(dim(z),dim(xi))
            falling=factorial(D)//factorial(D-c)
            hooks=prod(c-j+sum(v>=j for v in xi) for j in range(1,c+1))
            assert ratio*falling==hooks<=(len(xi)+c)**c
            # After moving the integration powers to a common denominator.
            L=Q(103+3*D,7)
            p=Q(D,L)
            large=ratio*p**c
            small=ratio*falling/L**c
            assert large==hooks*p**c/falling
            assert small==hooks/L**c
            assert large<=hooks*(p/(D-c+1))**c
            counts["first-row deletions"]+=1
            counts["first two lengths equal"]+=bool(z and z[0]==c)
            counts["more than one box"]+=c>=2
            counts["different normalizations"]+=small!=large
            counts["empty old shape"]+=not z
    for k,v in counts.items():
        assert v>0
        print(k,v)


if __name__=="__main__":
    main()
