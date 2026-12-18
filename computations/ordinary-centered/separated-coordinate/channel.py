"""Exact rational checks for Sections 5 and 6.  The last slot is g."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations
from random import Random

def powers(i,L,W):
    R=L**3
    t,s=divmod(i,R)
    u=max(0,s-R+L+1)
    v=t*(R+L+W)+s
    # Tangent half-angle parametrization. These are amplitudes.
    d=L**2+u**2
    out={}
    if u<L:out[v]=F(L**2-u**2,d)
    if u:out[v+L+W]=F(2*L*u,d)
    assert sum(x*x for x in out.values())==1
    return out

def check_step(i,L,W):
    R=L**3
    now,nxt=powers(i,L,W),powers(i+1,L,W)
    dot=F(0)
    for v,x in now.items():
        assert i<=v and (v-i)*R<=4*L*i
        if v+1 in nxt:
            # Bound the irrational weight between rational endpoints.
            assert 1<=F(v+1,i+1)<=(1+F(4*L,R))**2
            dot+=x*nxt[v+1]
    assert 1-F(2,L**2)<=dot<=1
    assert 1-F(10,L**2)<=dot and dot*(1+F(4*L,R))<=1+F(10,L**2)

def images(v,L,p):
    k=len(v)
    R,W=L**3,32*k
    a,i=v[:-1],v[-1]
    out={a+(t,):(1-(k-1)*p)*x*x for t,x in powers(i,L,W).items()}
    for j,x in enumerate(a):
        l,r=divmod(x,4)
        for b,weight in enumerate((4-r,r)):
            if not weight:continue
            t=i*(R+L+W)+R+2+2*(8*j+2*r+b)
            w=a[:j]+(2*(l+b),)+a[j+1:]+(t,)
            assert w not in out
            out[w]=p*weight/4
    assert sum(out.values())==1
    return out

def decode(w,L):
    R,W=L**3,32*len(w)
    t,s=divmod(w[-1],R+L+W)
    if s<R-1:return w[:-1]+(t*R+s,)
    if s>=R+W:return w[:-1]+(t*R+s-L-W,)
    tag=s-R-2
    if tag<0 or tag%2:return
    j,z=divmod(tag//2,8)
    if j>=len(w)-1 or w[j]%2:return
    r,b=divmod(z,2)
    l=w[j]//2-b
    if l<0 or b and not r:return
    return w[:j]+(4*l+r,)+w[j+1:-1]+(t,)

def move(w,a,b):
    return tuple(x+(j==a)-(j==b) for j,x in enumerate(w))

def checks(k,L,p,steps):
    R,W,n=L**3,32*k,k-1
    assert W<=L and R>=L+W
    rng=Random(1800+k)
    pairs=list(permutations(range(k),2))
    outputs=transfers=mixed=0
    for idx,i in enumerate(steps):
        check_step(i,L,W)
        v=tuple((idx+3*j)%12 if idx%3 else rng.randrange(64) for j in range(n))+(i,)
        out=images(v,L,p)
        outputs+=len(out)
        diag=[F(0)]*k
        hits=defaultdict(F)
        dots=defaultdict(F)
        for w,P in out.items():
            assert decode(w,L)==v and w[-1]>=i
            assert sum(w)<=sum(v)+1+2*R*(sum(v)+1)
            assert sum(v)<3 or sum(w)>=3
            for a in range(k):diag[a]+=w[a]*P
            for a,b in pairs:
                if not w[b]:continue
                transfers+=1
                dest=move(w,a,b)
                u=decode(dest,L)
                if u is None:continue
                assert v[b] and u==move(v,a,b)
                if max(a,b)<n:
                    assert images(u,L,p)[dest]==P
                    assert (w[a]+1)*w[b]==(v[a]+1)*v[b]
                    hits[a,b]+=P
                else:
                    mixed+=1
                    x=powers(i,L,W)[w[-1]]
                    y=powers(u[-1],L,W)[dest[-1]]
                    assert P==(1-n*p)*x*x and images(u,L,p)[dest]==(1-n*p)*y*y
                    f=F((w[a]+1)*w[b],(v[a]+1)*v[b])
                    assert 1<=f<=(1+F(4*L,R))**2
                    dots[a,b]+=x*y
        assert diag[:-1]==[(1-p/2)*x for x in v[:-1]]
        assert i<=diag[-1]<=i+F(4*L*i,R)+2*n*p*R*(i+1)
        for a,b in pairs:
            if max(a,b)<n:assert hits[a,b]==(1-2*p if v[b] else 0)
            elif v[b]:assert 1-F(2,L**2)<=dots[a,b]<=1
            else:assert not dots[a,b]
    return len(steps),outputs,transfers,mixed

if __name__=='__main__':
    print('k L inputs outputs generator-moves returning-mixed-moves')
    for k,L in [(2,64),(3,128),(5,160),(8,256)]:
        R=L**3
        steps=[t*R+s for t in (0,1,3,100003)
               for s in [0,1,2,R//2,*range(R-L-3,R)]]
        print(k,L,*checks(k,L,F(1,L**4),steps),flush=True)
    # True parameter scales as well as small complete ramps.
    for k,B in [(2,4096),(4,4097),(9,8192)]:
        L=B**30
        R=L**3
        steps=[t*R+s for t in (0,1,9,B**107)
               for s in [0,1,2,R//2,R-L-2,R-L-1,R-L,R-L+1,R-L//2,R-2,R-1]]
        print(k,'B^30 at B='+str(B),*checks(k,L,F(1,B**100),steps),flush=True)
