"""Two independent tests of the pair Casimir calculation, in exact arithmetic."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"polarized-quotient"))
from singleton import lower, linear_deps, apply


def content(parts):
    return sum(x*(x-2*k+1) for k,x in enumerate(parts,1))


def theta(x,y,s):
    return (min(x,y)-s)*(max(x,y)+1-s)


def op(u,i,j):
    """Cross operator plus min(x,y) on monomials of one tensor product."""
    out=Counter({u:min(sum(u[i]),sum(u[j]))})
    for l,a in enumerate(u[i]):
        for k,b in enumerate(u[j]):
            if a*b:
                w=list(u)
                w[i]=lower(w[i],l,k)
                w[j]=lower(w[j],k,l)
                out[tuple(w)]+=a*b
    return out


def raising(u):
    out=Counter()
    for i,part in enumerate(u):
        for k,n in enumerate(part):
            if k and n:
                out[k,u[:i]+(lower(part,k,k-1),)+u[i+1:]]+=n
    return out


def weights(d,n):
    if n==1:
        yield (d,)
    else:
        for i in range(d+1):
            for tail in weights(d-i,n-1):
                yield (i,)+tail


def matrices(degrees,n):
    by=defaultdict(list)
    for u in product(*(weights(x,n) for x in degrees)):
        w=tuple(map(sum,zip(*u)))
        if w==tuple(sorted(w,reverse=True)):
            by[w].append(u)
    pairs=list(combinations(range(len(degrees)),2))
    stats=Counter()
    for w,cols in by.items():
        for v in linear_deps((u,raising(u)) for u in cols):
            total=Counter()
            for i,j in pairs:
                part=apply(lambda u:op(u,i,j),v)
                assert not apply(raising,part)
                for u,t in part.items():
                    total[u]+=2*t
                # Product of linear factors over all predicted pair eigenvalues.
                cur=v
                for s in range(min(degrees[i],degrees[j])+1):
                    val=theta(degrees[i],degrees[j],s)
                    res=apply(lambda u:op(u,i,j),cur)
                    cur={u:c for u in cur.keys()|res.keys()
                         if (c:=res.get(u,0)-val*cur.get(u,0))}
                assert not cur
                stats["pair polynomials"]+=1
            assert total==Counter({u:(content(w)-content(degrees))*t for u,t in v.items()})
            stats["highest vectors"]+=1
            def ij(w,i,j):
                return apply(lambda u:op(u,i,j),w)
            stats["noncommuting"]+=int(ij(ij(v,0,1),1,2)!=ij(ij(v,1,2),0,1))
    print("matrices",degrees,"letters",n,dict(sorted(stats.items())),flush=True)


@cache
def add(shape,d):
    """Pieri by interlacing, without matrices."""
    bounds=[range(shape[i],shape[i-1]+1) for i in range(1,len(shape))]
    result=[]
    for tail in product(*bounds):
        x=sum(shape)+d-sum(tail)
        if x>=shape[0]:
            result.append((x,)+tail)
    return result


def character(degrees,n):
    return extend((0,)*n,degrees)


def extend(base,rest):
    by=Counter({base:1})
    for d in rest:
        nxt=Counter()
        for shape,m in by.items():
            for target in add(shape,d):
                nxt[target]+=m
        by=nxt
    return by


def traces(degrees,n):
    all_shapes=character(degrees,n)
    sums=Counter()
    ranks=Counter()
    mults=0
    for i,j in combinations(range(len(degrees)),2):
        x,y=degrees[i],degrees[j]
        rest=tuple(d for k,d in enumerate(degrees) if k not in (i,j))
        recovered=Counter()
        for s in range(min(x,y)+1):
            part=extend((x+y-s,s)+(0,)*(n-2),rest)
            recovered.update(part)
            for rho,k in part.items():
                sums[rho]+=2*k*theta(x,y,s)
                if s<=1:
                    ranks[rho]+=2*k
                mults+=1
        assert recovered==all_shapes
    c=min(degrees)-1
    w=c+1-len(degrees)
    for rho,m in all_shapes.items():
        difference=content(rho)-content(degrees)
        assert sums[rho]==m*difference
        assert 0<=difference<=sum(x*max(0,x-w) for x in rho)
        assert ranks[rho]*theta(c+2,c+1,1)<=sums[rho]
    print("Pieri traces",degrees,"types",len(all_shapes),"pair-type blocks",mults,
          "overlapping dimensions",sum(ranks[w]>v for w,v in all_shapes.items()),flush=True)


if __name__=="__main__":
    for d,n in [((4,3,2),3),((5,4,3,2),2),((4,3,2,1),3)]:
        matrices(d,n)
    for d,n in [((9,7,6,5),4),((13,12,10,9,8),4),((24,21,19,15),3)]:
        traces(d,n)
