"""Exact two-letter matrices for polarization and several common-receiver transfers."""
from collections import Counter, defaultdict
from itertools import product, permutations
from math import comb
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"polarized-quotient"))
from singleton import linear_deps


def split(n,k,s):
    """Terms with s letters transferred from a degree n monomial, k red."""
    for j in range(max(0,s-(n-k)),min(k,s)+1):
        yield j,comb(k,j)*comb(n-k,s-j)


def check(R,y,degrees,g,expected=True):
    # All degrees are shifted by g. Basis vectors are orbit sums for
    # permutations of the positions having identical starting degree.
    x=R-y+g*len(degrees)
    assert (min(degrees)-g>=x)==expected
    groups = [p for p in permutations(range(len(degrees)))
              if tuple(degrees[j] for j in p)==degrees]
    domains=defaultdict(list)
    for u in product(*(range(v+1) for v in degrees)):
        orbit=tuple(sorted({tuple(u[j] for j in p) for p in groups}))
        if u!=orbit[0]:
            continue
        for v in range(R+1):
            out=Counter()
            for w in orbit:
                for b,f in split(R,v,y):
                    # b letters in the second new factor. The first holds v-b.
                    for steps in product(*(split(n,k,g) for n,k in zip(degrees,w))):
                        weight=f
                        for _,coeff in steps:
                            weight*=coeff
                        result=tuple(k-j for k,(j,_) in zip(w,steps))
                        out[b,v-b+sum(j for j,_ in steps),result]+=weight
            for (b,k,u1),value in out.items():
                assert k<=x and all(out[b,k,tuple(u1[j] for j in p)]==value for p in groups)
            domains[sum(u)+v].append(((v,u),out))
    size=sum(map(len,domains.values()))
    kernel=sum(1 for columns in domains.values() for _ in linear_deps(columns))
    if expected:
        assert kernel==0
    else:
        assert kernel>0
    print("R,y",R,y,"input",degrees,"shift",g,"receiver",x,
          "dimension",size,"rank",size-kernel,flush=True)


if __name__=="__main__":
    for args in [(5,2,(6,6),1),(6,4,(8,8),2),(4,3,(6,6,6),1),
                 (5,3,(7,8,8),1),(3,3,(6,6),2),(7,5,(9,10),2)]:
        check(*args)
    # Outside the hypotheses, the receptor can be too large.
    check(5,0,(3,3),1,False)
