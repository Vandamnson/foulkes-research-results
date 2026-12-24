"""Rational power-sum expansion of (8), with the log-y derivative."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from full import chi, classes
from cluster import parts
assert __debug__


@cache
def H(j,l,x,u):
    if j<0:
        return 0
    a,b=x**l,u**l
    return ((1-b**(j+1))/(1-b)-a**(j+1)*(1-(b/a)**(j+1))/(1-b/a))/(1-a)


def series(limit,sign,d,x,u,z,y):
    # Components by total degree, keeping the y exponent for differentiation.
    log=[Counter() for _ in range(limit+1)]
    for t in range(1,limit+1):
        f=log[t]
        f[(t,),(),0]-=(1+x**(-t)+u**(-t))/(t*z**t)
        f[(),(t,),0]-=(1+x**t+u**t)/(t*z**t)
        if t%2==0:
            f[(t//2,),(t//2,),0]-=2/(t*z**t)
        same,opp=(((t,),()),((),(t,))) if sign>0 else (((),(t,)),((t,),()))
        f[same+(-t,)]+=F((-1)**t,t)
        f[opp+(t,)]+=(-1)**t/(t*z**(2*t))
        for l in range(1,t+1):
            if t%l:
                continue
            for i in range(t//l+1):
                j=t//l-i
                for a,v in classes(i):
                    for b,w in classes(j):
                        pair=tuple(l*m for m in a),tuple(l*m for m in b)
                        den=l*v*w
                        f[pair+(0,)]+=(-1)**(l-1)*z**(l-t)*H(d+j-i,l,x,u)/den
                        f[pair+(l,)]+=z**(-t)*H(d+j-i-sign,l,x,u)/den
    coeff=[{((),(),0):F(1)}]
    for t in range(1,limit+1):
        f=Counter()
        for j in range(1,t+1):
            for (a,b,k),v in log[j].items():
                for (c,e,r),w in coeff[t-j].items():
                    key=tuple(sorted(a+c,reverse=True)),tuple(sorted(b+e,reverse=True)),k+r
                    f[key]+=j*v*w/t
        coeff.append(f)

    def extract(g,h):
        s=q=F(0)
        for (a,b,k),v in coeff[sum(g)+sum(h)].items():
            if sum(a)==sum(g):
                w=v*y**k*chi(g,a)*chi(h,b)
                s+=w
                q+=k*w
        return s,q
    return extract


def direct(limit,sign,d,x,u,z,y):
    # Product in one variable per color, evaluated with dual numbers.
    grid=sorted(((i,j) for i in range(limit+1) for j in range(limit+1-i)),key=sum)
    f=Counter({(0,0):F(1)})
    dy=Counter()
    def factor(a,b,w,order=0,inv=False):
        for i,j in grid if inv else reversed(grid):
            if i>=a and j>=b:
                t=i-a,j-b
                dy[i,j]+=w*(dy[t]+order*f[t])
                f[i,j]+=w*f[t]
    for tau in (1,x,u):
        factor(1,0,-1/(z*tau))
        factor(0,1,-tau/z)
    factor(1,1,-1/z**2)
    k=int(sign>0)
    factor(k,1-k,-1/y,-1,True)
    factor(1-k,k,-y/z**2,1,True)
    for i,j in grid[1:]:
        for v in range(d+j-i+2):
            for b in range(d+j-i+2-v):
                w=x**v*u**b/z**(i+j)
                if v+b<=d+j-i:
                    factor(i,j,z*w)
                if v+b<=d+j-i-sign:
                    factor(i,j,y*w,1,True)
    return {k:(f[k],dy[k]) for k in grid}


def normalized(sign,d,x,u,z,y,g,h,s):
    p=H(d-1,1,x,u)+y/z*H(d-1-sign,1,x,u)
    v=H(d+1,1,x,u)+y/z*H(d+1-sign,1,x,u)
    for pi,L in ((g,p),(h,v)):
        m=sum(pi)
        s*=factorial(m)/(L**m*chi(pi,(1,)*m))
    return s


def main():
    total=checked=branches=0
    print("direction cap z y pairs min B/main max B/main max box error max absolute shift")
    for sign in (1,-1):
        for d,z,y in ((8,F(1),F(3,4)),(12,F(2),F(97,100)),(16,F(1,3),F(1,4))):
            x,u=F(23,24),F(7,8)
            args=sign,d,x,u,z,y
            small=direct(3,*args)
            old=series(5,*args)
            new=series(5,sign,d+2,x,u,z,y)
            val={}
            shifts=[]
            error=F(0)
            for m in range(6):
                for i in range(m+1):
                    for g in parts(i):
                        for h in parts(m-i):
                            s,q=old(g,h)
                            if len(g)<=1 and len(h)<=1 and m<=3:
                                assert small[i,m-i]==(s,q)
                                checked+=1
                            assert s>0 and (new(g,h)[0]>s or m==0)
                            shifts.append(abs(q/s))
                            a=normalized(*args,g,h,s)
                            val[g,h]=a
                            for j,v in enumerate(h):
                                if j+1<len(h) and h[j+1]==v:
                                    continue
                                sub=h[:j]+((v-1,) if v>1 else ())+h[j+1:]
                                error=max(error,abs(a/val[g,sub]-1))
                                branches+=1
            assert min(val.values())>F(1,4) and max(val.values())<4
            assert error<1
            total+=len(val)
            print(sign,d,z,y,len(val),*(f"{float(v):.6f}" for v in
                  (min(val.values()),max(val.values()),error,max(shifts))))
    print("paired Schur and cap evaluations",total)
    print("deficit branching comparisons",branches)
    print("direct product and derivative matches",checked)


if __name__=="__main__":
    main()
