"""Exact support and coefficient checks for two upper rows of positive area."""
from collections import Counter
from math import comb,isqrt
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'retained-sites'))
from allocation import marks,subs
from exact import lengths,schur,character,raw,colored
from finite import sites
assert __debug__


def energy(A,w,tally):
    D,R,rho,K=sites(A,w)
    N=sum(R)
    assert 0<A<N
    dual=A*N-sum(wi*t for wi,t in zip(w,rho))-sum(r*r for r in R)/2
    assert dual==sum(r*r for r in R)/2
    I=D+tuple(tuple(int(i==j)*A for i in range(len(w))) for j in range(len(w)))
    R=R+(0,)*len(w)
    prices=[sum(x*y for x,y in zip(w,p)) for p in I]
    for i,j,t in product(range(len(I)),range(len(I)),(0,1,2)):
        if R[i]<t:
            continue
        y=list(R)
        y[i]-=t
        y[j]+=t
        lhs=sum(x*x-z*z for x,z in zip(y,R))
        rhs=2*sum((A-p)*(x-z) for p,x,z in zip(prices,y,R))
        rhs+=sum((x-z)**2+2*max(p-A,0)*x for p,x,z in zip(prices,y,R))
        assert lhs==rhs
        tally['quadratic identities']+=1
    assert max(R[1:])<A


def cross(a,q,c,rho,beta,tally):
    # All legal weights. No asymptotic cutoff used here.
    total=a*(a+q-c)+sum(beta)-sum(rho)
    S=character(a,a+q-c,rho,beta)
    T=character(a+q,a-c,rho,(c,)*q+beta)
    for k,s in S.items():
        if (total-k)//2<max(rho):
            continue
        assert 0<=s<=T[k]
        tally['all legal weights']+=1
        tally['positive sources']+=int(s>0)
        tally['strict']+=int(T[k]>s)
    raw.cache_clear()
    colored.cache_clear()


def mb(f,r0,s,e,r2):
    # r2 copies of U_(f-2) in one exterior power for a one-letter P.
    N,H=lengths(f,r0,s,e)
    if r2:
        assert len(s)<=1
        N+=list(range(f-1-r2+1,f))
        H+=list(range(1,r2+1))
    return N,H


def trial(n,c,tied,tally):
    q=1
    if tied:
        R=3*n
        s=(n,n)
        r2=0
    else:
        R=5*n
        s=(3*n,)
        r2=n
    N=R+sum(s)+r2
    a=N+c-1
    rho=s if tied else (s[0]+2*r2,)
    F=a-c
    # Target has exactly one pure deficit label (c) in this unmarked group.
    Nt,Ht=mb(F,R,s,(c,),r2)
    Mt=sum(Nt)-sum(Ht)
    L0=comb(R,2)+sum(comb(j,2) for j in s)+comb(c,2)+comb(r2,2)
    assert Mt==a*(a+1-c)-sum(rho)-2*L0
    H=min(isqrt(a**3),Mt//3)
    k=Mt-2*H
    assert k>=0
    target=source=marked=0
    for side in (0,1):
        f=F+1-side
        e=(c,) if side else ()
        r0=R if side else R+c-1
        for g,y in product(subs(s),subs(e)):
            m=sum(s+e)-sum(g+y)
            if m>4*len(s)+2 or r0+m>f+1:
                continue
            for b,P in marks(s,e,g,y).items():
                Np,Hp=mb(f,r0+m,g,y,r2)
                M=sum(Np)-sum(Hp)
                top=M+max(P)
                assert (top-k)%2==0
                shift=(Mt-top)//2
                gain=(c-1)*R+comb(c-1,2)-comb(c,2) if not side else 0
                if m:
                    assert shift>=gain+m*(R-max(max(s),c))
                    tally['marked shifts']+=1
                else:
                    assert shift==gain
                    tally['matched top shifts']+=1
                if k>top:
                    continue
                v=schur(Np,Hp,(top-k)//2)
                def entry(j):
                    return v[j] if 0<=j<len(v) else 0
                val=sum(x*(entry((M+j-k)//2)-entry((M+j-k)//2-1))
                        for j,x in P.items())
                assert val>=0
                if m:
                    marked+=val
                elif side:
                    target=val
                else:
                    source=val
    assert target>0
    if n>=8:
        assert target>source+marked
    print('%4d %2d %7s %5d %5d %10.6f %12.6f'%
        (a,c,str(tied),H,target.bit_length(),source/target,marked/target))


if __name__=='__main__':
    tally=Counter()
    for A,w in [(5,(2,)),(7,(3,5)),(3,(2,2)),(5,(2,2)),(7,(2,3,4)),(8,(2,2,2))]:
        energy(A,w,tally)
    for c,q,rho,beta in [
          (3,1,(5,),()),(3,1,(2,2),()),(3,1,(2,),(1,)),(3,1,(1,),(2,)),
          (5,1,(2,),()),(5,1,(1,),(1,)),(3,2,(1,),()),(1,2,(2,2),())]:
        for a in (11,14):
            cross(a,q,c,rho,beta,tally)
    print('For selected unmarked groups. Marked cost adds both sides in absolute value.')
    print('a    c   tied      H  bitsT    source/T     marked/T')
    for n in (4,8,12,16):
        for c in (1,3,2*isqrt(n)+1):
            for tied in (False,True):
                trial(n,c,tied,tally)
    for key,value in sorted(tally.items()):
        print(key,value)
