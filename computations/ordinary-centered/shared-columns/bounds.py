"""Counts for small lists, large groups, horizontal strips and parity."""
from math import isqrt
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'binary-brackets'))
from budget import lists
assert __debug__


def even(n): return n+n%2
def up(n): return isqrt(n)+int(isqrt(n)**2<n)


def strip(d,row):
    m=sum(row)
    assert m%(4*d)==0
    U=4*d+up(m)
    j=0
    s=0
    while row and row[0]>=U:
        k=row[0]//(4*d)*(4*d)
        j+=1
        s+=k
        columns=[sum(a>i for a in row) for i in range(row[0])]
        shorter=[x-(i>=len(columns)-k) for i,x in enumerate(columns)]
        assert sorted(shorter,reverse=True)==shorter
        rest=[sum(h>i for h in shorter) for i in range(shorter[0])]
        assert sum(rest)+k==sum(row)
        assert all(a>=b>=c for a,b,c in zip(row,rest+[0],row[1:]+[0]))
        row=rest
    assert j<=up(m) and sum(row)==m-s and s%(4*d)==0
    return s,j


def counts(g,d,e,r,ell,k,n,km,L,vp,B,s,j):
    D=2*g+d-e-ell
    x=k-ell
    y=g-n
    xm=km-ell
    assert D==2*x+y+B and x>=xm>=0 and y>=xm
    assert n-xm>=g-D and ell-n-y-B>=g+d-e-2*D
    m=max(0,min(g-D,g+d-e-2*D))//(4*d)*(4*d)
    assert m<=max(0,n-xm) and m<=max(0,ell-n-y-B)
    assert ell>=2*m and 0<=s<=m and s%(4*d)==0 and j<=up(m)
    R=even(max(r,s+d))
    n0=0
    if m:
        n0=2*m+R+even(d)+even(d+j)+even(4*d+up(m)+1)
        assert n0%2==0 and n0<=2*m+max(r,m)+7*d+2*up(m)+5
        assert R>=s and R>=r and R-s>=d
        assert (R-s)+(2*s-s//d)+2*(m-s)+(d+1)*s//d==R+2*m
    gp=g-m
    kp=k-2*m
    lp=ell-2*m
    vp_all=gp+lp+d-e
    assert gp<=4*d-1+max(D,e-d+2*D)<=16*d+2*D
    assert kp<=2*gp+d-e and vp_all<=3*gp+2*d-2*e
    assert km-2*m+vp<=vp_all
    assert km-2*m+vp+L-2*m<=vp_all+gp
    need=5*gp+8*d+1-e
    available=even(need+1)-even(d)-even(max(d,gp+1))
    assert available>=4*gp+6*d-e
    assert available-1>=km-2*m+vp+max(2*d-1,L-2*m)
    assert available-(2*kp+3*d-1 if d%2 else kp+4*d+2*gp-3)>=d+1
    bound=ell+max(r,g)+7*D+66*d+2*up(g)
    assert n0+need<=bound
    return bound-n0-need


if __name__=="__main__":
    c=0
    for d in range(2,8):
        for g in range(4):
            for e in range(min(2*g+d+1,13*(d-1))):
                for ell in range(int(g>0),2*g+d-e+1):
                    h=g+ell
                    for row in lists(h,h+d-e,ell):
                        k=len(row)
                        n=sum(t==1 for t,s in row)
                        km=sum(s>0 for t,s in row)
                        L=sum(min(t,s) for t,s in row)
                        vp=sum(t for t,s in row if not s)
                        B=sum(max(0,t-2) for t,s in row)
                        counts(g,d,e,k,ell,k,n,km,L,vp,B,0,0)
                        c+=1
        lists.cache_clear()
    print("small lists",c)
    rng=Random(429)
    mixed=0
    for i in range(700):
        d=rng.randrange(2,10)
        m=4*d*rng.randrange(1,16)
        a=rng.randrange(1,15)
        row=[0]*a
        for _ in range(m): row[rng.randrange(a)]+=1
        s,j=strip(d,sorted(row,reverse=True))
        assert j<=up(m)
        mixed+=0<s<m
        counts(m,d,0,m+d,2*m+d,2*m+d,m,2*m+d,2*m+d,0,0,s,j)
    print("horizontal-strip tests",700,"using marked and unmarked positions",mixed)
    tests=0
    for _ in range(30000):
        d=rng.randrange(2,10**5)
        e=rng.randrange(13*(d-1))
        g=rng.randrange(20*d,10**18)
        # Replace z pairs of high sites by pure quadratics and lower ell by 2z.
        z=rng.randrange((g+d-e)//3)
        ell=2*g+d-e-2*z
        k=ell+z
        D=2*z
        r=rng.randint(1,k)
        m=max(0,min(g-D,g+d-e-2*D))//(4*d)*(4*d)
        for s,j in ((0,0),(m,up(m))):
            counts(g,d,e,r,ell,k,g,ell,ell,2*z,0,s,j)
            tests+=1
    print("large width bounds",tests,"including relaxed extreme group counts")
