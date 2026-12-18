"""Exact skew determinant checks, followed by a fixed-alphabet error diagnostic."""
from fractions import Fraction as Q
from math import prod,comb
from itertools import product
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'rectangular-labels'))
from normalization import det
assert __debug__


def parts(s,k):
    return [v for v in product(range(k+1),repeat=s) if v==tuple(sorted(v,reverse=True))]


@cache
def pattern(x,y,N):
    # s_{x/y}(1^N) counts chains with N horizontal strips.
    if N==0: return int(x==y)
    L=tuple(max(p,t) for p,t in zip(x[1:]+(0,),y))
    return sum(pattern(w,y,N-1) for w in product(*(range(i,j+1) for i,j in zip(L,x))))


def skew(x,y,N):
    def h(k):
        return comb(k+N-1,k) if k>=0 else 0
    return det([[h(a-i-b+j) for j,b in enumerate(y)] for i,a in enumerate(x)])


def ratio(x,y,N):
    B=[b+len(x)-i-1 for i,b in enumerate(x)]
    def row_val(t,k):
        if t<k: return Q()
        return prod(Q(t-j,N+t-1-j) for j in range(k))
    def D(y):
        return det([[row_val(t,b+len(x)-i-1) for i,b in enumerate(y)] for t in B])
    return D(y)/D((0,)*len(x))


def evaluate(x,y,N):
    z=[Q(t,N+t) for i,b in enumerate(x) for t in [b+len(x)-i-1]]
    num=det([[v**(b+len(y)-i-1) for i,b in enumerate(y)] for v in z])
    return num/prod(v-w for i,v in enumerate(z) for w in z[i+1:])


def main():
    trials=tied=0
    for s in (1,2,3):
        for N in (3,4,5):
            for x in parts(s,3):
                base=skew(x,(0,)*s,N)
                assert base==pattern(x,(0,)*s,N)
                for y in parts(s,3):
                    z=skew(x,y,N)
                    assert z==pattern(x,y,N)
                    assert z/base==ratio(x,y,N)
                    trials+=1
                    tied+=int(len(set(x))<s)
    print('Ratio checks by horizontal strips:',trials,'including',tied,'with ties')
    print('     N    max abs error   max N times error')
    for N in (20,50,100,200,500,1000,5000,10000):
        err=Q()
        for x in [(N,)*3,(N,N,0),(N,N//2,N//3),(1,1,1),(N-2,N-3,N-4)]:
            for y in parts(3,3):
                err=max(err,abs(ratio(x,y,N)-evaluate(x,y,N)))
        print('%6d   %14.9f   %14.9f'%(N,float(err),float(N*err)))


if __name__=='__main__':
    main()

