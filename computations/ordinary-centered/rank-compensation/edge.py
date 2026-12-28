"""Scalar test at the exceptions to the moment estimate."""
from collections import Counter
from functools import cache
from itertools import permutations,combinations
import sys
sys.path.insert(0,"../four-splitting")
from partner import pieces,weights,G,wedge
from rank import exceptions, tail, relevant
sys.path.insert(0,"../neighboring-tails")
from neighbors import site, genuine, times

def late(u,w,f,k):
    return not f and (k,u-w) in ((0,1),(1,3))

@cache
def singles(d,a,b,c,l):
    h=Counter({0:1})
    for p in (G(d-1,a),G(d-1,b),G(d-1,c),wedge(d,l)):
        q=Counter()
        for i,t in weights(p):
            for j,x in h.items():q[i+j]+=x*t
        h=q
    return h

@cache
def boundary(d,u,w,f,j):
    # T_d(L+j), leaving G(d-1,v+B) unexpanded.
    alpha=(w+f+j,w+f+j,f+j,j)
    cost=w+2*f-u-2+3*j
    cap=cost+d+1
    assert cap<=8
    poly=Counter()
    for (c,x,y,z,t,e),a in pieces(d,cap).items():
        l=c-cost
        if not 0<=l<=d+1 or y>alpha[1]+2 or z>alpha[2]+1 or t>alpha[3]:continue
        for perm in permutations(range(4)):
            b=alpha[1]-1+perm[1]-y
            h=alpha[2]-2+perm[2]-z
            i=alpha[3]-3+perm[3]-t
            if min(b,h,i)<0:continue
            sign=(-1)**sum(r>s for r,s in combinations(perm,2))
            for r,n in singles(d,b,h,i,l).items():
                poly[alpha[0]+perm[0]-x,e+r]+=sign*a*n
    return {i:x for i,x in poly.items() if x}

@cache
def profile(u,w,f,k):
    # Each entry (e,factors) represents z^e times a product of G(i,v+a).
    H=Counter()
    shift=u+w+f+k+2
    for j in range(k+1):
        for (b,e),x in boundary(4,u,w,f,j).items():
            H[e,((3,b),)]+=(-1)**(k-j)*x
    for (b,e),x in boundary(3,u,w,f,k).items():
        H[e,((2,b),(1,shift))]-=x
    if late(u,w,f,k):
        H[0,((2,shift-1),(1,0))]+=1
    return {i:x for i,x in H.items() if x}

def direct(u,v,w,f,k):
    mu=tail(u,v,w,f)
    s=mu[0]+2+k
    h=site(1,mu,s).copy()
    h.subtract(times(site(0,mu,s),range(-s,s+1,2)))
    for r,x in weights(wedge(s,2)):
        for e,n in site(-1,mu,s).items():
            h[r+e]+=x*n
    return Counter({a:b for a,b in h.items() if b})

def from_profile(u,v,w,f,k):
    h=Counter()
    for (e,factors),x in profile(u,w,f,k).items():
        a=Counter({e:x})
        for i,b in factors:
            q=Counter()
            for r,c in weights(G(i,v+b)):
                for j,n in a.items():q[r+j]+=n*c
            a=q
        h.update(a)
    return Counter({a:b for a,b in h.items() if b})

def scalar(h,s):
    assert genuine(h)
    p=times(h,(-2,2))
    return sum(x*(p[-e]-p[2-e]) for e,x in weights(G(4,s-1)))

def numerator(u,w,f,k):
    # Clear the seven factors with lengths 1,1,2,2,3,3,4.
    shift=u+w+f+k+2
    terms=Counter()
    for (e,factors),x in profile(u,w,f,k).items():
        fac=(*factors,(4,shift-1))
        den=[1,1,1,2,2,3,3,4]
        assert all(a>=-60 for i,a in fac)
        power=e+sum(i*a for i,a in fac)
        p=Counter({(7,power+2):x,(7,power-2):x})
        for i,a in fac:
            for r in range(1,i+1):
                den.remove(r)
                p.subtract({(b-2,c-2*(a+r)):y for (b,c),y in p.items()})
        assert len(den)==1
        p.subtract({(b,c-2*den[0]):y for (b,c),y in p.items()})
        terms.update(p)
    return {t:x for t,x in terms.items() if x}

@cache
def coef():
    p=[1]+[0]*2000
    for i in (1,1,2,2,3,3,4):
        for j in range(i,len(p)):p[j]+=p[j-i]
    return p

def check_ray(u,w,f,k):
    terms=numerator(u,w,f,k)
    def value(v):
        ans=0
        for (i,e),x in terms.items():
            a=i*v+e
            assert a%2==0
            if a>=0:ans+=x*coef()[a//2]
        return ans
    count=0
    for v in range(f%2,60,2):
        if not relevant(u,v,w,f,k):continue
        h=from_profile(u,v,w,f,k)
        assert scalar(h,v+u+w+f+k+2)>=0
        count+=1
    for v in range(60+f%2,84,2):
        for i,e in terms:
            assert (i>0 and i*v+e>=0) or (i<0 and i*v+e<0)
        vs=[value(v+24*j) for j in range(8)]
        if v<62:
            assert vs[0]==scalar(from_profile(u,v,w,f,k),v+u+w+f+k+2)
        while vs:
            assert vs[0]>=0 and (len(vs)>1 or vs[0]==0),(u,w,f,k,v,vs)
            vs=[a-b for b,a in zip(vs,vs[1:])]
    return count

def main():
    finite,rays=exceptions()
    totals=[0,0]
    for z in finite:
        u,v,w,f,k=z
        cost=w+2*f-u+3+3*k
        h=(direct if cost>8 else from_profile)(*z)
        gain=scalar(h,u+v+w+f+k+2)
        assert gain>=0
        totals[cost>8]+=gain
    print("finite scalar gains by extraction",*totals,flush=True)
    for u,w,f,k in rays:
        for v in (0,1,2):
            assert direct(u,v,w,f,k)==from_profile(u,v,w,f,k)
        count=check_ray(u,w,f,k)
        print((u,w,f,k),"short checks",count,"progressions",12,flush=True)

if __name__=="__main__":main()
