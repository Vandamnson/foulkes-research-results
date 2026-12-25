"""Degree by degree pole test, adapting the exact ../cycle-roots/ordinary.py."""
from collections import Counter
from functools import cache
from math import factorial as fac
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"cycle-roots"))
from ordinary import sites, sorted_tuple, shifted_heights, classes, reference, chi
assert __debug__


@cache
def roots(t,h,D,E):
    # Residual exponents change before expanding the crossing reciprocals.
    out=Counter()
    for u,a in shifted_heights((0,)*t):
        for H,b in shifted_heights(h):
            out[u[1:]+H,D,E,(),(),0]+=a*b
    for color in (0,1,2):
        for i in (range(-1,t-1+len(h)) if color!=2 else (-1,)):
            prev=out
            out=Counter()
            for (u,d,e,p,q,k),v in prev.items():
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
                            sorted_tuple(q+nu*(color!=0)),k+(color!=2)*r]+=sign*(g//z)*v
    return out


def ordered(n,t,tab,inverse):
    # Use all small y/v, or all large y/v. The bit exponent is monotone.
    i=t-1
    out=tab
    for j in range(-1,t-1):
        nxt=Counter()
        for (u,d,e,p,q,k),a in out.items():
            if not a:
                continue
            for r in (range(1,n-u[i]+1) if inverse else range(u[i]+1)):
                w=list(u)
                w[i]+=r if inverse else -r
                if j>=0:
                    w[j]+= -r if inverse else r
                nxt[tuple(w),d,e,p,q,k]+=a*(-1)**(r-inverse)
        out=nxt
    return [(u,d,e,p,q,k,a) for (u,d,e,p,q,k),a in out.items() if a and 0<=u[i]<=n]


def terms(n,f,lam,c,t):
    rows=lam[t:]+(0,)*(n-len(lam))
    h=(sum(x>=c+1 for x in rows),)
    g=tuple(x-c-1 for x in rows if x>c+1)
    xi=tuple(c-x for x in reversed(rows) if x<c)
    D,E=sum(g),sum(xi)
    tab=roots(t,h,D,E)
    ans=[]
    for inv in (0,1):
        values=[0]*(D+E+1)
        for u,d,e,p,q,k,v in ordered(n,t,tab,inv):
            M=sorted_tuple(x-c+y for x,y in zip(lam[1:t],u))
            H=sorted_tuple(u[t-1:])
            for (r,s),a in sites(n,f-c,c%2,M,H,d,e).items():
                P,Q=sorted_tuple(p+r),sorted_tuple(q+s)
                mult=chi(g,P+(1,)*(D-sum(P)))*chi(xi,Q+(1,)*(E-sum(Q)))
                values[k]+=v*a*mult
        den=fac(n)*fac(D)*fac(E)
        assert all(x%den==0 for x in values)
        ans.append(tuple(x//den for x in values))
    return ans


def main():
    cnt=Counter()
    cases=set()
    for n,f,t in [(5,4,3),(5,5,3),(6,4,3),(6,5,3),(6,4,4),(7,4,3)]:
        for rows in [(2,),(3,),(4,),(5,),(3,1),(4,1),(4,2),(3,2),(3,3),(2,2),(3,2,1)]:
            if len(rows)+t>n or sum(rows)+(t-2)*rows[0]>13:
                continue
            for c in (0,1,2):
                if c+1>rows[0]:
                    continue
                D=sum(max(x-c-1,0) for x in rows)
                E=sum(max(c-x,0) for x in rows)+c*(n-t-len(rows))
                if D+E>5 or D+E==0 or E>3:
                    continue
                for j in (0,2,4):
                    tail=(rows[0]+j,)+(rows[0],)*(t-2)+rows
                    lam=(n*f-sum(tail),)+tail
                    if lam[0]<lam[1]:
                        continue
                    x,y=terms(n,f,lam,c,t)
                    assert x==y,(n,f,t,lam,c,x,y)
                    assert sum(x)==reference(lam,n,f)
                    cnt["orientation pairs"]+=1
                    cnt["crossing degrees compared"]+=len(x)
                    cnt["negative summands"]+=sum(g<0 for g in x)
                    cnt["zero totals with terms"]+=sum(x)==0 and any(x)
                    cnt["both signs present"]+=D*E>0
                    cnt["last degree nonzero"]+=x[-1]!=0
                    cnt["positive totals"]+=sum(x)>0
                    cases.add((n,f,lam))
        roots.cache_clear()
        sites.cache_clear()
    print("distinct ordinary multiplicities",len(cases))
    for k,v in sorted(cnt.items()):
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
