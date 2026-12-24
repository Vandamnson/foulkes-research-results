"""Expand by number of permutation fixed sites, using integer factorial weights."""
from collections import Counter
from functools import cache
from math import factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ternary-deviations"))
from exact import reference, splits, correction, alternant
from cluster import parts
assert __debug__


@cache
def rows(m,p):
    f=Counter()
    for t,c in alternant(p):
        f[(m,)+t]+=c
    for i,j in [(0,-1)]+[(v,t) for v in range(1,len(p)+1) for t in (-1,0)]:
        for key,c in list(f.items()):
            w=list(key)
            w[i]-=1
            if j>=0:
                w[j]+=1
            if min(w[1:],default=0)>=0:
                f[tuple(w)]-=c
    out=Counter()
    for key,c in f.items():
        if min(key)>=0:
            out[key[0],0,tuple(sorted(key[1:],reverse=True)),()]+=c
    return tuple((a,b) for a,b in out.items() if b)


@cache
def profile(n,d,m,q,p,h,gain):
    if n==0:
        return (int(m==q==sum(p)==sum(h)==0),)
    if m+q+sum(p)-sum(h)>n*d:
        return (0,)*(n+1)
    out=[0]*(n+1)
    for t in range(1,n+1):
        w=factorial(n-1)//factorial(n-t)
        if gain:
            # At every cycle length remove the scalar unit by log(1-Z).
            # Even at t=1 this subtraction does not count as a fixed site.
            for l,b in enumerate(profile(n-t,d,m,q,p,h,gain)):
                out[l]-=w*b
        for i,a in splits(p,t):
            for j,b in splits(h,t):
                cap=d+j-i
                for v in range(min(cap,m//t)+1):
                    for u in range(min(cap-v,q//t)+1):
                        prev=profile(n-t,d,m-t*v,q-t*u,a,b,gain)
                        for l,c in enumerate(prev):
                            out[l+int(t==1)]+=w*c
    return tuple(out)


def coefficients(lam,n,c,r,k,gain):
    assert not gain or r==0
    gamma=tuple(i-r for i in lam[k+1:] if i>r)
    eta=tuple(r-i for i in reversed(lam[k+1:]+(0,)*(n-len(lam))) if i<r)
    keys=correction(lam[1]-r,lam[2]-r,gamma,eta,True) if k==2 else rows(lam[1],gamma)
    result=[0]*(n+1)
    for mon,w in keys:
        v=profile(n,c-r,*mon,gain)
        for l,b in enumerate(v):
            result[l]+=b*w
    assert sum(result)%factorial(n)==0
    return sum(result)//factorial(n),tuple(result)


def grid(n,c,r,k,limit):
    for lam in parts(n*c):
        if len(lam)>n or len(lam)<k+1 or lam[k]<=r or sum(lam[2:])>limit:
            continue
        if r>0:
            dev=sum(abs(v-r) for v in lam[3:])+r*(n-len(lam))
            if dev>4:
                continue
        yield lam


def main():
    count=Counter()
    example=None
    for n,c,r,k,limit in ((4,5,0,1,8),(5,5,0,1,8),(5,5,0,2,9),
                           (6,5,0,2,8),(5,5,2,2,11),(6,5,2,2,12),(5,6,4,2,13)):
        old=count["ordinary"]
        for lam in grid(n,c,r,k,limit):
            v,f=coefficients(lam,n,c,r,k,False)
            assert v==reference(lam,n,c),(n,c,r,k,lam,v)
            count["ordinary"]+=1
            count["ordinary positive"]+=v>0
            count["signed profile"]+=min(f)<0
            count["both colors"]+=r>0 and lam[3:4]>(r,) and (len(lam)<n or lam[-1]<r)
            if not r and len(lam)<n and lam[0]>=lam[1]+c:
                prev=(lam[0]-c,)+lam[1:]
                g,q=coefficients(lam,n,c,r,k,True)
                assert g==v-reference(prev,n-1,c)>=0
                count["unit removed"]+=1
                count["positive gain"]+=g>0
                if g and min(q)<0 and example is None:
                    example=n,c,k,lam,g,q
        print("n c base k",n,c,r,k,"ordinary",count["ordinary"]-old)
        profile.cache_clear()
    for key in sorted(count):
        print(key,count[key])
    print("signed gain example, n c k lambda gain factorial profile",*example)
    assert min(count.values())>0


if __name__=='__main__':
    main()
