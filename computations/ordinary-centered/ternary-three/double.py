"""Finite coefficients after removing one column from each side of an even base."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ternary-pairs"))
from columns import reference, splits, alternant, parts
assert __debug__


def data(n,lam,r):
    rows=lam[3:]+(0,)*(n-len(lam))
    pos=tuple(t-r for t in rows if t>r)
    neg=tuple(r-t for t in reversed(rows) if t<r)
    return len(pos),len(neg),tuple(t-1 for t in pos if t>1),tuple(t-1 for t in neg if t>1)


@cache
def sites(n,d,h,j,M,Q,P,L,mode):
    if min(h,j,M,Q)<0 or max(h,j)>n or M+Q+h-j+sum(P)-sum(L)>n*d:
        return 0
    if n==0:
        return int(M==Q==sum(P)==sum(L)==0)
    total=0
    for t in range(1,n+1):
        for a,b in ((0,0),(1,0),(0,1),(1,1)):
            if a==b==1 and mode=="no-pairs":
                continue
            if t>min(h if a else n-h,j if b else n-j):
                continue
            sign=1 if t%2 or a==b else -1
            for i,p in splits(P,t):
                for k,l in splits(L,t):
                    cap=d+k-i+b-a
                    for v in range(min(cap,M//t)+1):
                        for u in range(min(cap-v,Q//t)+1):
                            total+=sign*sites(n-t,d,h-t*a,j-t*b,M-t*v,Q-t*u,p,l,mode)
    assert total>=0 and total%n==0
    return total//n


@cache
def correction(P,L):
    # Variables x,u,h,j,P,L with h,j counting the two columns.
    f=Counter()
    for p,s in alternant(P):
        for l,t in alternant(L):
            f[(0,0,0,0)+p+l]+=s*t
    pos=tuple(range(4,4+len(P)))
    neg=tuple(range(4+len(P),4+len(P)+len(L)))
    for i in pos+neg:
        for a in (-1,0,1):
            for key,c in list(f.items()):
                if not c or not key[i]:
                    continue
                w=list(key)
                w[i]-=1
                if a>=0:
                    w[a]+=1 if i in pos else -1
                f[tuple(w)]-=c
        for b in (2,3):
            same=(b==2)==(i in pos)
            for key,c in list(f.items()):
                if not c:
                    continue
                w=list(key)
                for v in range(1,key[i]+1):
                    w[i]-=1
                    w[b]+=1 if same else -1
                    f[tuple(w)]+=(-1)**v*c
    for i in pos:
        for k in neg:
            for key,c in list(f.items()):
                if c and key[i] and key[k]:
                    w=list(key)
                    w[i]-=1
                    w[k]-=1
                    f[tuple(w)]-=c
    out=Counter()
    for key,c in f.items():
        if c:
            p,l=(tuple(sorted((key[i] for i in g),reverse=True)) for g in (pos,neg))
            out[key[:4]+(p,l)]+=c
    return tuple((v,c) for v,c in out.items() if c)


def initial(n,lam,r,mode="full"):
    h,j,p,l=data(n,lam,r)
    M,Q=lam[1]-r,lam[2]-r
    f=Counter()
    for (x,u,i,k,a,b),v in correction(p,l):
        f[M+x,Q+u,h+i,j+k,a,b]+=v
        if mode!="no-root":
            f[M+x,Q+u,h+i-1,j+k-1,a,b]-=v
    return f


def expand(f,axis):
    for i in (-1,0,1):
        for key,v in list(f.items()):
            if not v:
                continue
            w=list(key)
            for j in range(1,key[axis]+1):
                w[axis]-=1
                if i>=0:
                    w[i]+=1 if axis==2 else -1
                f[tuple(w)]+=(-1)**j*v


def answer(lam,n,c,r,mode="full"):
    f=initial(n,lam,r,mode)
    for i,j in ((0,-1),(1,-1),(1,0)):
        for key,v in list(f.items()):
            w=list(key)
            w[i]-=1
            if j>=0:
                w[j]+=1
            f[tuple(w)]-=v
    expand(f,2)
    expand(f,3)
    return sum(v*sites(n,c-r,h,j,M,Q,p,l,"no-pairs" if mode=="no-pairs" else "full")
               for (M,Q,h,j,p,l),v in f.items() if v and min(h,j,M,Q)>=0)


def grid(n,c,r,limit,area=13):
    for lam in parts(n*c):
        if not 3<=len(lam)<=n or lam[2]<=r or sum(lam[2:])>area:
            continue
        h,j,p,l=data(n,lam,r)
        if min(h,j)>=1 and sum(p)+sum(l)<=limit:
            yield lam


def main():
    total=Counter()
    for n,c,r in ((5,5,2),(5,6,2),(6,5,2),(6,6,2),(6,7,2),(5,6,4)):
        count=Counter()
        for lam in grid(n,c,r,3):
            h,j,P,L=data(n,lam,r)
            val=answer(lam,n,c,r)
            assert val==reference(lam,n,c),(n,c,r,lam,val,reference(lam,n,c))
            count["matches"]+=1
            count["positive"]+=val>0
            count["both residual colors"]+=bool(P and L)
            count["equal column lengths"]+=h==j
            count["three occupied lengths"]+=h+j<n-3
            count["negative difference"]+=h<j
            count["positive difference"]+=h>j
            for mode in ("no-pairs","no-root"):
                count["changed with "+mode]+=val!=answer(lam,n,c,r,mode)
        print("n c even",n,c,r,"matches",count["matches"])
        total.update(count)
        sites.cache_clear()
    for k,v in sorted(total.items()):
        print(k,v)
    assert min(total.values())>0


if __name__=='__main__':
    main()
