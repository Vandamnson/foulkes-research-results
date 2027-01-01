"""Supplementary exact Laurent identities for Proof.md."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'hook-increments'))
from hook_mixed import G

assert __debug__


@cache
def gaussian(i,j):
    return {i*j-2*k:v for k,v in enumerate(G(i,j)) if v}


def string(k):
    return gaussian(k-1,1)


def exterior(n,j):
    return gaussian(j,n-j)


def plus(*args):
    p=Counter()
    for q in args:
        p.update(q)
    return {k:v for k,v in p.items() if v}


def product(*args):
    p={0:1}
    for q in args:
        t=Counter()
        for k,v in p.items():
            for i,u in q.items():
                t[i+k]+=u*v
        p=t
    return {k:v for k,v in p.items() if v}


def minus(a,b):
    return plus(a,{k:-v for k,v in b.items()})


def coeff(p,d):
    return p.get(d,0)-p.get(d+2,0)


def C(a,b,p):
    return minus(product(gaussian(b,a-p),gaussian(p,b-p-1)),
                 product(gaussian(a,b-p),gaussian(p,a-p-1)))


def rook(p,x,y,r):
    a,b=p+x,p+y
    g=y-x
    delta=g-r-1
    N=b+x
    n=x+y
    first=minus(product(string(a+r+1),C(a,b,p)),
                product(string(r+1),C(a,b-1,p)))
    mid=minus(product(string(b+r),gaussian(x,b-1),gaussian(y-1,p-1)),
              product(string(a+r+1),gaussian(x-1,b),gaussian(y,p-1)))
    assert first==mid,(p,x,y,r,"(3)")
    R=minus(gaussian(x,y-2),gaussian(x-2,y))
    last=plus(product(string(N+r+x),R,gaussian(n-1,p-1)),
              product(string(r+1),gaussian(x-1,b-1),gaussian(y-1,p-1)),
              product(string(delta),gaussian(x-2,b),gaussian(y,p-1)))
    assert first==last,(p,x,y,r,"(4)")
    for d in range(p-4,-1,-2):
        assert coeff(first,d)>=0,(p,x,y,r,d)


def F(s,t,x,y):
    return minus(product(gaussian(s+x,y),gaussian(s,x+t)),
                 product(gaussian(s+y,x),gaussian(s,y+t)))


def occupied(s,t,x,y,r):
    n=x+y
    a=s+x
    g=y-x
    delta=g-r-1
    N=n+t
    direct=minus(product(string(a+r+1),F(s,t,x,y)),
                 product(string(r+1),F(s,t,x,y-1)))
    total={}
    for i in range(1,min(t,y)+1):
        u=s-i
        J=x+i
        K=x-i
        Z=minus(exterior(n,J),exterior(n,K))
        Zm=minus(exterior(n-1,J),exterior(n-1,K))
        small=minus(product(string(J+r+1),Z),product(string(r+1),Zm))
        if K<0:
            comp=product(string(n+r+1),exterior(n-1,J-1))
        else:
            j=K+1
            w=n-K
            pair=minus(product(string(w+r),exterior(n,j)),
                       product(string(w-delta),exterior(n,j-1)))
            comp=plus(product(string(n+r+1),
                              minus(exterior(n-1,J-1),exterior(n-1,K+1))),pair)
        assert small==comp,(s,t,x,y,r,i,"(6)")
        part=plus(product(string(a+N+r+1),gaussian(u-1,N),Z),
                  product(gaussian(u,N-1),small))
        assert all(coeff(part,d)>=0 for d in part if d>=0),(s,t,x,y,r,i)
        total=plus(total,product(gaussian(i,t-i),part))
    assert direct==total,(s,t,x,y,r,"(5)")


def run(top):
    count=Counter()
    for x in range(top-1):
        for y in range(x+2,top+1):
            for r in range(y-x):
                for s in range(4,top+1):
                    rook(s,x,y,r)
                    count['hook']+=1
                    for t in range(2,s-1):
                        occupied(s,t,x,y,r)
                        count['occupied']+=1
    print("first-band identities through",top,dict(count))


if __name__=="__main__":
    run(8)
