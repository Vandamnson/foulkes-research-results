"""Centered coinvariant character, free presentation and a limit of the comparison."""
from fractions import Fraction as F
from collections import defaultdict
from functools import cache
from math import prod
from front import parts,mul,marked,integrate,chi,schur
from support import classes
assert __debug__

@cache
def trace(rho):
    # Graded S_n-trace on coinvariants in the scalar variables.
    n=sum(rho)
    d=n*(n-1)//2
    p=[1]+[0]*d
    for h in rho:
        for j in range(h,d+1):p[j]+=p[j-h]
    for h in range(1,n+1):
        for j in range(d,h-1,-1):p[j]-=p[j-h]
    assert p[::-1]==[v*(-1)**(n-len(rho)) for v in p]
    return p

@cache
def centered(n,r):
    # Polynomial in q^(-1) with power-sum values in X.
    ans=defaultdict(lambda:defaultdict(F))
    for rho,z in classes(n):
        for k,v in enumerate(trace(rho)):
            if not v:continue
            for tau,w in classes(r):
                val=prod(sum(l for l in rho if j%l==0)-1 for j in tau)
                if val:ans[r+k][tau]+=F(v*val,z*w)
    return ans

@cache
def free(lo,hi,r):
    if hi<lo:return {0:{():1}} if r==0 else {}
    d=defaultdict(lambda:defaultdict(F))
    for j in range(r+1):
        for s,a in free(lo,hi-1,r-j).items():
            for l,b in marked(j,j).items():integrate(d[s+l*hi],mul(a,b))
    return d

def pair(i,h,r,lo):
    v=defaultdict(lambda:defaultdict(F))
    for k in range(r+1):
        for upper,n,sgn in ((i,h,1),(h,i,-1)):
            for u,x in free(lo,upper,k).items():
                for w,y in centered(n,r-k).items():integrate(v[u+w],mul(x,y),sgn)
    return v

def terms(v,r):
    for nu in parts(r):
        for e,x in sorted(v.items()):
            t=sum(chi(nu,rho)*s for rho,s in x.items())
            assert int(t)==t
            if t:yield nu,e,int(t)

def bounds(i,r):
    lo=defaultdict(lambda:defaultdict(F))
    hi=defaultdict(lambda:defaultdict(F))
    for k in range(r+1):
        for j,v in centered(i-1,r-k).items():
            x=mul(v,schur((1,),k) if k else {():1})
            integrate(lo[j+k],x,-1)
            integrate(hi[j+k+(i-1 if k else 0)],x)
    for j,x in centered(i,r).items():
        integrate(lo[j],x)
        integrate(hi[j],x,-1)
    return lo,hi

def prefixes(v,r,equal):
    tab=defaultdict(list)
    for nu,k,s in terms(v,r):tab[nu].append((k,s))
    nonzero=0
    for values in tab.values():
        u=0
        for k,s in reversed(values):
            u+=s
            assert u>=0,(r,values)
            nonzero+=u>0
        if equal:assert u==0
    return nonzero

def checks():
    total=windows=pairs=0
    for i in range(2,8):
        count=0
        for r in range(0,9):
            for values in bounds(i,r):windows+=prefixes(values,r,True)
            for h in range(1,i):pairs+=prefixes(pair(i,h,r,h+1),r,False)
            for nu,k,v in terms(centered(i,r),r):
                assert v>0
                if i==2:assert nu==(r,)*(r>0) and k==r+r%2 and v==1
            # Z_1=1, so the pair compares a free algebra to Z_i.
            for nu,k,v in terms(pair(i,1,r,2),r):
                assert v>0 and nu[0]>=2
                count+=1
        print("index",i,"positive graded relation spaces through degree 8",count)
        total+=count
    print("total",total,"strict cumulative samples",windows,"in pair bounds",pairs)
    for lo in (3,2,1):
        data={(nu,k):v for nu,k,v in terms(pair(3,2,4,lo),4)}
        print("first generator level",lo,"q^-4 s_22 coefficient",data.get(((2,2),4),0))
        assert data[(2,2),4]==-1
    print("two boxes at 3 versus 2",list(terms(pair(3,2,2,3),2)))

if __name__=="__main__": checks()
