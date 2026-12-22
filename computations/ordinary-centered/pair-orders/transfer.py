"""Exact polynomial checks at full height. Use changes of basis to test cancellations."""
from collections import Counter,defaultdict
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here.parent/t) for t in ('tangent-transfer','averaged-pairs')]
from square import highest,extract,linear_combination
from flags import reduce_column
sys.path.insert(0,str(here))
from profiles import pieces
from strips import feasible,schur
assert __debug__

def jet(S,k):
    out=Counter()
    for m,c in S.items():
        for i,a in enumerate(m):
            for j,b in enumerate(m):
                if i==j:continue
                rest=tuple(x for l,x in enumerate(m) if l!=i and l!=j)
                for w,z in pieces(a,k):
                    v=tuple(x+y-t for x,y,t in zip(a,b,w))
                    out[(w,v,rest)]+=z*c
    return {i:c for i,c in out.items() if c}

def rank(vectors):
    bank={}
    for v in vectors:reduce_column(bank,v)
    return len(bank)

def kernel(vs,im):
    bank={}
    out=[]
    for i,y in enumerate(im):
        b=reduce_column(bank,y,{i:1})
        if b is not None:out.append(linear_combination(vs,b))
    assert len(out)+len(bank)==len(vs)
    return out

def after(S,k):
    by=defaultdict(dict)
    for (u,m),z in extract(S).items():by[u][m]=z
    return {(u,w):c for u,Q in by.items() for w,c in jet(Q,k).items()}

def test(a,b):
    c=Counter()
    all_shapes=schur(b,a,{(0,)*a:1})
    for lam,m in sorted(all_shapes.items()):
        if not m or not lam[-1]:continue
        _,vs=highest(a,b,lam)
        assert len(vs)==m
        c['types']+=1
        c['multiplicity']+=m
        assert rank([{w:t for w,t in extract(S).items() if w[0][-1]} for S in vs])==m
        if lam[-1]==1:c['last one']+=m
        for r in range(0,b+1,2):
            if not vs:break
            images=[jet(S,r) for S in vs]
            smaller=kernel(vs,images)
            mult=len(vs)-len(smaller)
            if mult:
                assert r>=2 and feasible(lam,r)
                c['order '+str(r)]+=mult
                assert rank([after(S,r-2) for S in vs])==mult
                assert all(not after(S,r-2) for S in smaller)
                if r>2:assert all(not after(S,r-4) for S in vs)
            vs=smaller
        assert not vs
    print((a,b),dict(sorted(c.items())),flush=True)
if __name__=='__main__':
    for a,b in [(3,i) for i in range(3,9)]+[(4,4),(4,5)]:
        test(a,b)
