"""Two ways of integrating the crossings in both colors, including complete depletion."""
from fractions import Fraction as Q
from math import factorial as fac
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"cycle-roots"))
from pieri import parts,blocks,dim,roots,strips,trace
assert __debug__

p=Q(3,4),Q(2,5)


def inv(d,k):
    assert d>=k>=0
    return Q(fac(d-k),fac(d))


@cache
def expectation(x,y):
    d,e=sum(x),sum(y)
    return sum(a*trace(x,(),r)*trace(y,(),s)
               *inv(d,sum(r))*p[0]**sum(r)*inv(e,sum(s))*p[1]**sum(s)
               for (r,s),a in blocks(d,e).items())*fac(d)*fac(e)


def check(x,y,cnt):
    d,e=sum(x),sum(y)
    left=Counter()
    right=Counter()
    for (r,s),a in blocks(d,e).items():
        for u,w in roots(d-sum(r),0):
            for v,t in roots(e-sum(s),1):
                k,l=sum(r)+sum(u),sum(s)+sum(v)
                left[sum(u),sum(v)]+=a*w*t*trace(x,u,r)*trace(y,v,s)*inv(d,k)*inv(e,l)*p[0]**k*p[1]**l*fac(d)*fac(e)
                cnt["character insertions"]+=1
    for g,w in strips(x,0).items():
        for h,t in strips(y,1).items():
            i,j=d-sum(g),e-sum(h)
            right[i,j]+=w*t*p[0]**i*p[1]**j*expectation(g,h)
            cnt["Pieri endpoints"]+=1
    for i,j in product(range(d+1),range(e+1)):
        assert left[i,j]==right[i,j],(x,y,i,j,left[i,j],right[i,j])
        cnt["bidegrees"]+=1
        cnt["both exhausted nonzero"]+=i==d and j==e and i*j>0 and left[i,j]!=0
        cnt["nonzero mixed"]+=i*j>0 and left[i,j]!=0
    cnt["shape pairs"]+=1


def main():
    cnt=Counter()
    for d,e in product(range(6),repeat=2):
        for x,y in product(parts(d),parts(e)):
            check(x,y,cnt)
    for k,v in sorted(cnt.items()):
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
