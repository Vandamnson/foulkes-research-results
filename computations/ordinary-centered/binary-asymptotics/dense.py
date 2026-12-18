"""Exact checks for Dense.md. Reuse the independently tested TC summands."""
from fractions import Fraction as Q
from functools import cache
from math import prod
from collections import defaultdict
from collapse import pieces


def check(q,pairs):
    @cache
    def st(i):
        assert i>=1
        return i if q==1 else (1-q**i)/(1-q)

    @cache
    def fa(i):
        assert i>=0
        return st(i)*fa(i-1) if i else Q(1)

    @cache
    def choose(n,k):
        if k<0 or k>n:return Q(0)
        return fa(n)/(fa(k)*fa(n-k))

    def g(i,j):
        assert min(i,j)>=0
        return choose(i+j,i)

    tested=[0]*3
    for a,b,m,n in pairs:
        x=a-m-1
        y=b-m-1
        d=b-a
        groups=defaultdict(dict)
        for (k,j,h),C,rs,nums,dens in pieces(a,b,m,n):
            if k<2:continue
            R=prod(g(i,v) for i,v in rs)*prod(st(v) for v in nums)/prod(st(v) for v in dens)
            D=sum(i*v for i,v in rs)+sum(v-1 for v in nums)-sum(v-1 for v in dens)
            groups[j,h][k]=D-C,R
        tested[0]+=1
        for (j,h),vals in groups.items():
            r=b-j
            T=m+2+h
            e=y-j-1-h
            J=n+e
            u=x+j-h
            assert min(J,u)>=0
            k0=max(2+h,j+1)
            assert set(vals)==set(range(k0,n+1))
            E=vals[n][0]
            F=st(m-n+1)/(fa(h)*fa(u)*prod(st(i) for i in range(m+1,T+1))*prod(st(T-1-n+i) for i in range(1,u+1)))
            V=g(n,r)*g(J,T-1-n)
            tot=rhs=lhs=Q(0)
            for k in range(n+1):
                shift=(n-k)*(T-k)
                mass=q**shift*choose(T,k)*choose(J,n-k)/g(n,r)
                tot+=mass
                if k<k0:continue
                B,R=vals[k]
                assert E-B==2*shift
                p=a-k+j+1
                W=st(r-p)*prod(st(k-i) for i in range(2,h+2))
                W*=prod(st(m-k+1+i) for i in range(1,x+j+1))
                W*=prod(st(r-n-1+k+i) for i in range(1,u+1))
                assert q**shift*R==V*F*mass*W,(q,a,b,m,n,k,j,h)
                rhs+=mass*W
                lhs+=q**shift*R
                tested[2]+=1
            assert tot==1 and lhs==V*F*rhs
            tested[1]+=1
    return tested


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    pairs=[(a,a+d,m,n) for a in range(4,12) for d in range(2,7) for m in range(2,a-1) for n in range(2,m+1)]
    print('q profiles groups terms')
    for q in [Q(1),Q(2,3),Q(5,4)]:
        print(q,*check(q,pairs),flush=True)
    extra=[(32,34,30,29),(50,53,47,45),(100,102,98,98),(120,123,117,101)]
    for q in [Q(1),Q(1,2)]:
        print(q,*check(q,extra),flush=True)

