"""Finite rank and cap comparisons for Exact.md using two character methods."""
from collections import Counter
from itertools import product, permutations
from pathlib import Path
from sys import path

from batches import cache, multiplicity, parts, series

path.insert(0,str(Path(__file__).resolve().parents[1]/"logarithmic-barrier"))
from tails import terms
from example import rectangle, times_1_minus, divide_1_minus

LIMIT = 44


def product_series(a,b):
    c = [0]*(LIMIT+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:LIMIT+1-i]):
                c[i+j]+=x*y
    return c


@cache
def power(d,w):
    return rectangle(d,w,LIMIT)


@cache
def schur(shape,w):
    # Finite alphabet 1,z,...,z^w, including all required terms for w=LIMIT.
    ans=[0]*(LIMIT+1)
    for pi in permutations(range(len(shape))):
        a=[1]+[0]*LIMIT
        for i,u in enumerate(pi):
            k=shape[i]-i+u
            if k<0: break
            if k: a=product_series(a,power(k,w))
        else:
            sign=(-1)**sum(v>u for i,u in enumerate(pi) for v in pi[:i])
            ans=[x+sign*y for x,y in zip(ans,a)]
    assert min(ans)>=0
    return ans


@cache
def marked(m,nu):
    # Centered invariants in all scalar degrees through LIMIT.
    out=[0]*(LIMIT+1)
    for r,pr,shift,sg in terms(nu,0):
        x=power(m-r,LIMIT)[:]
        for d,count in pr:
            for j in range(1,count+1):
                divide_1_minus(x,j)
        times_1_minus(x,1)
        for i,v in enumerate(x):
            out[i]+=sg*v
    assert min(out)>=0
    return out


@cache
def prefix(m,d,k):
    return rectangle(m,d,k)


@cache
def capped(m,d,B,nu):
    assert m*d>=2*B+sum(nu) and m>sum(nu)
    ans=0
    for r,pr,shift,sg in terms(nu,1):
        k=B+shift-r
        x=prefix(m-r,d,k)[:]
        for j,count in pr:
            for v in range(1,count+1):
                times_1_minus(x,d-j+v)
                divide_1_minus(x,v)
        ans+=sg*(x[k]-x[k-1])
    assert ans>=0
    return ans


@cache
def profiles(nu):
    ans=[]
    for occ in parts(sum(nu)):
        counts=sorted(Counter(occ).items())
        for labels in product(*(parts(t) for j,t in counts)):
            groups=tuple((j,w) for (j,t),w in zip(counts,labels))
            c=multiplicity(series(groups),nu)
            if c: ans.append((len(occ),dict(groups),c))
    return ans


def scalar(m,e,groups,w):
    a=schur((m-e,)+groups.get(1,()),w)[:]
    for j,shape in groups.items():
        if j!=1: a=product_series(a,schur(shape,w))
    return a


def aggregate(m,K,nu,r):
    # Scalar character in each induced profile, plus the ideal costs.
    full=[0]*(K+1)
    charge=0
    for e,groups,c in profiles(nu):
        a=scalar(m,e,groups,LIMIT)
        for k in range(K+1):
            t=a[k]-(a[k-1] if k else 0)
            full[k]+=c*t
            u=K-k
            if u+e>=r:
                assert 2*k<=m*(u+e)
                b=scalar(m,e,groups,u+e)
                t-=b[k]-(b[k-1] if k else 0)
            assert t>=0
            charge+=c*t
    assert full==marked(m,nu)[:K+1]
    return charge


def check(E,K,nu):
    q=nu[0]
    N=E+q
    a=N+1
    n=a+1
    B=n+K
    r=(2*K+E-1)//E+2
    C=E-r
    F=C-r+2
    assert K-E>=2 and 2*r<=F and C>=sum(nu)
    assert 2*K+r<=(N+1)*(r-1)
    assert all(e+K//max(e,r)<=E+1 for e in range(1,C+1))
    actual=capped(n,a,B,nu)-capped(a,a,B,nu)-marked(N,nu)[K]
    lower=sum(marked(N,nu)[:K])-aggregate(N+1,K,nu,r)
    assert actual>=lower
    lost=0
    for u in range(K+1):
        d=n+u
        def loss(m):
            return marked(m,nu)[K-u]-capped(m+1,d,B,nu)+capped(m+1,d-1,B,nu)
        x,y=loss(N),loss(N+1)
        assert 0<=x<=y
        lost+=int(x>0)
    return actual,lower,lost


if __name__=="__main__":
    assert __debug__
    print("E K partitions cap_pairs nonzero_smaller_losses min_slack sum_slack")
    for E,K in [(18,20),(18,26),(24,29),(24,36),(32,43)]:
        tab=[check(E,K,nu) for j in range(2,6) for nu in parts(j) if nu[0]>=2]
        dif=[x-y for x,y,v in tab]
        print(E,K,len(tab),len(tab)*(K+1),sum(v for x,y,v in tab),
              min(dif),sum(dif),flush=True)
