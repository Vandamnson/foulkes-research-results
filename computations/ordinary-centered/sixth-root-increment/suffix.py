"""Test the sorted suffix estimate in the two-degree comparison."""
from itertools import accumulate, product
from random import Random

rng=Random(20261231)

def ceiling(a,b):
    return -(-a//b)

def case(m, extra, j, large, scale):
    h=m+extra
    v=scale*h*h
    high=[v]
    high+=[rng.randrange(v+1) if j==0 else (v if j==1 else h) for _ in range(extra-1)]
    y=high+[rng.randrange(h+1) for _ in range(m)]
    Y=sum(y)
    lo=ceiling(50*h*(Y-v)+3*(h-1)*v,50*h*(h-1))
    hi=(Y-1)//h
    assert 50*h*(hi-lo+1)>= 46*v
    lim=21*m//10-h
    cases=0
    for p in (lo,hi,rng.randint(lo,hi)):
        pp=Y-(h-1)*p
        assert p*h<Y<pp*h
        assert 50*h*p>=3*v and 50*h*(v-pp)>=3*(h-1)*v
        for c in (0,lim//2,lim):
            count=c if large else rng.randint(0,c)
            other=[p]*count+[pp]*(c-count)
            a=sorted(y+other,reverse=True)
            b=[pp]*(c-count+1)+[p]*(h-1+count)
            n=len(a)
            assert n==len(b) and a[0]==v
            pref=list(accumulate(x-z for x,z in zip(a,b)))
            assert pref[-1]==0
            for i,x in enumerate(pref[:-1],1):
                assert 20*h*x>=min(m,n-i)*v
                assert 50*h*x >= (n-i)*v
            cases+=1
    return cases

if __name__=="__main__":
    total=sum(case(*data) for data in product((3000,7000),(2,3),range(3),(True,False),(1000,1501)))
    print("scaled profiles",total)
    full=sum(case(100000,extra,1,False,1000) for extra in (2,100))
    print("profiles at m = 100000",full)
