"""Exhaust mixed strip chains on small shapes and compare long-portion majorants."""
from collections import Counter
from math import factorial as fac, prod
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import parts
assert __debug__


@cache
def tr(x):
    return tuple(sum(k>=j for k in x) for j in range(1,max(x,default=0)+1))


def falling(n,k):
    return fac(n)//fac(n-k)


@cache
def strips(x):
    return [tuple(k for k in y if k) for y in product(*(range(a,b+1) for a,b in zip(x[1:]+(0,),x)))]


def verify(x,steps,H,cnt):
    bins=Counter()
    n0={}
    seen=set()
    distances=0
    raw=1
    small=0
    y=x
    for sign,z in steps:
        r,s=(tr(y),tr(z)) if sign else (y,z)
        orig=tr(x) if sign else x
        for k,u in enumerate(r):
            m=s[k] if k<len(s) else 0
            if 3*u<=H:
                small+=u-m
                continue
            raw*=Q(falling(u,u-m),orig[k]**(u-m))
            n0[sign,k]=orig[k]
            bins[sign,k]+=u-m
            for j in range(m+1,u+1):
                pair=(j,k+1) if sign else (k+1,j)
                assert pair not in seen
                seen.add(pair)
                distances+=orig[0]-j
        y=z
    D=sum(x)
    D1=max(D,sum(n0.values()))
    assert D1<=D+Q(3*D,H)**2
    l=sum(bins.values())
    assert l+small==D-sum(y)
    assert distances>=sum(h*(h-1)//2 for h in bins.values())
    assert 2*distances+l>=Q(l*l*H,6*D)
    bound=prod(Q(falling(n,bins[k]),n**bins[k]) for k,n in n0.items())
    assert raw<=bound
    cnt["chains"]+=1
    cnt["loss from earlier opposite strip"]+=raw<bound
    cnt["row-column intersection counted twice"]+=D1>D
    cnt["long and short removals"]+=bool(l*small)
    cnt["fully deleted"]+=not y
    cnt["repeated orientations with successive losses"]+=any(v>=2 for v in bins.values())


def main():
    cnt=Counter()
    for D in range(1,10):
        for x in parts(D):
            H=max(x[0],len(x))
            for orientation in ((0,1,0),(1,0,1)):
                def walk(y,i,steps):
                    if i==3:
                        verify(x,steps,H,cnt)
                        return
                    sg=orientation[i]
                    for u in strips(tr(y) if sg else y):
                        z=tr(u) if sg else u
                        walk(z,i+1,steps+[(sg,z)])
                walk(x,0,[])
    for k,v in sorted(cnt.items()):
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
