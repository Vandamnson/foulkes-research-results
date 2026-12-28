"""Inequalities beyond N theta=4 for 2 <= sN <= 6N/L, with directed rounding."""
import sys
sys.path.insert(0,"../hook-coefficients")
from functools import lru_cache
from collections import Counter
from math import factorial
from directed import Q,ceil,inv_exp_up,inv_exp_down,lam_low,upper_root
cache=lru_cache(maxsize=65536)
def down(a,b):return (a*b)//Q
def up(a,b):return ceil(a*b,Q)

def log_bound(x,upper=False):
    # x >= Q. Reduce to [1,2] and use the atanh series with argument <= 1/3.
    assert x>=Q
    j=x.bit_length()-Q.bit_length()
    if Q<<j>x:j-=1
    y=Q<<j
    if upper:
        t=ceil((x-y)*Q,x+y)
        a=up(t,t)
        v=2*Q
        for i in range(9,-1,-1):
            v=ceil(Q,2*i+1)+up(a,v)
        return j*693147180559946+2*up(t,v)
    t=(x-y)*Q//(x+y)
    a=down(t,t)
    v=0
    for i in range(9,-1,-1):
        v=Q//(2*i+1)+down(a,v)
    return j*693147180559945+2*down(t,v)

@cache
def c_high(z):
    t=inv_exp_up(z)
    return log_bound(ceil(Q*(Q+t),Q-t),True)
@cache
def c_low(z):
    t=inv_exp_down(z)
    return log_bound(Q*(Q+t)//(Q-t))
@cache
def sinc_sq(z):
    # sinc(z/2)^2 up to 2*pi, zero afterwards
    if z>=628318*Q//100000:return 0
    t=z*z
    u=4*Q*Q
    v=sum((-t)**i*u**(7-i)*(factorial(15)//factorial(2*i+1)) for i in range(8))
    r=max(0,v*Q//(u**7*factorial(15)))
    return r*r//Q

@cache
def numerator(b,p,J):
    return ceil(sum(c_high(p*(J*Q-b*i)//(Q*J)) for i in range(1,J+1)),J)

@cache
def shape(a,b,J):
    M=max(52*Q,260*a)
    f=Q-ceil(4*Q*Q,M)
    # Upper bound for the cap is used to pack the longer prefix.
    cap=ceil(Q*Q,a)-Q if a else Q
    L=min(f,cap)
    res=[]
    for n in (L,f-L):
        if n:
            res.append((n,[up(b,ceil(n*i,J)+ceil(Q**2,M)) for i in range(1,J+1)]))
    return res

@cache
def shape2(a,b,l,J):
    if not a:return ()
    M=max(52*Q,260*a)
    D=ceil(Q**3,a*l)
    f=Q-ceil(4*Q**2,M)-2*D
    if f<=0:return ()
    L=min(f,ceil(Q*Q,a)-Q-D)
    assert L>0
    res=[]
    for n in (L,f-L):
        if n:
            res.append((n,[up(b,D+ceil(n*i,J)+ceil(Q**2,M)) for i in range(1,J+1)]))
    return res

@cache
def abel(a,b,q,l,J):
    res=0
    for n,v in shape2(a,b,l,J):
        res+=n*sum(c_low(up(q,t)) for t in v)
    return res//(2*J*Q)

lam=cache(lam_low)
def initial(a,b,q,l,h,J):
    res=0
    u=l*l*Q//(q*q)
    for n,v in shape(a,b,J):
        s=0
        for t in v:
            sq=sinc_sq(up(h,t))
            if not sq:break
            w=lam(up(q,t))
            s+=log_bound(Q+down(down(u,w),sq))
        res+=n*s
    return res//(2*J*Q)

def needed(a,p,h,strip):
    M=max(52*Q,260*a)
    U=h
    if h is None:
        assert a>0
        U=ceil(31416*M*Q,10000*a)
    elif a:U=min(h,ceil(31416*M*Q,10000*a))
    factor=upper_root(Q+ceil(U*U*Q,p*p))
    cut=h is not None and (not a or h*a*10000<=31416*M*Q)
    if strip:
        vmax=min(ceil(Q,12),ceil(Q-a+ceil(a*a,3*Q)+5*Q//1000,12))
        num=ceil(U*U,Q)+4001*Q//1000
        mult=max(20*Q,U)
        if a:mult=min(mult,ceil(Q*Q,a))
        bound=ceil(M**2*upper_root(ceil(M,12))*mult*num*upper_root(num),12*Q**5)
        return 2*vmax,max((5 if cut else 15)*Q//2,log_bound(up(factor,bound),True))
    size=min(upper_root(ceil(M,12)),ceil(Q*upper_root(M+2*Q),p))
    bound=ceil((3 if p>=3*Q else 5)*size*(2*Q+ceil(16*Q**2,p))*U**3,Q**4*4**3)
    return 0,max((1 if cut else 11)*Q//2,log_bound(up(factor,bound),True))

stats=Counter()
def box(a,b,p,q,l,h,strip,depth=0):
    if p*(Q-b)>6*Q*Q:return
    q=min(q,ceil(6*Q**2,Q-b))
    M=max(52*Q,260*a)
    if a and 2*Q*Q//a+ceil(4*Q**2,M)+1<3*Q:return
    cost,req=needed(a,p,h,strip)
    for J in (32,96,192):
        top=numerator(b,p,J)
        if strip and a:
            mass=max(0,Q//2-ceil(Q**3,a*l)-ceil(Q**2,2*M))
            top-=209*mass//1000
        target=top+cost+ceil(req*Q,M)
        v=abel(a,b,q,l,J)
        if v>=target:
            stats[strip,J,"sines"]+=1
            return
        w=initial(a,b,q,l,h,J) if h is not None else 0
        if w>=target:
            stats[strip,J,"prefix"]+=1
            return
        if J==32 and target-max(v,w)>4*Q//100:break
        if J==96 and target-max(v,w)>Q//100:break
    assert depth<30,(a,b,p,q,l,h,strip,target,v,w)
    # Relative widths for the angle and the scale. Refine alpha near 0 and 1/2.
    aa=(b-a)*Q//min(max(a,Q//20),Q//4)
    zz=(q-p)*2*Q//p
    vv=0 if h is None else (h-l)*Q//l
    if vv>=max(aa,zz):
        mid=(l+h)//2
        box(a,b,p,q,l,mid,strip,depth+1)
        box(a,b,p,q,mid,h,strip,depth+1)
    elif zz>=aa:
        mid=(p+q)//2
        box(a,b,p,mid,l,h,strip,depth+1)
        box(a,b,mid,q,l,h,strip,depth+1)
    else:
        mid=(a+b)//2
        box(a,mid,p,q,l,h,strip,depth+1)
        box(mid,b,p,q,l,h,strip,depth+1)

def run():
    grid=[0,Q//10000,Q//100,Q//50]+[i*Q//40 for i in range(1,27)]+[673*Q//1000]
    for strip in (True,False):
        ts=[2,2] if strip else [2,3,4,6,9,12,19]
        for a,b in zip(grid,grid[1:]):
            M=max(52*Q,260*a)
            angle=ceil(31416*M*Q,10000*a) if a else 10000*Q
            for p,q in zip(ts,ts[1:]):
                l=4*Q
                while l<angle:
                    h=min(angle,l*2)
                    box(a,b,p*Q,q*Q,l,h,strip)
                    l=h
                if a:
                    # Last interval goes to infinity. It uses only the Abel bound.
                    box(a,b,p*Q,q*Q,angle,None,strip)
    print('verified boxes',sum(stats.values()))
    for k in sorted(stats):print(k,stats[k])

if __name__=="__main__":run()
