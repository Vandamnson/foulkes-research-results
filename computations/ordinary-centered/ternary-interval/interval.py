"""Compare the multi-column extraction (7)-(8) with ordinary cycle traces."""
from collections import Counter
from functools import cache
from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-pairs"))
from columns import alternant, reference, splits
assert __debug__


@cache
def sites(n, F, parity, h, M, Q, p, r):
    """Newton recurrence on site count, with both colors of small letters."""
    if min(M,Q,*h)<0 or max(h,default=0)>n or M+Q+sum(h)+sum(p)-sum(r)>n*F:
        return 0
    if n==0:
        return int(not any((M,Q,sum(p),sum(r))))
    ans=0
    for t in range(1,n+1):
        choices=[tuple(j for j in (0,1) if 0<=v-t*j<=n-t) for v in h]
        for indicator in product(*choices):
            new=tuple(sorted((v-t*j for v,j in zip(h,indicator)), reverse=True))
            size=sum(indicator)
            sign=(-1)**((parity+size)*(t-1))
            for i,a in splits(p,t):
                for k,b in splits(r,t):
                    cap=F-size+k-i
                    for v in range(min(cap,M//t)+1):
                        for u in range(min(cap-v,Q//t)+1):
                            ans+=sign*sites(n-t,F,parity,new,M-t*v,Q-t*u,a,b)
    assert ans>=0 and ans%n==0
    return ans//n


def shifted_heights(h):
    # Unlike the small letters, a height can be negative until insertions.
    for p in permutations(range(len(h))):
        parity=sum(i>j for k,i in enumerate(p) for j in p[k+1:])
        yield tuple(v+p[i]-i for i,v in enumerate(h)),(-1)**parity


def factors(vec, i, j, shift, inverse=False):
    # Apply a factor to a counter of residual exponents. Index -1 denotes 1.
    for key,coeff in list(vec.items()):
        if coeff==0 or (key[i]==0 and i>=2):
            continue
        v=list(key)
        for b in range(1,(v[i] if inverse else 1)+1):
            v[i]-=1
            if j>=0:
                v[j]+=shift
            vec[tuple(v)]+=(-1)**b*coeff


@cache
def initial(h,p,r,mode):
    # Variables x,u, then columns, then positive and negative small alphabets.
    f=Counter()
    for a,t in (shifted_heights(h) if mode!="diagonal" else [(h,1)]):
        if mode=="cut-early" and min(a)<0:
            continue
        for b,v in alternant(p):
            for e,z in alternant(r):
                f[(0,0)+a+b+e]+=t*v*z
    Y=range(2,2+len(h))
    P=range(Y.stop,Y.stop+len(p))
    R=range(P.stop,P.stop+len(r))
    for i in (*P,*R):
        for j in (-1,0,1):
            factors(f,i,j,1 if i in P else -1)
        for j in Y:
            factors(f,i,j,1 if i in P else -1,True)
    for i in P:
        for j in R:
            factors(f,i,j,-1)
    return f


@cache
def correction(h,p,r,mode):
    f=initial(h,p,r,mode).copy()
    Y=range(2,2+len(h))
    P=range(Y.stop,Y.stop+len(p))
    R=range(P.stop,P.stop+len(r))
    for i,j in ((0,-1),(1,-1),(1,0)):
        factors(f,i,j,1)
    if mode!="no-leading":
        for i in Y:
            for j in (-1,0,1):
                factors(f,i,j,1,True)
    out=Counter()
    for key,value in f.items():
        if value and min(key[2:])>=0:
            a,b,e=(tuple(sorted((key[i] for i in g),reverse=True)) for g in (Y,P,R))
            out[key[:2]+(a,b,e)]+=value
    return [(v,t) for v,t in out.items() if t]


def answer(lam,n,f,c,m,mode="all"):
    A,B,q,*rows=lam+(0,)*(n-len(lam))
    assert A>=B>=q>=c+m and sum(lam)==n*f and len(lam)<=n
    h=tuple(sum(v>=c+j for v in rows) for j in range(1,m+1))
    p=tuple(v-c-m for v in rows if v>c+m)
    r=tuple(c-v for v in reversed(rows) if v<c)
    ans=sum(t*sites(n,f-c,c%2,g,B-c+a,q-c+b,y,z)
            for (a,b,g,y,z),t in correction(h,p,r,mode))
    return ans,h,p,r


def main():
    totals=Counter()
    example=(13,4,4,4)
    assert reference(example,5,5)==answer(example,5,5,0,3)[0]==2
    assert answer(example,5,5,0,3,"cut-early")[0]==3
    for n,f in ((4,6),(5,5),(5,6),(6,5),(6,6)):
        size=0
        for c in (0,1,2):
            for m in (2,3):
                for rows in ((2,),(3,),(4,),(3,2),(3,1),(4,2),(4,1),(4,3),(2,2),(3,3),
                             (3,2,1),(4,2,1),(4,3,1),(4,3,2),(3,3,2),(4,4,1),(5,)):
                    if len(rows)>n-3 or rows[0]<c+m or sum(rows)+rows[0]>13:
                        continue
                    for q in range(rows[0],min(13-sum(rows),rows[0]+1)+1):
                        for B in range(q,q+3):
                            A=n*f-B-q-sum(rows)
                            if A<B:
                                continue
                            lam=(A,B,q)+rows
                            got,h,p,r=answer(lam,n,f,c,m)
                            want=reference(lam,n,f)
                            assert got==want,(n,f,c,m,lam,got,want)
                            size+=1
                            totals["values"]+=1
                            totals["positive"]+=got>0
                            totals["base "+str(c)]+=1
                            totals["columns "+str(m)]+=1
                            totals["both small colors"]+=bool(p and r)
                            totals["tied heights"]+=len(set(h))<len(h)
                            totals["three distinct heights"]+=len(set(h))==3
                            for mode in ("diagonal","no-leading"):
                                totals["changed with "+mode]+=answer(lam,n,f,c,m,mode)[0]!=want
        print("n f",n,f,"matches",size)
        sites.cache_clear()
    for k,v in sorted(totals.items()):
        print(k,v)
    assert min(totals.values())>0


if __name__=="__main__":
    main()
