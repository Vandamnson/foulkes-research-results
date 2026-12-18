"""Exact examples of the multipliers and the inequalities they induce."""
from itertools import permutations,combinations
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import mixed,mixed_weight
from packed import coefficient
from cycle import alpha
assert __debug__


def complementary(j):
    # Ordered Vandermonde columns, so both signs are exact integers.
    coords=(0,1,3,7,12,20)[:2*j]
    blocks=list(combinations(range(2*j),j))
    def vector(seq):
        def minor(I):
            return prod(seq[k]-seq[i] for i,k in combinations(I,2))
        return tuple(minor(I)*minor([k for k in range(2*j) if k not in I]) for I in blocks)
    x=vector(coords)
    norms=[sum(u*v for u,v in zip(x,vector(z))) for z in permutations(coords)]
    assert min(norms)>-norms[0] and max(norms)==norms[0]
    positive=[]
    for d in range(2,14):
        val=sum(t**d for t in norms)
        assert val>=0
        if val>0:
            positive.append(d)
            if j==3: assert coefficient(2*j,d)>0
    print('Nonzero symmetrizations at height',j,'and degrees',positive)


def rectangles():
    # Height in X, height in Y, site count, common deficit weight per row.
    for j,h,m,B in [(2,1,3,1),(3,1,4,2),(4,1,5,3),
                    (2,2,4,2),(2,3,5,3),(3,2,8,2),(3,3,6,1)]:
        A=(m+h*B)//j
        assert 0<B<m and A*j==m+h*B
        t=mixed(m,1,1,(A,)*j,(B,)*h)
        assert t>0
        print('Degree one, sites',m,'rectangles',(A,)*j,(B,)*h,'multiplicity',t)
        mixed_weight.cache_clear()


def products():
    trials=positive=strict=0
    for d,m,rho,nu in [(0,1,(0,0),(0,)),(1,3,(2,2),(1,)),
                       (1,4,(4,4),(2,2)),(2,2,(2,2),(0,)),
                       (3,4,(6,6),(0,))]:
        p=len(nu)
        n=p+2
        for k in range(4):
            for y in alpha(k,p):
                if y!=tuple(sorted(y,reverse=True)): continue
                for x in alpha(n*d+k,2):
                    if x[0]<x[1]: continue
                    X=tuple(a+b for a,b in zip(x,rho))
                    Y=tuple(a+b for a,b in zip(y,nu))
                    s=mixed(n,d,1,x,y)
                    t=mixed(n+m,d,1,X,Y)
                    assert 0<=s<=t,(d,m,x,y,s,t)
                    trials+=1
                    positive+=s>0
                    strict+=t>s
    print('Product checks:',trials,'positive initial values:',positive,'strict gains:',strict)


if __name__=='__main__':
    for j in (1,2,3): complementary(j)
    rectangles()
    products()

