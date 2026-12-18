"""Stress test of the last-block allocation when the tail has quadratic size."""
from math import prod
from random import Random
assert __debug__


def main():
    rng=Random(321617)
    count=pieces=dense=full=ties=0
    for a in (180,366,731,1300):
        for r in range(3,10):
            for C in (1,2,4):
                delta=1/(2*r)
                K=9*C+5
                assert C/(r*K)<delta/4 and K*(r-2)>2*(r-1)
                for t in range(20):
                    b=rng.randrange(2*K*a+1,a*a)
                    s=a-r if t%3 else rng.randrange(1,a-r+1)
                    tail=sorted([rng.randrange(1,C*a+1) for _ in range(s)],reverse=True)
                    if t%5==0: tail=[C*a]*s
                    if t%5==1: tail=[C*a]+[a//2]*(s-1)
                    m=sum(tail)
                    area=a*b-m
                    gaps=[0]*(r-1)
                    if t%2:
                        for j in range(1,r):
                            gaps[j-1]=rng.randrange(area//(4*j*r)+1)
                    rem=area-sum(j*g for j,g in enumerate(gaps,1))
                    gaps[0]+=rem%r
                    top=[rem//r+sum(gaps[i:]) for i in range(r)]
                    assert sum(top)+m==a*b and top[-1]*2*r>=a*b
                    u=r*((K*a+r-1)//r)
                    k=b//u
                    N=[u]*(k-1)+[b-(k-1)*u]
                    assert min(N)>=K*a and max(N)<=(2*K+1)*a and sum(N)==b
                    gs=gaps.copy()
                    totals=[0]*r
                    for index,n in enumerate(N):
                        g=[r*((v*n)//(r*b)) for v in gaps] if index+1<k else gs.copy()
                        low=tail if index+1==k else []
                        z=n*a-sum(low)-sum(j*v for j,v in enumerate(g,1))
                        assert z%r==0 and z*4>=n*a and min(g)>=0
                        assert z//r>=max(low,default=0)
                        row=[z//r+sum(g[i:]) for i in range(r)]
                        assert sum(row+low)==n*a
                        gs=[i-j for i,j in zip(gs,g)]
                        totals=[i+j for i,j in zip(totals,row)]
                    assert totals==top and not any(gs)
                    assert N[-1]-r>=a
                    count+=1
                    pieces+=k
                    dense+=int(4*m>=a*a)
                    full+=int(s==a-r)
                    ties+=int(0 in gaps)
    print('Linear-tail splits:',count,'pieces:',pieces,'top ties:',ties)
    print('Tail at least a^2/4:',dense,'full height:',full)


if __name__=='__main__':
    main()

