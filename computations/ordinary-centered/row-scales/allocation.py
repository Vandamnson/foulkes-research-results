"""Stress the difference allocation with very small bottom rows."""
from math import prod
from fractions import Fraction as Q
from random import Random
assert __debug__


def allocate(a,b,x,K):
    r=len(x)
    g=[p-q for p,q in zip(x,x[1:]+[0])]
    j=g.index(max(g))+1
    assert g[j-1]*r*r>=a*b
    u=j*((K*a+j-1)//j)
    k=b//u
    N=[u]*(k-1)+[b-(k-1)*u]
    assert sum(N)==b and min(N)>=K*a and max(N)<=(2*K+1)*a
    pieces=[]
    rem=g.copy()
    bound=Q((r**3+r*r)*k,K*a)
    for l,n in enumerate(N):
        h=[j*((n*t)//(b*j)) for t in g] if l+1<k else rem.copy()
        h[j-1]=0
        area=n*a-sum((i+1)*z for i,z in enumerate(h))
        assert area%j==0
        h[j-1]=area//j
        assert min(h)>=0
        rem=[v-w for v,w in zip(rem,h)]
        y=[sum(h[i:]) for i in range(r)]
        assert sum(y)==a*n
        assert all(abs(Q(p,n)-Q(q,b))<=bound for p,q in zip(y,x))
        assert prod(1+Q(p,n) for p in y[1:])*(1+bound)**(r-1)>=prod(1+Q(q,b) for q in x[1:])
        pieces.append(y)
    assert not any(rem) and [sum(u) for u in zip(*pieces)]==x
    return j,k


def run():
    gen=Random(74981)
    count=tiny=pieces=first=mid=0
    K=17
    for a in (75,120,243,550,900):
        for r in range(3,11):
            for it in range(45):
                b=gen.randrange(2*K*a+1,a*a)
                gap=[0]*r
                N=a*b
                for _ in range(3):
                    i=gen.randrange(r)
                    l=gen.randrange(N//(i+1)+1)
                    gap[i]+=l
                    N-=l*(i+1)
                gap[0]+=N
                x=[sum(gap[i:]) for i in range(r)]
                j,k=allocate(a,b,x,K)
                first+=int(j==1)
                mid+=int(1<j<r)
                tiny+=int(x[-1]<a)
                count+=1
                pieces+=k
    print('Gap allocation:',count,'labels and',pieces,'pieces,',tiny,'tiny or zero last parts')
    print('Position of largest difference:',first,'first,',mid,'intermediate,',count-first-mid,'last')


if __name__=='__main__':
    run()

