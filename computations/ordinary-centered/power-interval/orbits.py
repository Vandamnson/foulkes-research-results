"""Split the four-variable Weyl extraction into two blocks of size two."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ternary-interval"))
from characters import partitions, restrict, coefficient, multiply, weights, evaluate
assert __debug__

pairs=((0,2),(0,3),(1,2),(1,3))
zero=(0,)*4
unit={zero:1}


def roots(poly,edges):
    for i,j in edges:
        r=tuple((k==j)-(k==i) for k in range(4))
        poly=multiply(poly,{zero:1,r:-1})
    return poly


def blocks(poly):
    out=roots(poly,((0,1),(2,3)))
    return {w:c for w,c in out.items() if c and w[0]>=w[1] and w[2]>=w[3]}


@cache
def tensor(a,b):
    # Two independent GL(2) tensor rules, valid for Laurent characters.
    x,y=a
    u,v=b
    return tuple((x+u-i,y+v+i) for i in range(min(x-y,u-v)+1))


def expand(first,second):
    ans=Counter()
    for a,c in first.items():
        for b,d in second.items():
            for t,u in product(tensor(a[:2],b[:2]),tensor(a[2:],b[2:])):
                ans[t+u]+=c*d
    return {v:n for v,n in ans.items() if n}


def ground(rank):
    # Direct part of count rank in the product of K factors.
    out=[Counter(unit)]+[Counter() for _ in range(rank)]
    for y in (1,2,4,8):
        for I in pairs:
            for j in range(1,rank+1):
                for v,c in out[j-1].items():
                    out[j][tuple(x+(i in I) for i,x in enumerate(v))]+=y*c
    return out[-1]


def run():
    stats=Counter()
    orbit=Counter({tuple(int(i in I) for i in range(4)):1 for I in pairs})
    # A separately symmetric residual with negative coefficients and weights.
    for r in range(7):
        direct=ground(r)
        cauchy=Counter()
        for lam in partitions(r,4):
            scalar=evaluate(lam,(1,2,4,8))
            z=restrict(lam,pairs,4)
            b=blocks(z)
            assert b and min(b.values())>0
            for v,c in z.items():
                cauchy[v]+=scalar*c
            stats["Cauchy shapes"]+=1
            for slopes in ((0,0,0,0),(3,3,1,0),(5,0,2,-2)):
                order=sorted(pairs,key=lambda I:(-sum(slopes[i] for i in I),I))
                highest=tuple(sum(j for j,I in zip(lam,order) if i in I) for i in range(4))
                assert b.get(highest,0)>0
                stats["highest lines"]+=1
        assert direct==cauchy
        first=blocks(cauchy)
        for rank in range(1,5):
            data=Counter({u+v:c*d for u,c in weights((rank+2,0)).items()
                          for v,d in weights((rank,-1)).items()})
            if rank%2:
                data=multiply(data,orbit)
            ext=roots(data,pairs)
            second=blocks(ext)
            calc=expand(first,second)
            assert calc==blocks(multiply(direct,ext))
            orig=multiply(direct,data)
            no_ext=expand(first,blocks(data))
            S=sum(next(iter(orig)))
            for h in partitions(S,4):
                if h[0]>r+rank+3:
                    continue
                want=coefficient(orig,h)
                assert want==calc.get(h,0)
                stats["four-variable extractions"]+=1
                stats["positive target"]+=want>0
                stats["negative target"]+=want<0
                stats["error without intergroup roots"]+=want!=no_ext.get(h,0)
            stats["negative second coefficients"]+=sum(x<0 for x in second.values())
            stats["negative entries in second weights"]+=sum(min(v)<0 for v in second)
    for k,v in sorted(stats.items()):
        print(k,v)
    assert min(stats.values())>0


if __name__=="__main__":
    run()
