"""Exact contraction traces and full insertion ranks on small labelled graphs."""
from fractions import Fraction
from itertools import combinations,product
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'alternating-recovery'))
from operators import rank
assert __debug__


def edgespace(a,r):
    # [x,v]^(a-r) times one degree-r monomial in the first variable.
    d=a-r
    return [{(b+i,d-i):(-1)**i*comb(d,i) for i in range(d+1)}
            for b in range(r+1)]


def trace(a,r):
    d=a-r
    left=[Fraction() for _ in range(a+1)]
    right=[Fraction() for _ in range(d+1)]
    K=edgespace(a,r)
    for f in K:
        weights={(i,j):Fraction(c*c,comb(a,i)*comb(d,j)) for (i,j),c in f.items()}
        n=sum(weights.values())
        for (i,j),w in weights.items():
            left[i]+=w/n
            right[j]+=w/n
    # Supports for each basis member have no repeated row or column.
    assert left==[Fraction(r+1,a+1)]*(a+1)
    assert right==[Fraction(r+1,d+1)]*(d+1)


def graph(a,r,drop=None):
    # Positions 0,1 are exterior. Each of 2,3 can receive an incident edge.
    # At s=(1,0) remove powers divisible by the prescribed power of y.
    dims=[a+1,a+1,a-r[0]+1,a-r[1]+1]
    if drop is not None:
        dims=[dims[0]-drop-1,dims[1]-drop-1,dims[2]-1,dims[3]-1]
    K={(0,1):edgespace(a,0)}
    for u in (0,1):
        for v in (2,3):
            K[u,v]=edgespace(a,r[v-2])
    cols=[]
    for (u,v),basis in K.items():
        for f in basis:
            for j in product(*(range(1 if i in (u,v) else n) for i,n in enumerate(dims))):
                c={}
                for (x,y),z in f.items():
                    if x>=dims[u] or y>=dims[v]: continue
                    w=list(j)
                    w[u],w[v]=x,y
                    c[tuple(w)]=z
                cols.append(c)
    # Relations from the two perfect matchings are independent in the
    # direct sum of the edge domains when every edge map is injective.
    expected=2*(r[0]+1)*(r[1]+1)
    rk=rank(cols,10009)
    assert rk+expected==len(cols)
    print('a',a,'r',r,'removed block',drop,'dimensions',*dims,
          'columns',len(cols),'rank mod 10009',rk,'disjoint relations',expected,flush=True)


if __name__=='__main__':
    for a in (7,11,19,25,31,59):
        for r in range(min(a,12)+1):
            trace(a,r)
        print('a',a,'contraction traces r=0..',min(a,12),flush=True)
    for a,r,j in ((9,(1,1),None),(11,(1,1),1),(13,(2,1),1),
                  (19,(2,1),None),(19,(1,1),2),(19,(2,1),1)):
        graph(a,r,j)
