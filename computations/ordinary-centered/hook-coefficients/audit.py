"""Checks against the definition of a descent, original binary products and rational bounds."""
from functools import cache
from fractions import Fraction as F
from math import factorial
from collections import Counter
from check import original
from narrow import roots,value
from directed import Q,exp_down,exp_up,lam_high,lam_low
from outside import log_bound,sinc_sq

@cache
def tableaux(shape):
    # Distribution by last row and major index, via the last box.
    if not shape:return Counter({(-1,0):1})
    n=sum(shape)
    dist=Counter()
    for i,a in enumerate(shape):
        if i+1<len(shape) and shape[i+1]==a:continue
        p=shape[:i]+((a-1,) if a>=2 else ())+shape[i+1:]
        for (j,k),mult in tableaux(p).items():
            dist[i,k+(n-1 if i>j else 0)]+=mult
    return dist

def major():
    n=0
    for N in range(11,25):
        for t in range(3,N-7):
            for x in range(3,(N-t)//2):
                y=N-1-t-x
                shape=(y,x+1)+(1,)*t
                base=sum(i*a for i,a in enumerate(shape))
                D=x*y+y-x-1+t*(x+y-1)
                seq=[0]*(D+1)
                for (j,k),mult in tableaux(shape).items():
                    assert 0<=k-base<=D
                    seq[k-base]+=mult
                assert seq==seq[::-1] and seq[:D//2+1]==original(t,x,y)
                n+=1
    print("tableau comparisons through size 24",n)

def partial():
    n=0
    for mode in (0,1):
        for m in range(7,30):
            x=3+(m-7)//3
            B=m-1-x
            b=list(range(1,x+1))+list(range(1,B+1))
            if mode:
                if B<=x:continue
                b.remove(B-x)
            else:b.append(m)
            p,e,q=roots(b)
            vals=[1]+[0]*700
            for a in b:
                for j in range(a,len(vals)):vals[j]+=vals[j-a]
            for j,v in enumerate(vals):
                assert abs((v-(vals[j-1] if j else 0))*q-value(p,j))<=value(e,j)
                n+=1
    print("partial fraction comparisons",n)

def boundary():
    cases=[(25,3,372),(26,3,371),(372,3,25),(371,3,26),
           (369,3,28),(3,197,200),(133,133,134),(134,132,135)]
    count=0
    for t,x,y in cases:
        c=original(t,x,y)
        assert c[0]==1 and all(a<=b for a,b in zip(c,c[1:]))
        count+=len(c)
    print("boundary samples",len(cases),"coefficients",count)

def arithmetic():
    # Higher order rational series, independent of the fixed precision routines.
    n=0
    for j in (1,5,10,100,400,1000,1500,3000,4000,6000,10000,16000,18000,20000):
        z=F(j,1000)
        u=int(z*Q)
        lo=sum(z**k/factorial(k) for k in range(120))
        hi=lo+2*z**120/factorial(120)
        assert exp_down(u)<=Q*lo<=Q*hi<=exp_up(u)
        assert lam_low(u)<=Q*z*z/(hi+1/lo-2)
        assert lam_high(u)>=Q*z*z/(lo+1/hi-2)
        if z<=6:
            s=sum((-1)**k*(z/2)**(2*k)/factorial(2*k+1) for k in range(20))
            assert sinc_sq(u)<=Q*s*s
        x=Q+u
        t=F(x-Q,x+Q)
        v=2*sum(t**k/k for k in range(1,501,2))
        assert log_bound(x)<=Q*v<=Q*(v+2*t**501/(1-t*t))<=log_bound(x,True)
        n+=1
    print("rational function samples",n)

if __name__=="__main__":
    major()
    partial()
    boundary()
    arithmetic()
