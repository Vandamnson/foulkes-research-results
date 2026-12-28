"""Exact two-orientation cycle sums as a function of the two cap weights."""
from fractions import Fraction as F
from functools import cache
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-asymptotics"))
from operators import chi, parts, classes, full_weyl

assert __debug__

def joined(a,b):
    return tuple(sorted(a+b, reverse=True))

def cycle(p,q,u,v):
    # Coefficient of transverse degree p in the cross factors times the site series.
    @cache
    def block(n):
        vals=[]
        for k in range(1,n+1):
            if n%k: continue
            h=n//k
            c=(1-u**k*q**(-k*(h-1)))/((1-q**k)*k)
            for rho,z in classes(h):
                vals.append((tuple(k*x for x in rho),k,c/z))
        return vals
    @cache
    def fixed(n,l):
        if not l: return {((),0):F(1)} if n==0 else {}
        val={}
        for s in range(1,n-l+2):
            for rho,k,f in block(s):
                for (tau,m),w in fixed(n-s,l-1).items():
                    key=(joined(rho,tau),k+m)
                    val[key]=val.get(key,0)+w*f
        return val
    P=[F(1)]
    for j in range(p):
        P.append(P[-1]*(1-v*q**(-j))/(1-u*v*q**(-j)))
    out={rho:F(0) for rho in parts(p)}
    for e in range(p+1):
        for l in range(p-e+1):
            for (tau,m),w in fixed(p-e,l).items():
                for rho,z in classes(e):
                    f=F((-1)**len(rho))*prod(1+q**(-k) for k in rho)/z
                    out[joined(tau,rho)] += w*f*P[m]/factorial(l)
    return {nu:sum(chi(nu,rho)*t for rho,t in out.items()) for nu in parts(p)}

def gaussian(a,b,q):
    return prod((1-q**(b+k))/(1-q**k) for k in range(1,a+1))

def tests():
    direct=cancel=shifts=0
    for a,b,q,limit in [(6,7,F(3,4),4),(8,12,F(5,6),5),(9,18,F(7,8),4),
                         (24,51,F(15,16),4),(40,41,F(40,41),4)]:
        u,v=q**a,q**b
        g=gaussian(a,b,q)
        for p in range(2,limit+1):
            xy=cycle(p,q,u,v)
            yx=cycle(p,q,v,u)
            lo=cycle(p,q,u,v/q)
            rev=cycle(p,q,v/q,u)
            sign=(1,)*p
            for w in (F(7,11),v,v/q,v*(1+q)/2):
                assert cycle(p,q,u,w)[sign]==cycle(p,q,w,u)[sign]
                cancel+=1
            for nu in xy:
                v0=xy[nu]-yx[nu]
                v1=lo[nu]-rev[nu]
                inc=v0-v1*(1-v)/(1-u*v)
                if a<=9:
                    assert g*xy[nu]==full_weyl(b,a,nu,q)
                    assert g*yx[nu]==full_weyl(a,b,nu,q)
                    assert g*inc==(full_weyl(b,a,nu,q)-full_weyl(a,b,nu,q)
                                 -full_weyl(b-1,a,nu,q)+full_weyl(a,b-1,nu,q))
                    direct+=1
                if nu!=sign:
                    assert v0>0
                    R=inc/(v*v0)
                    if b==a+1: assert R==1/v
                    assert R>0
                    shifts+=1
        print("exact cycle identities",(a,b,q), "through",limit)
    print("Weyl triples",direct,"column cancellations",cancel,
          "positive consecutive ratios",shifts)
    for a,b in [(20,60),(40,120),(80,240),(80,800),(80,1600)]:
        q=F(a-1,a)
        u,v=q**a,q**b
        def value(z):
            return cycle(3,q,u,z)[(3,)]-cycle(3,q,z,u)[(3,)]
        ratio=(1-(1-v)/(1-u*v)*value(v/q)/value(v))/v
        scale=(1-u)/(1-u*v)
        assert 4 < a*(ratio/scale-1) < 8
        print("normalized ratio",a,b,"%.7f"%float(ratio/scale))
if __name__=="__main__":
    tests()
