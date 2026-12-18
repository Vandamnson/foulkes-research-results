"""Exact tests of projected weights and the disjoint-pair argument.
Compute weights on interlacing chains and an independent two-pair trace.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod
from check import dim,branch,info,pts

assert __debug__


def balanced(N,j):
    s,t=divmod(N,j)
    return (s+1,)*t+(s,)*(j-t)


@cache
def mult(x,t):
    if len(x)==1:
        return int(x==t)
    assert len(x)==len(t)
    return sum(mult(y,t[:-1]) for y in branch(x) if sum(y)==sum(x)-t[-1])


def pair(x,t):
    assert len(x)==len(t)==2 and sum(x)==sum(t)
    return Q((x[0]-x[1])*(x[0]-x[1]+2)-(t[0]-t[1])**2,4)


@cache
def extensions(x,u):
    # Weight outside the first m positions is fixed to u.
    if not u:
        return {x:1}
    h=Counter()
    for y in branch(x):
        if sum(y)==sum(x)-u[-1]:
            for z,p in extensions(y,u[:-1]).items():
                h[z]+=p
    return h


def traces(x,t):
    # Traces of A_12 and A_12 A_34. Fix the first two-row label.
    # The 3-4 string decomposition is obtained by differencing weights.
    m0=m1=m2=0
    for z,sz in extensions(x,t[4:]).items():
        for y,sy in extensions(z,t[2:4]).items():
            if not mult(y,t[:2]):
                continue
            p=pair(y,t[:2])
            m0+=sz*sy
            m1+=sz*sy*p
            a,b=sorted(t[2:4],reverse=True)
            below=sy
            for k in range(b+1):
                above=extensions(z,(a+k+1,b-k-1)).get(y,0) if k<b else 0
                assert above<=below
                m2+=sz*(below-above)*p*pair((a+k,b-k),t[2:4])
                below=above
    assert m0==mult(x,t)
    return m0,m1,m2


def fkg():
    tests=0
    for n in range(3,8):
        for size in range(15):
            for x in pts(size,size,n):
                for y in branch(x):
                    for i,j in combinations(range(n-1),2):
                        if y[i]==x[i] or y[j]==x[j]:
                            continue
                        def shift(a,b):
                            return tuple(r+int(t==i)*a+int(t==j)*b for t,r in enumerate(y))
                        assert dim(y)*dim(shift(1,1))>=dim(shift(1,0))*dim(shift(0,1))
                        tests+=1
    print('Positive association lattice tests:',tests)


def blocks():
    count=checks=0
    distinct=0
    for j in range(4,8):
        for N in range(1,19):
            t=balanced(N,j)
            d=Q(N,j)
            for x in pts(N,N,j):
                count+=1
                dimz=mult(x,t)
                nextdim=mult(x+(0,),balanced(N,j+1))
                assert dimz>0 and nextdim>=dimz
                xi=((j*j-1)*info(x)[3]-sum((c-d)**2 for c in t))/(j*(j-1))
                seen=Counter()
                for I in combinations(range(j),4):
                    ix=set(I)
                    fixed=tuple(c for k,c in enumerate(t) if k not in ix)
                    local=tuple(t[k] for k in I)
                    seen[local,fixed]+=1
                ytot=Q()
                weights=0
                for (local,fixed),freq in seen.items():
                    distinct+=1
                    old=new=0
                    energy=Q()
                    subs=extensions(x,fixed)
                    for mu,p in subs.items():
                        m=mult(mu,local)
                        old+=p*m
                        new+=p*mult(mu+(0,),balanced(sum(local),5))
                        mean,L,R,v=info(mu)
                        energy+=p*m*(15*v-sum((c-mean)**2 for c in local))/12
                        checks+=1
                    assert old==dimz and old<=new<=nextdim
                    ytot+=freq*energy
                    weights+=freq
                assert ytot==xi*dimz*weights
    print('Local enlargement:',count,'labels,',distinct,'types of subset,',checks,'subgroup labels')


def pair_traces():
    rows=0
    upper=lower=0
    for j in range(4,8):
        for d in range(1,4):
            t=(d,)*j
            for x in pts(j*d,j*d,j):
                r,p,q=traces(x,t)
                xi=Q(j+1,j)*info(x)[3]
                assert p==r*xi
                assert q>=0 and q*prod(range(j-3,j+1))<=r*(xi*j*(j-1))**2
                assert q*prod(range(j-3,j+1))>=r*xi*j*(j-1)*(xi*j*(j-1)-4*j*(d+2)**2)
                rows+=1
                upper+=q>0
                lower+=p>0
    print('Disjoint traces:',rows,'labels,',lower,'nonzero first moments,',upper,'nonzero pair products')


if __name__=='__main__':
    fkg()
    blocks()
    pair_traces()

