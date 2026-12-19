"""Two equal top degrees. Check signs by interpolation and mixed terms by characters."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"polarized-quotient"))
from mixed import mixed, coefficient


def minor(a,b):
    return a[0]*b[1]-a[1]*b[0]


def value(a,b,c,i,j,w,t):
    det = minor(a,b)*c[2]+minor(b,c)*a[2]+minor(c,a)*b[2]
    return (a[0]**(i-w)*b[0]**(j-w)*minor(a,b)**(w-t)*det**t)


def shift(a,c,z):
    return tuple(x+z*y for x,y in zip(a,c))


def interpolate(vals,deg):
    # Evaluate at consecutive integers starting at zero. The kth
    # forward difference multiplies the polynomial binom(z,k).
    n=len(vals)-1
    scale=factorial(n)
    accum=0
    prod=[1]
    for k in range(n+1):
        if k>=deg:
            accum+=vals[0]*prod[deg]*(scale//factorial(k))
        prod=[p-k*q for p,q in zip([0]+prod,prod+[0])]
        vals=[b-a for a,b in zip(vals,vals[1:])]
    assert accum%scale==0
    return accum//scale


def signs():
    a,b,c=(2,1,3),(1,-2,1),(2,1,-1)
    stats=Counter()
    for j in range(5,18):
        for i in range(j+1,j+9):
            for w in range(2,j):
                for t in range(3):
                    vals=[value(shift(a,c,z),b,c,i,j,w,t)
                          +value(shift(b,c,z),a,c,i,j,w,t)
                          for z in range(i+1)]
                    coeff = interpolate(vals,i-j)
                    F=value(a,b,c,i,j,w,t)
                    assert F!=0
                    expected = comb(i-t,i-j)+(-1)**w*comb(i-w,i-j)
                    assert coeff==F*expected and expected>0
                    stats["checks"]+=1
                    stats["odd"]+=w%2
    # Outside the height bound the antisymmetry can annihilate the map.
    i,j,w,t=7,5,3,3
    vals=[value(shift(a,c,z),b,c,i,j,w,t)
          +value(shift(b,c,z),a,c,i,j,w,t) for z in range(i+1)]
    assert value(a,b,c,i,j,w,t)!=0 and interpolate(vals,i-j)==0
    print("polarizations",dict(stats),"zero control",(i,j,w,t),flush=True)


def edge(i,j):
    stats=Counter()
    for w in range(2,j):
        m=i+j-w
        for last in combinations_with_replacement(range(1,w+1),j-3):
            mu=(m,w)+last[::-1]
            if mu[2]<2:
                continue
            N=(i-1)*(j-1)
            if sum(mu)+m>N+j or sum(mu)+w>N+2:
                assert i==j+1 and w==j-1 and min(last)==w
                assert coefficient(j,i,mu)==0
                stats["exception"]+=1
            else:
                stats["H1 edge"]+=int(sum(mu)+m==N+j)
                stats["H2 edge"]+=int(sum(mu)+w==N+2)
                stats["beyond previous area"]+=int(sum(mu)+m>N+1)
            x,y=mixed(j,i,mu),mixed(i,j,mu)
            assert y>=x>=0, (i,j,mu,x,y)
            stats["labels"]+=1
            stats["positive input"]+=int(x>0)
            stats["strict"]+=int(y>x)
    print("sides",i,j,dict(sorted(stats.items())),flush=True)


if __name__=="__main__":
    signs()
    for i,j in ((6,5),(7,5),(8,5),(7,6)):
        edge(i,j)
