"""Exact check on finite differences for one two and any number of ones.
Run with Python 3.10+, assertions enabled, no external package needed.
"""
from collections import Counter
from functools import cache
from itertools import product

assert __debug__


def plus(a,b,sign=1):
    v=[0]*max(len(a),len(b))
    for i,k in enumerate(a):
        v[i]=k
    for i,k in enumerate(b):
        v[i]+=sign*k
    while v and not v[-1]:
        v.pop()
    return tuple(v)


def times(*args):
    p=(1,)
    for r in args:
        if not r:
            return ()
        q=[0]*(len(p)+len(r)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(r):
                q[i+j]+=x*y
        p=tuple(q)
    return p


def shift(p,r):
    assert r>=0
    return (0,)*r+p if p else ()


@cache
def G(a,b):
    if min(a,b)<0:
        return ()
    if a>b:
        return G(b,a)
    if a==0:
        return (1,)
    return plus(G(a,b-1),shift(G(a-1,b),b))


def at(p,i):
    return p[i] if 0<=i<len(p) else 0


def positive_difference(p,B):
    return at(p,B)-at(p,B-1)


def legal(a,b,k,B):
    return 2*B+k+1<=a*b


@cache
def weights(a,b,k):
    # Direct factorial division by [a][b], low powers first
    assert 1 <= k and 1<=a<=b
    if a==b or a<=k:
        return ()
    u=a-k-1
    v=b-k-1
    w=k-1
    top=times((1,)*(b-a),G(u,v),G(u+v,w),(1,)*(u+v+w+1),(1,)*(u+v+w+2))
    bottom=times((1,)*a,(1,)*b)

    quotient=[]
    residual=list(top)
    for j,x in enumerate(residual):
        if j>len(top)-len(bottom):
            assert x==0
        else:
            quotient.append(x)
            for i,y in enumerate(bottom):
                residual[i+j]-=x*y
    assert quotient==quotient[::-1]
    return shift(tuple(quotient),a+k*(k-1)//2)


def regular(a,b,k,B):
    if not legal(a,b,k,B):
        return 0
    return positive_difference(weights(a,b,k),B)


def first(a,b,k):
    L=a-k-1
    pref=G(k-1,b-k-1)
    gain=times((1,)*(b-a-1),G(L,b-1))
    return shift(times(pref,plus(G(L,b),shift(gain,L+1))),b-1+k*(k-1)//2)


def mixed(a,b,k):
    return shift(times((1,)*(b-a),G(k-1,b-k-1),G(a-k-1,b-2)),
                 2*a+b-2*k-3+k*(k-1)//2)


def verify(maxside):
    count=Counter()
    for b in range(3,maxside+1):
        for a in range(2,b):
            for k in range(1,a):
                w=weights(a,b,k)
                f=first(a,b,k)
                assert f==plus(w,weights(a,b-1,k),-1),(a,b,k)
                F=first(a-1,b,k) if a>k+1 else ()
                z=mixed(a,b,k)
                assert z==plus(f,F,-1),(a,b,k)
                count['polynomial pairs']+=1
                for B in range(2,(a*b-k-1)//2+1):
                    x=regular(a,b,k,B)
                    u=regular(a,b-1,k,B)
                    y=regular(a-1,b,k,B)
                    v=regular(a-1,b-1,k,B)
                    assert x>=0 and x-u>=0 and x-u-y+v>=0,(a,b,k,B)

                    assert positive_difference(f,B)>=0 and positive_difference(z,B)>=0
                    if legal(a-1,b-1,k,B):
                        key='all legal'
                    elif legal(a-1,b,k,B):
                        key='smallest illegal'
                    elif legal(a,b-1,k,B):
                        key='one predecessor legal'
                    else:
                        key='neither predecessor legal'
                    count[key]+=1
                    count['strict gains']+=(x-u-y+v>0)
    print('factorizations and signs up to b =',maxside,dict(count),flush=True)


def ordered(items):
    return tuple(sorted((j for j in items if j),reverse=True))


@cache
def wt(tail,cap):
    # Weight count by number of occupied slots. Logarithmic derivative of
    # product (1-z x^u)^(-1) over u of degrees from 1 through cap.
    if not tail:
        return (1,)
    d=sum(tail)
    counts=[0]*(d+1)
    for j in range(1,tail[0]+1):
        for u in product(*(range(a//j+1) for a in tail)):
            if 1<=sum(u)<=cap:
                rem=ordered(a-j*b for a,b in zip(tail,u))
                for r,v in enumerate(wt(rem,cap)):
                    counts[r+j]+=v
    for i in range(1,d+1):
        assert counts[i]%i==0
        counts[i]//=i
    return tuple(counts)


@cache
def determinant(mu):
    # Weyl numerator including the first, homogenizing letter.
    if not mu:
        return (((),1),)
    ans=Counter()
    def rec(i,jleft,weight,sign):
        if not i:
            ans[ordered(weight)]+=sign
            return
        for p,j in enumerate(jleft):
            d=mu[i-1]+j-i
            if d>=0:
                rec(i-1,jleft[:p]+jleft[p+1:],weight+(d,),sign*(-1)**(i-p))
    rec(len(mu),tuple(range(len(mu)+1)),(),1)
    return tuple((w,t) for w,t in ans.items() if t)


def ordinary(a,b,mu):
    if a<=len(mu) or a*b<sum(mu)+mu[0]:
        return 0
    return sum(t*sum(wt(w,b)[:a+1]) for w,t in determinant(mu))


def direct(maxside):
    count=Counter()
    for b in range(3,maxside+1):
        for a in range(2,b):
            for k in range(1,a+1):
                for B in range(2,(a*b-k-1)//2+1):
                    mu=(B,2)+(1,)*(k-1)
                    x=ordinary(b,a,mu)
                    y=ordinary(a,b,mu)
                    assert min(x,y)>=0
                    assert x-y==regular(a,b,k,B),(a,b,mu,x,y)
                    count['ordinary']+=1
                    count['k=a-1']+=int(k==a-1)
                    count['k=a']+=int(k==a)
                    count['strict with both positive']+=int(x>y>0)
    print('full Weyl differences up to b =', maxside,dict(count),flush=True)


if __name__=='__main__':
    verify(22)
    direct(8)
