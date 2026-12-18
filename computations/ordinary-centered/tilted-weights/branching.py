"""Exact branching atom and collision counts for the dimension law."""
from math import prod,comb
from fractions import Fraction as Q
from itertools import product
from functools import cache
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'linear-tails'))
from moments import contents,part
assert __debug__


@cache
def dim(shape,n):
    p=shape+(0,)*(n-len(shape))
    den=prod(j-i for j in range(n) for i in range(j))
    ans,rem=divmod(prod(p[i]-p[j]+j-i for j in range(n) for i in range(j)),den)
    assert rem==0
    return ans


@cache
def branches(shape,n):
    p=shape+(0,)*(n-len(shape))
    return tuple(tuple(i for i in v if i) for v in
                 product(*(range(y,x+1) for x,y in zip(p,p[1:]))))


@cache
def repeated(shape,n,k,t):
    if t==0: return dim(shape,n)
    return sum(repeated(z,n-1,k,t-1) for z in branches(shape,n)
               if sum(z)+k==sum(shape))


def checks():
    count=counts=pos=0
    for n in (3,4,5,6):
        for m in range(1,9):
            for shape in part(m,m):
                if len(shape)>n: continue
                w=contents(shape,n)
                d=dim(shape,n)
                assert sum(w.values())==d==sum(dim(z,n-1) for z in branches(shape,n))
                count+=1
                for t in range(1,min(4,n)):
                    for k in range(1+shape[0]):
                        old=sum(v*comb(x.count(k),t) for x,v in w.items())
                        new=comb(n,t)*repeated(shape,n,k,t)
                        assert new==old
                        counts+=1
                        pos+=int(bool(old))
    print('Shapes:',count,'factorial moments of repeated letters:',counts,'positive:',pos)


def trial(n):
    # Two tied longest parts. In this example the first large gap is at j=2.
    L=round(n**1.5)
    shape=(L,L)
    denom=dim(shape,n)
    atoms=[Q(dim((L,L-k),n-1),denom) for k in range(L+1)]
    assert sum(atoms)==1
    peak=max(atoms)
    return L,atoms.index(peak),float(peak),float(peak)*n**.5


if __name__=='__main__':
    checks()
    print('Two tied leading rows of length round(n^1.5), ordinary rank n')
    print(' n   length   mode    largest atom   times sqrt(n)')
    for n in (9,16,25,36,49):
        print('%2d   %5d   %4d   %12.8f   %12.8f'%(n,*trial(n)))
