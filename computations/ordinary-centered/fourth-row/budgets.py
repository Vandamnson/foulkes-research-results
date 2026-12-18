"""Exact arithmetic for the two costs, label maps and final inequalities."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import comb
from random import Random
from functools import cache

L=10**6
R=50000
G=40000
M=(L+1)**2

def polycheck(st):
    for r,D,s,pre,diffs in [
      (2,19800,5,[21911,18911,10511],[6611,10500,24300,9900]),
      (3,114048,6,[448295,742315,1018575],[1265171,243044,60576,102144,38016])]:
        def g(t):
            x=F(t,r)-F(2,3)
            err=(x+F(11,100))**2/F(22,100) if r==2 else (x+F(15,100))**3/F(1056,10000)
            return D*(F(comb(t+r,r+1),r)-err)
        assert [g(t) for t in range(r,s)]==pre
        v=[g(t) for t in range(s,s+r+3)]
        for d in diffs:
            assert v[0]==d>0
            v=[b-a for a,b in zip(v,v[1:])]
        assert v==[0]
        st['exact forward difference proofs']+=1

@cache
def costs(r,n):
    if n<=1:return 0,0
    if n<=r:return 2*(n-1),2
    lo,hi=0,1
    while comb(hi+r,r)<n:hi*=2
    while lo+1<hi:
        mid=(hi+lo)//2
        if comb(mid+r,r)<n:lo=mid
        else:hi=mid
    return n*hi-comb(hi+r,r+1),hi

def frame(entries,st):
    j=len(entries)
    assert len(set(entries))==j
    count=Counter((h//2)%G for l,h in entries)
    Q=sum(s*c for s,c in count.items())
    P=F(sum(costs(2,c)[0] for c in count.values()),2)
    bound=F(2*j,3)+sum(22*l+8*h for l,h in entries)*F(1,100)
    assert P<=bound
    if P<Q:
        st['ternary switches']+=1
        P=Q=F(costs(3,j)[0],3)
        degree=costs(3,j)[1]
    else:
        st['binary frames']+=1
        degree=max(s+costs(2,c)[1] for s,c in count.items())
    assert P<=bound and Q<=P and 2*Q<=sum(h for l,h in entries) and degree<=R
    assert (2*P+Q).denominator==1
    return j,P,Q,degree

def labels(st):
    assert comb(7302,2)>26*(L+1) and comb(20003,3)>M
    assert costs(2,26*(L+1))[1]<7300
    assert M*(6*M*R+1)**2<10**47
    assert (3*R)**2*M*10**47<10**84
    assert 2*M+20000+M+M**2+12+3+7<10**25
    for n in range(1,10001):
        assert F(costs(2,n)[0],2)<=F(2*n,3)+F(22,100)*((n-1)**2//4)
        st['binary cheapest labels']+=1
    rng=Random(15602)
    pts=list(product(range(4),range(6)))
    for j in range(1,6):
        for c in combinations(pts,j):frame(c,st)
    for _ in range(1200):
        pts={(rng.randrange(100),rng.randrange(13)*2*G+rng.randrange(8)) for i in range(rng.randrange(1,100))}
        frame(pts,st)
        st['profiles with modular grouping tested']+=1
    for i in (0,1,2,10**15):
        for l in list(range(40))+list(range(L-7,L+19)):
            for h in list(range(40))+list(range(L-17,L+50)):
                if not i and max(l,h)<=L:continue
                y,z=l//5,h//16
                x=51000*i+2*(16*(l%5)+h%16)+(y+z)%2
                assert R<x+y+z and (x+y+z)%2==0 and x%51000!=200
                assert (x+y+z)*100<=5200000*i+22*l+8*h
                assert (x//51000,5*y+x%51000//32,16*z+x%51000%32//2)==(i,l,h)
                st['high label inverses']+=1
    for a in (10**120,10**120+1,10**120+10**60,10**123,10**210+37):
        H=a//10000
        E=2*((H+2)//2)
        hi=H-(H-200)%51000
        assert (hi-3100*51000)*2>H and hi%2==0
        q=10**(len(str(a))//3)
        while q**3>a:q//=10
        assert q**3<=a<(10*q)**3
        assert (4*a).bit_length()*10**25*2<=q
        assert (10*q)*(R+40*q+1)*10**6<a
        assert 4*M*10*q<a and 40*q+R+1<H
        assert 10**84*a<=a*a//10**36
        for u in (0,1,4*a//1000-1,4*a//1000):
            P=2*((u+1)//2)
            charge=4*E+P
            assert E+P>=u and 3*E+min(0,P-u)>H
            assert 10000*charge<=44*a+90000
            m=a+a//10**7
            assert 100*(52000*(m-a))+30*m<31*a
            top=F(2*a,3)+F(30*m,100)+52000*(m-a)+F(a,10**18)+F(a,10**6)+1
            assert top<F(973*a,1000) and top+charge<F(98*a,100)
            assert F(a,10**18)+charge<F(a,200)
            st['large row and cap checks']+=1

if __name__=='__main__':
    st=Counter()
    polycheck(st)
    labels(st)
    for x,v in sorted(st.items()):print(x,v)
