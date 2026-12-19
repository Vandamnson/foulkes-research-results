"""Cross-check all reserve multipliers by averaging fixed weights over cycle types."""
from collections import Counter
from functools import cache
from itertools import product,permutations
from math import prod,factorial
from contextlib import redirect_stdout
from io import StringIO
import reserve
from demand import parts

@cache
def fixed(cycles,v,lo,hi):
    if not cycles:return int(not v)
    if not lo*sum(cycles)<=sum(v)<=hi*sum(cycles):return 0
    d=cycles[0]
    if len(cycles)==1:
        return int(all(u%d==0 for u in v))
    x=0
    for t in product(*(range(1+min(hi,u//d)) for u in v)):
        if lo<=sum(t)<=hi:
            w=tuple(sorted((u-d*q for u,q in zip(v,t) if u>d*q),reverse=True))
            x+=fixed(cycles[1:],w,lo,hi)
    return x

@cache
def orbit(l,v,lo,hi):
    scale=factorial(l)
    val=0
    for cyc in parts(l):
        denom=prod(d**m*factorial(m) for d,m in Counter(cyc).items())
        val+=scale//denom*fixed(cyc,v,lo,hi)
    assert val%scale==0
    return val//scale

def alternate(mu,l,lo,hi):
    n=len(mu)
    terms=Counter()
    for a in permutations(range(n)):
        v=tuple(mu[i]+a[i]-i for i in range(n))
        if min(v,default=0)<0:continue
        w=tuple(sorted(filter(None,v),reverse=True))
        terms[w]+=(-1)**sum(a[i]>a[j] for j in range(n) for i in range(j))
    return sum(c*orbit(l,w,lo,hi) for w,c in terms.items() if c)

def check():
    old=reserve.component
    data={}
    def collect(mu,count,lo,hi):
        v=old(mu,count,lo,hi)
        if len(mu)<=count and lo*count<=sum(mu)<=hi*count:
            data[mu,count,lo,hi]=v
        return v
    reserve.component=collect
    with redirect_stdout(StringIO()):
        for p in range(13,26):
            reserve.check(p,False)
            if p>=24:reserve.check(p,True)
    print('collected',len(data),flush=True)
    total=0
    for spec in sorted({(lo,hi) for mu,l,lo,hi in data}):
        cases=0
        for v,t in data.items():
            if v[-2:]==spec:
                assert alternate(*v)==t,(v,t)
                cases+=1
        total+=cases
        fixed.cache_clear();orbit.cache_clear()
        print(*spec,cases,flush=True)
    print('verified',total,flush=True)

if __name__=='__main__':check()
