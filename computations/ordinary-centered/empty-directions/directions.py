"""Gram matrices, the skew action at even degrees, and exterior injection."""
from itertools import combinations
from math import comb
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'alternating-recovery'))
from operators import rank,parity,clean
assert __debug__


def gram(a,e):
    # Distinct binary directions (1,t) for t=0,...,e-1.
    return [{t:(t-s)**a for t in range(e)} for s in range(e)]


def matrices():
    n=0
    for a in range(3,18):
        for e in range(2,a+2):
            M=gram(a,e)
            r=rank(M)
            if a%2 and e%2:
                assert r==e-1
            else:
                assert r==e
            if a%2==0 and e%2:
                k=e//2
                assert sum((-1)**i*comb(a,i) for i in range(k,a-k+1))==2*(-1)**k*comb(a-1,k-1)
            n+=1
    print('Gram ranks over Q, degrees 3..17, sizes 2 through a+1:',n)


def even(a,e):
    M=gram(a,e)
    assert a%2==0 and rank(M)==e
    records=[]
    for r in range(e+1):
        cols=[]
        for I in combinations(range(e),r):
            col=Counter()
            for j in range(e):
                for k,b in enumerate(I):
                    T=(j,)+I[:k]+I[k+1:]
                    if len(set(T))==r:
                        col[j,tuple(sorted(T))]+=parity(T)*(-1)**k*M[j][b]
            cols.append(clean(col))
        rk=rank(cols)
        assert rk==len(cols)-int(r in (0,e))
        records.append(rk)
    print('even a',a,'directions',e,'stacked ranks by degree',*records)


def odd(h):
    e=2*((h+3)//2)
    n=2*h+4
    cols=[]
    for I in combinations(range(n),h-1):
        if min(I,default=n)>=e:continue
        col=Counter()
        for k in range(0,n,2):
            T=(k,k+1)+I
            if len(set(T))==h+1 and sum(x<e for x in T)>=3:
                col[tuple(sorted(T))]+=parity(T)
        cols.append(clean(col))
    rk=rank(cols,10009)
    assert rk==len(cols)
    print('exterior degree h',h,'directions',e,'positive part',len(cols),
          'rank at three or more directions modulo 10009',rk)


if __name__=='__main__':
    matrices()
    for a,e in [(4,3),(6,4),(8,5),(10,6),(12,7),(14,8)]:
        even(a,e)
    for h in range(2,8):odd(h)
