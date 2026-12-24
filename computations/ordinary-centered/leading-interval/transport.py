"""Test the local trace bound by independent integer transportation problems."""
from collections import Counter, defaultdict, deque
from functools import cache
from itertools import product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ternary-interval"))
from characters import weights, multiply
from trace import dim, parts, shrink
assert __debug__


def irrep(label):
    x,a,b=label
    return Counter({(x,a-i,b+i):1 for i in range(a-b+1)})


def split(poly):
    # GL(1) x GL(2). Check by reconstructing the character.
    out=Counter()
    recovered=Counter()
    for (x,a,b),c in poly.items():
        if a>=b:
            copies=c-poly[x,a+1,b-1]
            assert copies>=0
            if copies:
                out[x,a,b]=copies
                for key in irrep((x,a,b)):
                    recovered[key]+=copies
    assert recovered==poly
    return out


@cache
def schur_dual(U,shape):
    # Here shape is the transposed diagram in (12), specialized on U*.
    out=Counter()
    for nu,c in weights(shape+(0,)*(len(U)-len(shape))).items():
        v=tuple(-sum(a*b for a,b in zip(nu,j)) for j in zip(*U))
        out[v]+=c
    assert sum(out.values())==dim(shape,len(U))
    return out


@cache
def possible(U,mu,b):
    # Use GL(2) tensor products instead of expanding either Schur functor.
    step=split(schur_dual(U,(1,)))
    positions={mu}
    for _ in range(b):
        new=set()
        for (x,u,v),(y,i,j) in product(positions,step):
            for h in range(1+min(u-v,i-j)):
                new.add((x+y,u+i-h,v+j+h))
        positions=new
    return frozenset(positions)


def feasible(supply,demand,edges):
    # Integral augmenting paths. Scale both sides to avoid any rounding.
    assert sum(supply.values())==sum(demand.values())
    amount=sum(supply.values())
    cap=defaultdict(Counter)
    def edge(i,j,c):
        cap[i][j]=c
        cap[j][i]=0
    for i,c in supply.items():
        edge("s",(0,i),c)
        for j in sorted(edges[i].intersection(demand)):
            edge((0,i),(1,j),amount)
    for j,c in demand.items():
        edge((1,j),"t",c)
    while amount:
        q=deque(["s"])
        par={"s":None}
        while q and "t" not in par:
            i=q.popleft()
            for j,v in cap[i].items():
                if v and j not in par:
                    par[j]=i
                    q.append(j)
        if "t" not in par:
            return False
        path=[]
        v="t"
        while v!="s":
            path.append((par[v],v))
            v=par[v]
        m=min(cap[i][j] for i,j in path)
        for i,j in path:
            cap[i][j]-=m
            cap[j][i]+=m
        amount-=m
    return True


def trials(d):
    for n in range(1,5):
        for top in parts(n):
            if len(top)>d:
                continue
            ends={top}
            for b in range(1,min(2,n)+1):
                ends={u for v in ends for u in shrink(v)}
                for src in sorted(ends):
                    yield (src,),(top,),b
    for a,b in product(((2,),(1,1)),repeat=2):
        yield ((1,),(1,)),(a,b),2


def mass(poly,scale):
    return {v:n*scale*(v[1]-v[2]+1) for v,n in poly.items()}


def main():
    checks=Counter()
    for mix in (((1,2,0),),((1,1,0),(2,0,0)),((1,1,0),(2,1,0)),
                ((1,0,0),(1,1,0),(2,1,0))):
        U=tuple(v for a in mix for v in irrep(a))
        for small,large,b in trials(len(U)):
            ratio=[prod(dim(shape,len(U)) for shape in row) for row in (small,large)]
            for label in ((9,6,6),(10,6,3),(11,7,6)):
                sides=[]
                # Apply the common factor, then both Schur functor specializations.
                for row in (small,large):
                    poly=irrep(label)
                    for shape in row:
                        poly=multiply(poly,schur_dual(U,shape))
                    sides.append(split(poly))
                source,target=sides
                left=mass(source,ratio[1])
                right=mass(target,ratio[0])
                edges={mu:possible(U,mu,b) for mu in source}
                assert feasible(left,right,edges)
                checks["transport problems"]+=1
                checks["two added labels"]+=b==2
                checks["two colors"]+=len(small)==2
                checks["tied common factor"]+=label[1]==label[2]
                checks["nontrivial on both sides"]+=min(len(left),len(right))>1
                checks["wrong mass without dimensions"]+=(
                    sum(source.values())*ratio[1]!=sum(target.values())*ratio[0])
    for k,v in sorted(checks.items()):
        print(k,v)
    assert min(checks.values())>0


if __name__=="__main__":
    main()
