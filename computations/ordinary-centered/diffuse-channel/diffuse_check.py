#!/usr/bin/env python3
"""Checks of the local isometries and compression formulas in Operators.md.

Normalized monomial coordinates, deterministic floating-point tests.
Finite examples are scaled to exercise both branches, not asymptotic ones.
"""

from collections import defaultdict
from itertools import product
from functools import lru_cache
from math import acos,sqrt
from cmath import exp as phase

def isometry(T,r,K=40):
    q=1-r/2
    C=sqrt(1-K*r*r*T*T)
    rows=[]
    for t in range(T+1):
        u1=C*q**t
        u0=sqrt(r*t)/u1
        P=1-u0*u0-u1*u1
        assert P>0
        if not t:
            u4,u6=sqrt(P),0.
        else:
            v=rows[-1]
            a=sqrt(t+3)*v[4]
            b=sqrt(t+5)*v[6]
            D=sqrt(t)*C*C*q-sqrt(t)*v[1]*u1-sqrt(t-1)*v[0]*u0
            scale=a*a+b*b
            R=sqrt(P-D*D/scale)/sqrt(scale)
            u4=D*a/scale-R*b
            u6=D*b/scale+R*a
        rows.append({0:u0,1:u1,4:u4,6:u6})
    return rows

def V(u):
    # Two old deficits, y, z and an unmodified spectator.
    return {(i,j,t,0,1):{(i,j,t+b-1,b,1):v for b,v in row.items() if v}
            for i,j in product(range(4),repeat=2) for t,row in enumerate(u)}


@lru_cache(None)
def branch_phase(t,k,sign):
    if not t:
        return 1.
    u,v=sqrt(t+k),sqrt(t+k+2)
    if sign:
        u,v=v,u
    c=(4*t+u*u-v*v)/(4*sqrt(t)*u)
    return branch_phase(t-1,k,sign)*phase(1j*(-1 if sign else 1)*acos(c))

def U(basis,p):
    out={}
    for w in sorted(basis):
        i,j,t,b,c=w
        row={w:sqrt(1-p*(i+j))}
        for idx,x in enumerate((i,j)):
            if not x:
                continue
            q=9+4*(idx+2*(0,1,4,6).index(b))
            for sign in (0,1):
                growth=q-b-1
                weight=(i-(idx==0),j-(idx==1),t+growth+2*sign,q+2*sign,c)
                row[weight]=sqrt(p*x/2)*branch_phase(t,growth,sign)
                assert i+j+b-t==weight[0]+weight[1]+weight[3]-weight[2]
        out[w]=row
    return out

def invert(M):
    inv={}
    for x,row in M.items():
        assert abs(sum(abs(v)**2 for v in row.values())-1)<1e-12
        for y,v in row.items():
            assert y not in inv
            inv[y]=(x,v.conjugate())
    return inv

def apply(w,args):
    f=1.
    y=list(w)
    for i in args:
        k=abs(i)-1
        if i<0:
            if not y[k]:
                return w,0.
            f*=sqrt(y[k])
            y[k]-=1
        else:
            y[k]+=1
            f*=sqrt(y[k])
    return tuple(y),f


def check(M,inv,input0,ops,target_ops,weight):
    actual=defaultdict(complex)
    for w,d in M[input0].items():
        x,f=apply(w,ops)
        if x in inv and f:
            out,e=inv[x]
            actual[out]+=d*f*e
    u,g=apply(input0,target_ops)
    if u in M:
        actual[u]-=g*weight
    scale=max((abs(v) for v in actual.values()),default=0.)
    assert scale<1e-11,(input0,ops,dict(actual))
    return scale

def tests():
    counts=0
    err=0
    for T in (2,4,8,16,32,48):
        for alpha in (1,5,10):
            r=alpha/(1000*T*T)
            V0=V(isometry(T,r))
            inv=invert(V0)
            q=1-r/2
            p=1/(100+T)
            for w in V0:
                for ops,tops,v in [
                    ((-3,),(-3,),q*(1-40*r*r*T*T)),
                    ((4,),(-3,),sqrt(r)/q),
                    ((-3,-4),(),sqrt(r)*w[2]),
                    ((-1,4),(-1,-3),sqrt(r)/q),
                    ((-2,4),(-2,-3),sqrt(r)/q),
                ]:
                    err=max(err,check(V0,inv,w,ops,tops,v))
                    counts+=1
            M=U(inv,p)
            inv1=invert(M)
            for w in M:
                x=sum(w[:2])
                coefficient=sqrt((1-p*x)*(1-p*(x-1)))+p*(x-1)
                for ops,v in [
                    ((-3,),1.),
                    ((-1,2),1-p),
                    ((-2,1),1-p),
                    ((-1,-3),coefficient),
                    ((-2,),coefficient),
                ]:
                    err=max(err,check(M,inv1,w,ops,ops,v))
                    counts+=1


                d=(0,1,4,6).index(w[3])
                increase=p*sum(xi*(9+4*(i+2*d)-w[3]) for i,xi in enumerate(w[:2]))
                err=max(err,check(M,inv1,w,(-3,3),(),w[2]+increase))
                counts+=1
    print("local compression tests",counts)
    print("maximum absolute error",format(err,".2e"))

if __name__=="__main__":
    tests()
