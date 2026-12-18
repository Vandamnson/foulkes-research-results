"""Exact dimension checks for the three leading pieces and their sum."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import factorial
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'two-anchors'))
from spaces import (chi,classes,parts,cycledata,trace,scalar,centered,mult,counts)
K=20

def join(a,b):
    return tuple(sorted(a+b,reverse=True))

@cache
def free(r,p):
    # Frobenius coefficients of G_r at transverse degree p.
    if r==0:
        return {():F(1)} if p==0 else {}
    if r==1:
        return {c:F(1,z) for c,z in classes(p)} if p>=2 else {}
    assert r==2
    v=Counter()
    for i in range(2,p-1):
        for a,z in classes(i):
            for b,t in classes(p-i):
                v[join(a,b)]+=F(1,2*z*t)
    if p>=4 and p%2==0:
        for a,z in classes(p//2):
            v[tuple(2*x for x in a)]+=F(1,2*z)
    return dict(v)

@cache
def extract(nu,r):
    if r==0:return {nu:1}
    p=sum(nu)
    out={}
    for y in range(p-2*r+1):
        g=free(r,p-y)
        z={b:sum(c*chi(nu,join(a,b)) for a,c in g.items())/h
           for b,h in classes(y)}
        for rho in parts(y,len(nu),nu[0]):
            u=sum(v*chi(rho,b) for b,v in z.items())
            assert int(u)==u and u>=0
            if u:out[rho]=int(u)
    return out

@cache
def series(j,rho,L):
    # Symmetry in j sites by cycle trace.  Center only Y then difference x.
    h=[0]*(K+1)
    for c,num in cycledata(j):
        t=trace(c,rho)*num
        if not t:continue
        for u,v in enumerate(scalar(c,L,K)):h[u]+=v*t
    assert all(z>=0 and z%factorial(j)==0 for z in h)
    return tuple((z-(h[i-1] if i else 0))//factorial(j) for i,z in enumerate(h))

def term(nu,r,j,t,L=K):
    if t<0:return 0
    assert t<=K
    return sum(v*series(j,rho,min(K,L))[t] for rho,v in extract(nu,r).items())

def main():
    st=Counter()
    best=None
    for a in range(6,14):
        for n in [a+1,a+2]:
            for p in range(2,9):
                for nu in parts(p,min(4,a-2),5):
                    w=nu[0]
                    L=a-w-1
                    if w<2 or L<1:continue
                    for t in range(0,7):
                        m=n+t
                        if 2*(m+p)>=a*a:continue
                        hs=[h for h in range(1,n-w-2) if 2*(t+n-w-h)<=h*L]
                        if not hs:continue
                        K0=mult(n,a,m,nu)-mult(n-1,a,m,nu)
                        C0=mult(a,n,m,nu)-mult(a,n-1,m,nu)
                        Z=term(nu,0,a-1,t)
                        assert 0<=C0<=Z and K0>=0
                        st['increment pairs']+=1
                        for h in hs:
                            k=n-w-h
                            raw=tuple(term(nu,r,k-r,t+r,L) for r in range(3))
                            st['negative differences']+=int(min(raw)<0)
                            f=tuple(max(x,0) for x in raw)
                            assert min(f)>=0 and sum(f)<=K0,(a,n,t,nu,h,K0,C0,f)
                            st['scalar site choices']+=1
                            st['strict lower certificates with nonzero cap increment']+=int(sum(f)>Z and C0>0)
                            st['nonzero contributions from each of r=0,1,2']+=int(min(f)>0)
                            st['positive sharp bounds']+=int(K0==sum(f)>0)
                            st['cutoff changes the answer']+=int(any(x!=term(nu,r,k-r,t+r) for r,x in enumerate(raw)))
                            if f[0]<Z and min(f)>0 and sum(f)>Z and C0>0:
                                st['strict bounds requiring correction terms']+=1
                                if best is None or sum(f)>sum(best[-1]):
                                    best=(a,n,m,nu,h,K0,C0,Z,f)
    for key,value in sorted(st.items()):print(key,value)
    print('Example (a,n,m,nu,H,K,C,Z,components)',best)

if __name__=='__main__':main()

