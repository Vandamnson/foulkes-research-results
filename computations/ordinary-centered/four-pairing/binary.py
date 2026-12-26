"""Weights of the reduced binary spin and the eight generators of row determinants."""
from collections import Counter
from itertools import combinations_with_replacement as words
from math import comb


def sym(weights,m):
    a=[Counter({0:1})]+[Counter() for _ in range(m)]
    for w in weights:
        for i in range(1,m+1):
            for v,c in a[i-1].items():
                a[i][v+w]+=c
    for i,row in enumerate(a):
        assert sum(row.values())==comb(i+len(weights)-1,i)
    return a


def avoidance(m):
    count=0
    for x,y in words(range(m),2):
        if x==y:
            continue
        hist=Counter((u+sum(v))%m for u in (x,y) for v in words((x,y),3))
        assert 8-max(hist.values())>=3
        count+=1
    return count


if __name__=="__main__":
    n=80
    cubic=sym([3,1,-1,-3],n)
    for q,hist in enumerate(cubic):
        u=q+2*(q%2)
        assert hist[u]-hist[u+2]>=1
        for z in range(n+1):
            eps=abs(z-u)
            assert (z+3*q-eps)%2==0 and z+3*q>=eps
            assert hist[eps-z]-hist[eps+z+2]>=1
    print("binary restrictions",len(cubic)**2)
    P=sym([i+j for i in (-1,1) for j in (-3,-1,1,3)],n)
    for i in (2,4,8,16,32,64,80):
        print("degree",i,"central multiplicity",P[i][0]-P[i][2])
    print("nonscalar finite spectra",sum(avoidance(m) for m in range(2,25)))
