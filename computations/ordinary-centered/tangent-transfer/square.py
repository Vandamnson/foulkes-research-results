"""A nonzero square kernel computed exactly in four letters."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'averaged-pairs'))
from flags import basis, reduce_column

if not __debug__:
    raise RuntimeError('Assertions required')


def unit_adjust(x,i,d):
    return x[:i]+(x[i]+d,)+x[i+1:]


def raises(m):
    v = Counter()
    for j,f in enumerate(m):
        for i in range(1,len(f)):
            if not f[i]:
                continue
            q = unit_adjust(unit_adjust(f,i,-1),i-1,1)
            v[i,tuple(sorted(m[:j]+(q,)+m[j+1:],reverse=True))] += f[i]
    return v


def highest(a,n,lam):
    bank = {}
    vectors = []
    for m in basis(a,n,lam):
        v = reduce_column(bank,raises(m),{m:1})
        if v:
            vectors.append(v)
    return len(bank)+len(vectors),vectors


@cache
def single(f):
    return tuple((i,x,unit_adjust(f,i,-1)) for i,x in enumerate(f) if x)


def extract(F):
    """One product of derivatives, symmetrizing the remaining slots."""
    out = Counter()
    for m,c in F.items():
        for choice in product(*(single(f) for f in m)):
            w = [0]*len(m[0])
            v = []
            k = c
            for i,x,g in choice:
                w[i] += 1
                k *= x
                v.append(g)
            out[tuple(w),tuple(sorted(v,reverse=True))] += k
    return {k:c for k,c in out.items() if c}


def split(F):
    """Repeat extraction, accumulating the unordered output monomials."""
    states = {():F}
    for _ in range(sum(next(iter(F))[0])):
        nxt = {}
        for t,P in states.items():
            for (w,m),c in extract(P).items():
                u = tuple(sorted(t+(w,),reverse=True))
                nxt.setdefault(u,Counter())[m] += c
        states = {}
        for u,P in nxt.items():
            z = {m:c for m,c in P.items() if c}
            if z:
                states[u] = z
    return {u:sum(P.values()) for u,P in states.items() if sum(P.values())}


def linear_combination(vs,b):
    x = Counter()
    for i,c in b.items():
        for m,n in vs[i].items():
            x[m] += c*n
    return {m:c for m,c in x.items() if c}


def example():
    lam = (14,7,2,2)
    size,vs = highest(5,5,lam)
    print("type",lam,"weight dimension",size,"highest",len(vs),flush=True)
    assert size==659 and len(vs)==4
    bank = {}
    kernel = []
    for i,v in enumerate(vs):
        assert not linear_combination([raises(m) for m in v],dict(enumerate(v.values())))
        y = split(v)
        b = reduce_column(bank,y,{i:1})
        if b:
            kernel.append(linear_combination(vs,b))
    print("canonical rank on highest vectors",len(bank),"kernel",len(kernel),flush=True)
    assert len(kernel)==1
    F, = kernel
    assert F and not split(F)
    raw = extract(F)
    A = {}
    for (w,m),c in raw.items():
        A.setdefault(w,{})[m] = c
    for P in A.values():
        assert not split(P)
    keep = [w for w in A if sum(w[1:])>=2]
    second = [w for w in keep if sum(w[1:])>2 or w[1]==0]
    assert len(keep)==24 and len(second)==21
    print("kernel monomial count",len(F),"coefficient directions",len(A),
          "after tangent removal",len(keep),"after enlarged removal",len(second))
    print("transverse degrees and direction counts",sorted(Counter(sum(w[1:]) for w in A).items()))
    print("each coefficient killed at (5,4)",len(A))


if __name__=='__main__':
    example()
