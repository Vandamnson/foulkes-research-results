"""Separate character tests and finite verification of shuffle and incidence bounds."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys
from math import gcd, comb
sys.path.insert(1,str(Path(__file__).resolve().parent.parent/'common-roots'))
from full import ordinary, includes, clean, trace
from dual import dual
from weights import project
from cluster import G, add, mul, hw
from width_three import P1, P2, multiplicity, prepare


def width():
    count = total = direct = 0
    for e, expr in [(1,P1),(2,P2)]:
        tables={x:prepare(expr,x) for x in ([1] if e==1 else [2,0])}
        for a in range(5,13):
            nu=(3,)*(a-3)+(3-e,)
            diagonal=dual(a,a,3,(e,))
            p=add(dual(a+1,a,3,(3,e)),mul(diagonal,G(a,1)),-1)
            for x,table in tables.items():
                assert multiplicity(table,a)==hw(p).get(a-x,0)
                count+=1
            T=G(a-e,1)
            if e==2:T=add(T,G(a,1))
            assert includes(p,T)
            for d in (1,2,3):
                src=dual(a,a+d,3,(e,))
                middle=add(mul(diagonal,G(a,d)),mul(T,G(a,d-1)))
                assert includes(middle,src)
                total+=1
                if a<=7 and d<=2:
                    source=ordinary(a,a+d,nu)
                    target=ordinary(a+d,a,nu)
                    assert clean(source)==clean(src)
                    assert includes(target,middle)
                    if d==1:assert clean(add(target,mul(diagonal,G(a,1)),-1))==clean(p)
                    direct+=1
    print("cycle checks of required target multiplicities",count)
    print("source upper bounds on all binary types",total)
    print("complete source and target by ordinary Weyl formula",direct)
    trace.cache_clear()


def shuffles():
    count = moved = 0
    for length in range(4,13):
        for nu in combinations_with_replacement(range(1,6),length-2):
            nu=nu[::-1]
            q=nu[0]
            if q<2:continue
            z=nu.count(q)
            R=sum(x>=2 for x in nu)
            # largest upper site count allowed by the strengthened lemma
            a=min(length+z,length+R-1,sum(nu))
            if a<length: continue
            for i,j in combinations(range(1,length+1),2):
                v=i+j-3
                if not v:continue
                w=[x for x in range(1,length+1) if x not in (i,j)]
                row=[x-b+y for b,(x,y) in enumerate(zip(nu,w),3)]
                if min(row)<0 or row!=sorted(row,reverse=True):continue
                size=max((y for x,y in zip(row,w) if x),default=0)
                assert v+size>=a, (nu,w,row,v,size,a)
                count+=1
                moved+=int(w[-1]==length-1 and w[0]==1)
    print("shuffles with compatible transverse entries",count)
    print("last displacement one, initial displacement two",moved)


def incidences():
    # enumerate actual labelled column sets with an anchored site, including
    # possible zero padding at s>L. Group the sites by incidence subset.
    count=0
    for s in range(4,8):
        for q in range(2,min(4,s-1)+1):
            choices=[frozenset(t) for k in range(2,s)
                     for t in combinations(range(1,s),k)]
            for C in combinations_with_replacement(choices,q):
                if len(C[0])<3:continue
                C=sorted(C,key=len,reverse=True)
                L=len(C[0])+1
                m=sum(len(t)-1 for t in C)
                extra=sum(len(t)-1 for t in C[2:])
                if q>L-1 or not (q+extra<=L-1 or
                    (q>=3 and m+q+comb(q,2)<3*(L-1))):continue
                I=[tuple(k for k,t in enumerate(C) if x in t) for x in range(1,s)]
                e=[q]+list(map(len,I))
                assert all(sum(x>=j+2 for x in e)<s-j for j in range(1,s))
                if min(e)>=2:
                    pairs=[x for x in I if len(x)==2]
                    assert len(set(pairs))<len(pairs)
                count+=1
    print("anchored determinant incidence patterns",count)


def contraction():
    ncases=0
    def test(n,u,d,v,w):
        nonlocal ncases
        a=n+u
        J=add(mul(v,G(a,d)),mul(w,G(u,d)),-1)
        assert min(hw(J).values(),default=0)>=0
        diff=add(mul(v,G(a,u+d)),mul(w,G(a+d,u)),-1)
        assert clean(mul(G(u,d),diff))==clean(mul(J,G(a+d,u)))
        if d==1 and gcd(a+1,u+1)==1 and any(J) and (len(J)-1)%2:
            assert min(hw(diff).values(),default=0)>=0
        ncases+=1
    for n in range(2,9):
        for u in range(6):
            for d in (1,2,3):
                for t in range(n+1):
                    test(n,u,d,G(n,n+u-t),G(n,n+u+d-t))
    print("free shifts and contraction identities",ncases)
    before=ncases
    for a,r,h,defect in ((9,2,2,(1,)),(11,2,3,(1,)),(13,2,4,(1,)),(13,4,2,(1,))):
        for u in range(h+1):
            n=a-u
            v=project(n,a,r,defect,h-u)
            for d in (1,2):
                w=project(n,a+d,r,defect,h-u)
                test(n,u,d,v,w)
    print("projected modules and contraction identities",ncases-before)


if __name__=='__main__':
    assert __debug__
    width()
    shuffles()
    incidences()
    contraction()
