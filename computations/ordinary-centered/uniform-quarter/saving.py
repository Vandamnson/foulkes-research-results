"""Test the mixed count including a second application outside selected columns."""
from itertools import combinations_with_replacement
from random import Random
from math import isqrt
assert __debug__


def ceilroot(n):
    a=isqrt(n)
    return a+(a*a<n)


def count(row,xm,d):
    k=len(row)
    km=sum(s>0 for s,t in row)
    ell=km-xm
    h=sum(s for s,t in row)
    v=sum(t for s,t in row)
    x=k-ell
    g=h-ell
    e=h+d-v
    if e<0: return 0
    n=row.count((2,1))
    B=sum(max(0,t-2) for s,t in row)
    Bm=sum(max(0,t-2) for s,t in row if s)
    D=2*g+d-e-ell
    y=g-n
    assert D==2*x+y+B
    a2=row.count((2,2))
    a3=row.count((3,2))
    w=sum(s==t+1 for s,t in row)
    w3=w-n-a3
    assert 2*w<=2*g-y-xm and y<=xm+a2+2*a3+2*Bm+w3
    assert D<=2*(2*x+B+Bm+a2+a3+w3)
    L=sum(min(s,t) for s,t in row)
    vp=sum(t for s,t in row if not s)
    W=y+xm-a2
    assert 2*(km+vp+L+W)<=8*g-D+4*d
    assert 2*(km+vp+n+a2+W+2*d)<=8*g-D+8*d
    assert 2*(k+2*w+a2+W+5*d)<=8*g-D+12*d
    assert 2*(2*sum(s>=t for s,t in row)+n+W+8*d)<=8*g-D+18*d
    return 1


def selected(row,xm,d):
    k=len(row)
    ell=sum(s>0 for s,t in row)-xm
    h=sum(s for s,t in row)
    g=h-ell
    e=h+d-sum(t for s,t in row)
    if not 0<=e<13*(d-1): return 0
    D=2*g+d-e-ell
    m=(max(0,min(g-D,g+d-e-2*D))//(4*d))*(4*d)
    assert m<=g and 2*m<=ell
    if not m: return 0
    for pair in ((2,1),(1,2)):
        assert row.count(pair)>=m+xm
        for _ in range(m): row.remove(pair)
    assert count(row,xm,d)
    assert g-m<=16*d+2*D
    assert 2*(2*m+7*d+2*ceilroot(m)+5+4*(g-m)+30*d)-D<=2*(ell+90*d)+9*D+4*ceilroot(g)
    return 1


if __name__=='__main__':
    slots=[(2,1)]+[(s,t) for t in (2,3,4,5) for s in range(t+2)]
    total=0
    for k in range(5):
        for row in combinations_with_replacement(slots,k):
            for xm in range(1+sum(s>0 for s,t in row)):
                for d in (2,3,20):
                    total+=count(row,xm,d)
    print("small counts",total)
    rng=Random(8796)
    for d in (2,3,4,7,13,42):
        used=0
        for _ in range(200):
            row=[rng.choice(slots) for _ in range(rng.randrange(1,30))]
            e=rng.randrange(13*(d-1))
            n=rng.randrange(500,801)
            p=n+d-e+sum(s-t for s,t in row)
            row.extend([(2,1)]*n+[(1,2)]*p)
            used+=selected(row,rng.randrange(10),d)
        assert used>0
        print("d",d,"nonempty selections",used)
