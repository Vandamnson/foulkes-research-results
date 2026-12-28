"""Reconstruct the mixed difference from paired terms, also beyond the finite interval."""
from collections import defaultdict
from functools import cache
from math import isqrt
from front import parts,mul,chi,principal,partitions
from steps import mixed,arrays
from coinvariants import pair

assert __debug__

@cache
def components(p,i,h):
    out=defaultdict(lambda:defaultdict(int))
    hooks=tuple(range(2,i))+tuple(range(1,h))
    for r in range(2,p+1):
        for k,v in pair(i,h,r,1).items():
            for u,t,z in principal(p-r,p-r):
                m=mul(v,z)
                for nu in parts(p):
                    t0=sum(chi(nu,rho)*s for rho,s in m.items())
                    assert t0==int(t0)
                    if t0:out[nu][u-k,tuple(sorted(t+hooks))]+=int(t0)
    return out

def levels(a,b,p,L):
    margin=a+b-1-p
    assert margin>0
    e=max(p-a,0)
    for h in range(1,(L+e*(e+1)//2)//margin+1):
        for d in range(1,2*e+3+isqrt(2*L)):
            i=h+d
            delta=i*a+h*(b-1)+d*(d-1)//2
            if delta-i*p>L:continue
            for nu,terms in components(p,i,h).items():
                if nu[0]>a:continue
                values=[0]*(L+1)
                for (w,hooks),c in terms.items():
                    start=delta+w
                    if start>L:continue
                    coeff=partitions(d*(b-a),hooks,L-start)
                    for B in range(max(0,start),L+1):values[B]+=c*coeff[B-start]
                assert min(values)>=0,(a,b,p,i,h,nu,values)
                if any(values):yield i,h,nu,values

def check(a,b,p):
    L=((a-1)*(b-1)-p)//2
    tails=[nu for nu in parts(p) if nu[0]<=a and len(nu)<=4]
    arr=arrays(a,b,tails) if p<a-1 else None
    out={nu:[0]*(L+1) for nu in tails}
    pairs=set()
    for i,h,nu,v in levels(a,b,p,L):
        if nu not in out:continue
        pairs.add((i,h))
        sg=(-1)**(i-h+1)
        for B in range(nu[0],L+1):out[nu][B]+=sg*v[B]
    tests=pos=beyond=0
    for nu,w in out.items():
        for B in range(nu[0],L+1):
            val=arr[nu][B] if arr is not None else mixed(b,a,(B,)+nu)-mixed(a,b,(B,)+nu)
            assert val==w[B],(a,b,nu,B,val,w[B])
            pos+=val>0
            tests+=1
            beyond+=B>3*a+b-3*p
    print((a,b,p),"checked",tests,"positive",pos,"after first correction",beyond,
          "contributing pairs",sorted(pairs),flush=True)

def obstruction():
    a,b,p,B,nu=14,15,2,86,(2,)
    groups=defaultdict(int)
    for i,h,w,v in levels(a,b,p,B):
        if w==nu:groups[h]+=(-1)**(i-h+1)*v[B]
    assert dict(groups)=={1:-44,2:2709}
    value=arrays(a,b,[nu])[nu][B]
    assert value==sum(groups.values())==2665
    print("fixed h at (14,15), B=86, nu=(2,)",sorted(groups.items()),"total",value)

if __name__=="__main__":
    obstruction()
    for item in [(4,6,5),(5,6,6),(5,9,6),(6,8,6),(8,11,4),(11,13,3),
                 (13,17,4),(14,27,3),(16,22,5)]:
        check(*item)
