"""Adapt ../middle-columns/ordinary.py, keeping all crossing singletons and both inverse moments."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import factorial as fac
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"leading-interval"))
from leading import reference, shifted_heights, sorted_tuple, splits
from full import classes, chi
assert __debug__


@cache
def cycles(k,r):
    return [(tuple(k*j for j in rho if k*j>1),z) for rho,z in classes(r)]


@cache
def sites(n,F,c,M,h,D,E):
    # n! D! E! times the coefficient, retaining nonsingleton cycle types.
    if min(*M,*h)<0 or max(h,default=0)>n or sum(M)+sum(h)+D-E>n*F:
        return {}
    if n==0:
        return {((),()):1} if not any(M+h+(D,E)) else {}
    out=Counter()
    for k in range(1,n+1):
        for bits in product(*(tuple(j for j in (0,1) if 0<=v-k*j<=n-k) for v in h)):
            H=sorted_tuple(v-k*j for j,v in zip(bits,h))
            s=(-1)**((c+sum(bits))*(k-1))
            for r in range(D//k+1):
                for l in range(E//k+1):
                    d,e=D-k*r,E-k*l
                    a=fac(n-1)//fac(n-k)*(fac(D)//fac(d))*(fac(E)//fac(e))
                    for v,U in splits(M,k):
                        if v>F-sum(bits)+l-r:
                            continue
                        prev=sites(n-k,F,c,U,H,d,e)
                        for p,b in cycles(k,r):
                            for q,g in cycles(k,l):
                                assert a%(b*g)==0
                                for (u,w),m in prev.items():
                                    out[sorted_tuple(p+u),sorted_tuple(q+w)]+=s*(a//(b*g))*m
    return out


@cache
def roots(t,h,D,E,contract):
    # Residual exponents change before expanding the crossing reciprocals.
    out=Counter()
    for u,a in shifted_heights((0,)*t):
        for H,b in shifted_heights(h):
            out[u[1:]+H,D,E,(),()]+=a*b
    for color in (0,1,2):
        if color==2 and not contract:
            continue
        for i in (range(-1,t-1+len(h)) if color!=2 else (-1,)):
            prev=out
            out=Counter()
            for (u,d,e,p,q),v in prev.items():
                if not v:
                    continue
                for r in range(1+(d if color==0 else e if color==1 else min(d,e))):
                    a,b=d-r*(color!=1),e-r*(color!=0)
                    w=list(u)
                    if i>=0:
                        w[i]+=r*(1 if color==0 else -1)
                    for rho,z in classes(r):
                        g=fac(d)//fac(a)*(fac(e)//fac(b))
                        assert g%z==0
                        sign=(-1)**(r if i>=t-1 else len(rho))
                        nu=rho
                        out[tuple(w),a,b,sorted_tuple(p+nu*(color!=1)),
                            sorted_tuple(q+nu*(color!=0))]+=sign*(g//z)*v
    for i in range(t-1,t-1+len(h)):
        for j in range(-1,t-1):
            for (u,d,e,p,q),v in list(out.items()):
                if not v:
                    continue
                w=list(u)
                for l in range(1,u[i]+1):
                    w[i]-=1
                    if j>=0:
                        w[j]+=1
                    out[tuple(w),d,e,p,q]+=(-1)**l*v
    return [(k,v) for k,v in out.items() if v and min(k[0][t-1:],default=0)>=0]


def extract(n,f,lam,c,m,t,contract=True):
    rows=lam[t:]+(0,)*(n-len(lam))
    h=tuple(sum(x>=c+j for x in rows) for j in range(1,m+1))
    g=tuple(x-c-m for x in rows if x>c+m)
    xi=tuple(c-x for x in reversed(rows) if x<c)
    D,E=sum(g),sum(xi)
    total=0
    moment=0
    witness=0
    for (u,d,e,p,q),v in roots(t,h,D,E,contract):
        M=sorted_tuple(x-c+y for x,y in zip(lam[1:t],u))
        H=sorted_tuple(u[t-1:])
        for (r,s),a in sites(n,f-c,c%2,M,H,d,e).items():
            P,Q=sorted_tuple(p+r),sorted_tuple(q+s)
            b=v*a*chi(g,P+(1,)*(D-sum(P)))*chi(xi,Q+(1,)*(E-sum(Q)))
            # For the marked site log, power sums of index one were
            # separated.  P,Q retain ALL singletons from the other logs.
            def inverse(n,k):
                return Fraction(n**k*fac(n-k),fac(n))
            def falling(n,k):
                return Fraction(fac(n),fac(n-k)*n**k)
            u1,u2=sum(P),sum(Q)
            assert u1<=D and u2<=E
            raw=b*falling(D,u1)*falling(E,u2)
            moment+=raw*inverse(D,u1)*inverse(E,u2)
            witness+=raw*inverse(D,u1-P.count(1))*inverse(E,u2-Q.count(1))
            total+=b
    den=fac(n)*fac(D)*fac(E)
    assert total%den==0
    assert moment==total
    return total//den, total!=witness


def main():
    cnt=Counter()
    cases=set()
    for n,f,t in [(5,4,3),(5,5,3),(6,4,3),(6,5,3),(6,4,4)]:
        for rows in [(2,),(3,),(4,),(5,),(3,1),(4,1),(4,2),(3,2),(3,3),(2,2)]:
            if sum(rows)+(t-2)*rows[0]>12:
                continue
            for c,m in ((1,0),(1,1),(1,2),(2,1),(2,0),(0,1),(0,2)):
                if c+m>rows[0]:
                    continue
                E=sum(max(c-x,0) for x in rows)+c*(n-t-len(rows))
                D=sum(max(x-c-m,0) for x in rows)
                if D+E>5 or not D or E>3:
                    continue
                for j in (0,2,4):
                    tail=(rows[0]+j,)+(rows[0],)*(t-2)+rows
                    lam=(n*f-sum(tail),)+tail
                    if lam[0]<lam[1]:
                        continue
                    want=reference(lam,n,f)
                    got,u=extract(n,f,lam,c,m,t)
                    assert got==want,(n,f,lam,c,m,want,got)
                    cases.add((n,f,lam))
                    cnt['exact extractions']+=1
                    cnt['positive coefficients']+=got>0
                    cnt['odd base']+=c%2
                    cnt['two retained columns']+=m==2
                    cnt['four leading rows']+=t==4
                    cnt['two diagrams and a retained column']+=E*m>0
                    cnt['both diagrams of size at least two']+=min(D,E)>=2
                    cnt['changed dropping crossing singleton moments']+=u
                    if E*m and D+E<=4:
                        altered=extract(n,f,lam,c,m,t,False)[0]
                        cnt['changed omitting the contraction']+=altered!=got
        roots.cache_clear()
        sites.cache_clear()
    print("distinct ordinary coefficients",len(cases))
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
