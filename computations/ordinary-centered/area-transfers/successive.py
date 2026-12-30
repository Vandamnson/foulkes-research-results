"""Exact highest-space tests of successive transfers and subsequent averaging."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"singleton-angles"))
from angles import highest, rank, transfer

assert __debug__


def symmetric_terms(v,levels,exclude):
    # Symmetric coinvariants on sites of equal degree. Do not include slot zero.
    blocks=defaultdict(list)
    for j,level in enumerate(levels,1):
        if j not in exclude:
            blocks[level].append(j)
    out=defaultdict(int)
    for mon,w in v.items():
        row=list(mon)
        for indices in blocks.values():
            for j,value in zip(indices,sorted(mon[j] for j in indices)):
                row[j]=value
        out[tuple(row)]+=w
    return {m:w for m,w in out.items() if w}


def check(i,H,r1,r2,levels,tail,positive=True):
    r=r1+r2
    assert all(y>=r or r2<=y<r or r1<=y<r2 for y in levels)
    mu=(i+H,)+tail
    assert sum(mu)==i-r+sum(levels)
    if positive:
        for R,h in ((r1,H),(r2,H+r1),(r,H)):
            assert R>h and R>=2
            full=R+h
            assert ((2*full-R-1)*(full+len(levels)-2)+2*(full-1)*(max(levels)-1)
                    <(R-1)*(i+H))
    old=[k+1 for k,y in enumerate(levels) if y>=r]
    first=[k+1 for k,y in enumerate(levels) if r1<=y<r2]
    second=[k+1 for k,y in enumerate(levels) if r2<=y<r]
    pairs=[[(k,r)] for k in old]+[[(j,r1),(k,r2)] for j,k in product(first,second)]
    cols=[]
    inputs=0
    classes=set()
    symmetric=[]
    source=0
    for route in pairs:
        shape=[i,*levels]
        for k,z in route:
            shape[k]-=z
        tag=tuple(levels[k-1] for k,z in route)
        fresh=tag not in classes
        classes.add(tag)
        fs=highest(tuple(shape),mu)
        inputs+=len(fs)
        if fresh:
            source+=rank([symmetric_terms(f,levels,[k for k,z in route]) for f in fs])
        for f in fs:
            out=f
            for k,z in route:
                out=transfer(out,k,0,z)
            assert out
            cols.append(out)
            if fresh:
                symmetric.append(symmetric_terms(out,levels,[]))
    n=rank(cols)
    m=rank(symmetric)
    if positive:
        assert n==inputs and m==source and n>0
    else:
        assert n<inputs
    print("labels",levels,"type",mu,"orders",r1,r2,
          f"ordered {n}/{inputs} averaged {m}/{source}")
    return n,m


if __name__=="__main__":
    cases=[(84,0,2,5,(2,5,7),(7,)),
           (84,1,2,5,(3,5,7),(6,1)),
           (84,1,2,5,(2,2,5,7),(8,)),
           (84,1,2,5,(2,3,5,7),(9,)),
           (84,1,2,5,(2,5,5,7),(11,)),
           (84,1,2,5,(2,5,6,7),(12,))]
    result=[check(*case) for case in cases]
    print("Total ordered and averaged ranks",*map(sum,zip(*result)))
    print("Negative control allowing a second copy of the first power")
    check(84,2,2,5,(2,2,5,7),(7,),False)
