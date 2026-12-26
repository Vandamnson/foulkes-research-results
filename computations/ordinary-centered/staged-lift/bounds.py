"""Exhaustive small lists, large moving hooks and the mass implications."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-brackets"))
from budget import lists
assert __debug__


def even_up(j):
    return j+j%2


def c0(d,e,row):
    k=len(row)
    p=[d+t-s for t,s in row]
    assert sum(p)+e==d*(k+1)
    if d%2:
        B=(-k)%d
        R=(k+B)//d+1
        assert e+B+sum(x-d+1 for x in p)==d*R
        C=k+1+B+d*R
        assert C==(d-1)*(R-1)+(d+1)*R
    else:
        q=[min(d,x-x%2) for x in p]
        Q=sum(q)//(2*d)*(2*d)
        delta=sum(q)-Q
        w=p.count(d-1)
        R=k+1-Q//d
        assert R*d==d+2*w+delta and delta%2==0
        P=(d+Q//d)//2
        assert d<=2*P and Q+d*d==2*d*P
        C=k+1+d+(d-1)*R
        assert C==2*P+d*R
    assert C%2==0
    return C


def test(d,g,e,ell,row,r):
    h=g+ell
    v=h+d-e
    assert h==sum(s for t,s in row) and v==sum(t for t,s in row)
    km=sum(s>0 for t,s in row)
    vp=sum(t for t,s in row if s==0)
    L=sum(min(t,s) for t,s in row)
    assert ell<=km<=len(row)<=2*g+d-e
    assert km+vp<=v<=3*g+2*d-2*e and km+vp+L<=v+g
    D=c0(d,e,row)
    assert D<=4*g+5*d-1
    c=even_up(5*g+8*d+2+4*d*r)
    m=even_up(d)
    sig=g+1 if ell else 0
    star=c-m-even_up(max(d,sig))
    assert star>=4*g+6*d+4*d*r
    assert star-D>=m+4*d*r and (star-D)%2==0
    assert c-d>=v+sig
    margin=star-1-km-vp-max(2*d-1,L)
    assert margin>=0
    return margin


if __name__=="__main__":
    count=0
    for d in range(2,8):
        total=0
        margin=10**9
        for g in range(4):
            for e in range(2*g+d+1):
                for ell in range(int(g>0),2*g+d-e+1):
                    h=ell+g
                    for row in lists(h,h+d-e,ell):
                        margin=min(margin,test(d,g,e,ell,row,0))
                        total+=1
        lists.cache_clear()
        print("dimension",d,"lists",total,"minimum margin in (13)",margin)
        count+=total
    print(count,"lists tested before checking highest-space occurrence")
    tests=0
    for d in range(3,65):
        for g in (0,1,d,3*d,d*d+5):
            for r in (0,1,7,16):
                c=even_up(5*g+8*d+2+4*d*r)
                ell=2*g+d
                assert c-d-1>=2*ell and c-d>=4*g+2*d+1
                test(d,g,0,ell,((1,2),)*g+((2,1),)*(g+d),r)
                tests+=1
    print(tests,"hook parameters")
    count=0
    for q in range(1,101):
        for e in (0,1,13*q-1):
            for K in (0,1,q,q*q):
                b=even_up(5*K+73*q+10)-1
                assert b>=5*(K+e)+8*(q+1)+1
                count+=1
    print(count,"finite mass inequalities at the boundary")
