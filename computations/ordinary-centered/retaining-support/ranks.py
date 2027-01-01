"""Exact small ranks for Restriction.md and Deletion.md.
The exterior support spans are formed as products of initial minors.
"""
from math import lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'growing-row-sum'))
from growing_restriction import multiminors, supported, insert, residual, substitute, times, plus


def coords(m):
    return [{i:1} for i in range(m)]+[{i:-1 for i in range(m)}]


def integer_insert(space,f):
    k = lcm(*(v.denominator for v in f.values()))
    insert(space,{m:int(v*k) for m,v in f.items()})


def graded(N,nu,f):
    q = nu[0]
    assert f+q<N
    n = N-1
    W = coords(n)
    plusW = [{**{j:N*z for j,z in c.items()},n:-1} for c in W]+[{n:1}]
    old = supported(nu,W,f)
    new = supported(nu,plusW,f)
    filtered = {}
    for g in new.values():
        insert(filtered,{(sum(j==n for _,j in m),m):a for m,a in g.items()})
    assert len(new)==len(filtered)
    gr = [{} for _ in range(q+1)]
    for (r,_),g in filtered.items():
        insert(gr[r],{m:v for (d,m),v in g.items() if d==r})
    assert sum(map(len,gr))==len(new)
    check = [{} for _ in range(q+1)]
    dims = [0]*(q+1)
    for g in multiminors(nu,coords(N)[:-1]):
        y = substitute(g,n)
        r, = {len(p) for p in y}
        dims[r] += 1
        col = {(0,p,m):v for p,h in y.items() for m,v in residual(old,h).items()}
        col.update({(1,(),m):v for m,v in residual(gr[r],g).items()})
        integer_insert(check[r],col)
    for sub in check:
        assert all(k==0 for k,p,m in sub)
    print("graded",N,nu,f,dims,list(map(len,gr)),list(map(len,check)),flush=True)


def delete(g, N, missing):
    # Use the first N coordinates as a basis on V_{N+1}, then drop one
    # label and express in the first N-1 remaining coordinates.
    targets = coords(N-1)
    targets.insert(missing,{})
    out = {}
    for mon,value in g.items():
        t = {():value}
        for row,j in mon:
            t = times(t,{((row,k),):v for k,v in targets[j].items()})
        plus(out,t)
    return out


def deletion(N,nu,e):
    assert e+nu[0]<=N
    cover = supported(nu,coords(N),e)
    low = supported(nu,coords(N),e-1)
    low2 = supported(nu,coords(N-1),e-1)
    rank = {}
    for g in cover.values():
        col = {(j,m):v for j in range(N+1)
               for m,v in residual(low2,delete(g,N,j)).items()}
        integer_insert(rank,col)
    assert len(rank)==len(cover)-len(low)
    print("delete",N,nu,e,len(cover),len(low),len(rank),flush=True)


if __name__=='__main__':
    assert __debug__
    for N,nu in [(4,(2,)),(4,(2,1)),(5,(2,)),(5,(2,1)),(5,(2,2)),(5,(3,)),
                 (5,(3,1)),(6,(3,1)),(6,(3,2)),(6,(4,1)),(6,(3,1,1))]:
        for f in range(1,N-nu[0]):
            graded(N,nu,f)
        for e in range(len(nu),N-nu[0]+1):
            deletion(N,nu,e)
