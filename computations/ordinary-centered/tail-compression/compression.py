"""Exact rank-one compression integral by the characteristic polynomial and Dirichlet moments."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations,permutations
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-flags'))
from check import pts,dim,branch,info
assert __debug__


def signs(n):
    for p in permutations(range(n)):
        yield p,(-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:])


def schur(x,g):
    n=len(g)
    det=sum(sign*prod(g[i]**(x[j]+n-1-j) for i,j in enumerate(p))
            for p,sign in signs(n))
    return Q(det,prod(a-b for i,a in enumerate(g) for b in g[i+1:]))


@cache
def compressed(g,gamma):
    # e_k(A) = sum p_i e_k(g^{-1} with i omitted).
    n=len(g)
    width=gamma[0]
    dual=[sum(h>=j for h in gamma) for j in range(1,width+1)]
    elementary=[[sum(prod(Q(1,g[j]) for j in t) for t in
                          combinations([j for j in range(n) if j!=i],k))
                  for i in range(n)] for k in range(n)]
    zeros=(0,)*n
    integral=0
    for p,sign in signs(width):
        current={zeros:1}
        for i,j in enumerate(p):
            h=dual[i]+j-i
            if not (0<=h<n):
                current={}
                break
            if h==0:
                continue
            new=Counter()
            for a,val in current.items():
                for m,c in enumerate(elementary[h]):
                    e=a[:m]+(a[m]+1,)+a[m+1:]
                    new[e]+=val*c
            current=new
        for e,val in current.items():
            integral+=sign*val*Q(factorial(n-1)*prod(factorial(h) for h in e),
                                  factorial(n-1+sum(e)))
    return integral


def test_compressions():
    tests=0
    for n in range(3,7):
        for size in range(4*n+1):
            for x in pts(size,4,n):
                L=x[0]
                gamma=tuple(L-q for q in reversed(x[1:]))
                for g in [tuple(range(1,n+1)),tuple((-1)**j*(2*j+3) for j in range(n))]:
                    assert schur(x,g)/dim(x)==prod(g)**L*compressed(g,gamma)/dim(gamma)
                    tests+=1
    print('Compression integrals by Dirichlet monomial averages:',tests)


def rectangles():
    tests=0
    for r in range(3,12):
        for k in range(1,r):
            x=(r,)*k+(0,)*(r-k)
            v=Q(2*k*r*(r-k),r*r-1)
            assert v==info(x)[3]
            prob=prod(Q(r-j,2*r-j) for j in range(1,k+1))
            data={sum(x)-sum(y):y for y in branch(x)}
            for m in range(r+1):
                y=data[m]
                assert prob==Q(dim(y),dim(x))
                size=k*r-m
                num=k*r*r-2*r*m+m*m-Q(size**2,r-1)
                num+=k*r*(r-1-k)-(r-2*k)*m
                assert num/(r*(r-2))==info(y)[3]
                if m<r: prob*=Q((k+m)*(r-m),(m+1)*(2*r-m-k-1))
                tests+=1
    print('Rectangular removal probabilities and child variances:',tests)


if __name__=='__main__':
    test_compressions()
    rectangles()

