"""Check paired counts and the shifted diagonal bound with rational weights."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import G
assert __debug__


def evaluate(f,r,x):
    out=Q(0)
    for c in reversed(G(f,r)):
        out=out*x+c
    return out


def diagonals():
    cnt=Counter()
    for x,b,c in ((Q(3,4), Q(1,3), Q(1,6)),(Q(8,9),Q(2,5),Q(1,9))):
        for f,e,i in product(range(2,8),range(1,5),range(14)):
            for k in range(1,5):
                total=Q(0)
                for l in range(1,e+1):
                    s=f+l-i
                    if s<0:
                        continue
                    direct=sum((x**(s-v-w)*b**v*c**w)**k
                               for v in range(s+1) for w in range(s-v+1))
                    shifted=x**(k*s)*sum((b/x)**(v*k)*(c/x)**(w*k)
                                          for v in range(s+1) for w in range(s-v+1))
                    assert direct==shifted
                    total+=direct
                    cnt["diagonal identities"]+=1
                assert total<=e*x**(f-i)/(1-b/x)/(1-c/x)
                cnt["shifted bounds"]+=1
                cnt["active term above old cap"]+=i>f and total>0
    return cnt


def main():
    cnt=diagonals()
    for x in (Q(1,2),Q(2,3),Q(17,19)):
        for f in range(1,13):
            for r in range(14):
                old=evaluate(f,r-1,x)
                new=evaluate(f,r,x)
                assert 1-old/new==x**r*(1-x**f)/(1-x**(r+f))
                cnt["count changes"]+=1
                if r:
                    for e in range(1,6):
                        ratio=prod((1-x**(f+r-1+l))/(1-x**(f+l)) for l in range(1,e+1))
                        assert old*ratio==evaluate(f+e,r-1,x)
                        assert 1<=ratio<=(1-x**(f+1))**(-e)
                        cnt["cap products"]+=1
                        cnt["negative pair before size restriction"]+=old*ratio>new
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
