"""Check the transfer image against the pair spectrum by integer matrices."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import sys

from traces import op, theta, linear_deps, apply
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"degree-shift"))
from transfer import split


def images(R,y,L):
    # Source positions, including the one to be split, all have degree R.
    # Orbit sums are symmetric even in the position marked afterwards.
    x=R-y+L
    assert max(x,y)<R-1 and x!=y and min(x,y)>L
    by=defaultdict(list)
    sharp=0
    for counts in combinations_with_replacement(range(R+1),L+1):
        out=Counter()
        for u in sorted(set(permutations(counts))):
            for b,f in split(R,u[0],y):
                for steps in product(*(split(R,k,1) for k in u[1:])):
                    m=f
                    rest=[]
                    for k,(j,z) in zip(u[1:],steps):
                        m*=z
                        rest.append((k-j,R-1-k+j))
                    k=u[0]-b+sum(j for j,_ in steps)
                    out[((k,x-k),(b,y-b),*rest)]+=m
        assert all(out[(v[0],v[1],*reversed(v[2:]))]==n for v,n in out.items())
        by[sum(counts)].append((counts,out))
        cur=out
        for s in range(L+1):
            if s==L:
                sharp+=bool(cur)
            nxt=apply(lambda v:op(v,0,1),cur)
            val=theta(x,y,s)
            cur={v:w for v in nxt.keys()|cur.keys()
                 if (w:=nxt.get(v,0)-val*cur.get(v,0))}
        assert not cur
    assert not any(list(linear_deps(cols)) for cols in by.values())
    assert sharp
    print("R,y,L",R,y,L,"x",x,"rank",sum(map(len,by.values())),
          "columns reaching second part L",sharp,flush=True)


if __name__=="__main__":
    for args in ((7,3,0),(8,4,1),(9,5,2),(10,5,2),(11,6,3)):
        images(*args)
