"""Exact mixed-power splitting with up to one harmonic quadratic site.

Small labelled highest spaces are computed independently of the
sufficient numerical bounds in the proof. All ranks are rational.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"singleton-angles"))
from angles import accumulate, highest, rank, transfer

assert __debug__


def complement(vs,ws):
    pivots={}
    cols=[]
    for block,items in enumerate((ws,vs)):
        for vec in items:
            v=dict(vec)
            while v:
                i=max(v)
                if i not in pivots:
                    pivots[i]=v
                    if block:
                        cols.append(vec)
                    break
                w=pivots[i]
                accumulate(v,w,-Fraction(v[i],w[i]))
    return cols


def test(t,active,quadratic,step,muwt):
    mu=(muwt[0],)+muwt[1:]
    assert t+sum(active)+2*quadratic==sum(mu)
    m=len(active)
    out=Counter()

    @lru_cache(None)
    def basis(t,xs,nu):
        if t>mu[0] or any(x<0 for x in xs):
            return []
        return highest((t,)+xs+((nu,) if quadratic else ()),mu)

    @lru_cache(None)
    def harmonic_relations(t,xs):
        if not quadratic:
            return []
        return [transfer(v,m+1,0,1) for v in basis(t+1,xs,1)]

    @lru_cache(None)
    def incoming(t,xs,powers):
        cols=list(harmonic_relations(t,xs))
        for j,r in enumerate(powers):
            pre=xs[:j]+(xs[j]-r,)+xs[j+1:]
            cols.extend(transfer(v,j+1,0,r) for v in basis(t+r,pre,2))
        return cols

    @lru_cache(None)
    def prim(t,xs,powers):
        return complement(basis(t,xs,2),incoming(t,xs,powers))

    def move(v,sizes):
        for j,size in enumerate(sizes,1):
            if size:
                v=transfer(v,j,0,size)
        return v

    mixed=(1,1)+(step,)*(m-2)
    coarse=(step,)*m
    for xs in product(*(range(x+1) for x in active)):
        t0=t+sum(active)-sum(xs)
        cols=basis(t0,xs,2)
        if not cols:
            continue
        rel=harmonic_relations(t0,xs)
        rem=len(cols)-rank(rel)
        for ps in (mixed,coarse):
            images=[]
            for sizes in product(*(range(0,x+1,r) for x,r in zip(xs,ps))):
                low=tuple(x-u for x,u in zip(xs,sizes))
                for p in prim(t0+sum(sizes),low,ps):
                    images.append(move(p,sizes))
            assert len(images)==rem and rank(rel+images)==len(cols)
            out.update(blocks=1,dimension=rem)
        nested=[]
        for u1,u2 in product(range(step),repeat=2):
            low=(xs[0]-u1,xs[1]-u2)+xs[2:]
            for p in prim(t0+u1+u2,low,mixed):
                nested.append(move(p,(u1,u2)))
                if u1+u2:
                    out['nonzero shift']+=1
        inc=incoming(t0,xs,coarse)
        assert rank(inc+nested)==rank(inc)+len(nested)==len(cols)
        out['nested']+=len(nested)

    print(t,active,quadratic,step,mu,dict(out))
    assert out["nonzero shift"]>0


for spec in ((22,(3,4,3),0,2,(26,6)),
             (26,(3,3,2),1,2,(30,6)),
             (25,(2,2,2,2),1,2,(29,6)),
             (30,(4,3,4),1,3,(35,8)),
             (20,(2,2,2),1,2,(24,3,1))):
    test(*spec)
