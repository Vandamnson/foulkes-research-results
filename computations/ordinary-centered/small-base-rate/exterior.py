"""Exact exterior-power test at r=3, q=c=1. Integer fields pack the x weights."""
from itertools import permutations
from math import comb,exp
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import mixed
assert __debug__


def exterior(n,d,L):
    h=L+2
    sites=comb(d+2,2)
    assert 2*n<=sites
    bits=comb(sites,n).bit_length()
    mask=(1<<((h+1)*bits))-1
    grid=[[0]*(h+1) for _ in range(n+1)]
    grid[0][0]=1
    for y in range(d+1):
        for x in range(d-y+1):
            shift=x*bits
            for j in range(n,0,-1):
                old,new=grid[j-1],grid[j]
                for i in range(y,min(h,y+(j-1)*d)+1):
                    new[i]+=(old[i-y]<<shift)&mask
    def extract(k):
        assert 2*L<=k*d<=3*L
        total=0
        for p in permutations(range(3)):
            sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            term=(grid[k][L-1+p[1]]>>((L+p[0])*bits))&((1<<bits)-1)
            total+=sign*term
        assert total>=0
        return total
    return extract


def trial(a):
    L=a*a//3
    s=exterior(a,a,L)(a)
    target=exterior(a+1,a-1,L)
    t=target(a)-target(a+1)
    assert 0<=s<=t
    if a<=9:
        assert s==mixed(a,a,-1,(L,)*3,())
        assert t==mixed(a+1,a-1,-1,(L,)*3,(1,))
    if s:
        print('%3d   %3d   %3d    %12.8f   %12.8f'%(
              a,len(str(s)),len(str(t)),t/s,exp(2)*(t/s)/comb(a+1,2)),flush=True)
    else:
        print('a',a,'source 0 target',t)


if __name__=='__main__':
    print('a  digits S,T      T/S          ratio to prediction')
    for a in range(6,25,3): trial(a)
    print('Mixed cross-checks: 4')

