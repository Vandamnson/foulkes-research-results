"""Two-alphabet Schur recursion at odd consecutive widths. Run in this directory."""
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path
from runpy import run_path
base=Path(__file__).resolve().parents[1]
ch=run_path(str(base/'linear-output'/'characters.py'))
direct=ch['pleth']


def parts(n,L,cap):
    if n==0:
        yield ()
        return
    if L:
        for i in range(min(n,cap),(n-1)//L,-1):
            for v in parts(n-i,L-1,i):
                yield (i,)+v


def tr(x):
    return tuple(sum(j>=i for j in x) for i in range(1,max(x,default=0)+1))


@cache
def horizontal(x,d):
    if not x:return ((),) if d==0 else ()
    if d<0 or d>x[0]:return ()
    if d==0:return (x,)
    if len(x)==1:return ((x[0]-d,),) if x[0]>d else ((),)
    return tuple((x[0]-j,)+v for j in range(min(d,x[0]-x[1])+1)
                 for v in horizontal(x[1:],d-j))


@cache
def chains(x,h):
    if not h:return {x:1}
    T=Counter()
    for y in horizontal(x,h[0]):
        T.update(chains(y,h[1:]))
    return T


@cache
def jt(lam):
    D=Counter()
    for p in permutations(range(len(lam))):
        vals=[x+p[i]-i for i,x in enumerate(lam)]
        if min(vals,default=0)<0:continue
        D[tuple(sorted((x for x in vals if x),reverse=True))]+=(-1)**sum(
                t>u for i,t in enumerate(p) for u in p[i+1:])
    return [(h,s) for h,s in D.items() if s]


@cache
def skew(x,lam,dual):
    small=tr(lam) if dual else lam
    if len(small)>len(x) or any(i>j for i,j in zip(small,x)):return ()
    y=tr(x) if dual else x
    R=Counter()
    for h,s in jt(lam):
        for z,m in chains(y,h).items():R[z]+=m*s
    assert all(v>=0 for v in R.values())
    return tuple((tr(v) if dual else v,k) for v,k in R.items() if k)


@cache
def down(x,j,d):
    if d<0 or j*d>sum(x):return ()
    if not d:return ((x,1),)
    if j==1:return tuple((v,1) for v in horizontal(x,d))
    return tuple(ch['down'](x,j,d))


@cache
def raw(n,x,y):
    if len(x)>n or len(y)>n:return 0
    if not n:return int(not x and not y)
    q=(sum(y)-sum(x))//n
    assert sum(y)-sum(x)==q*n and q in (0,1)
    free=len(y) if q else 1
    if sum(x)<n-free:return 0
    if n==1:return 1
    s=0
    for j in range(1,n+1):
        top=min(sum(x)//j,(sum(x)-n+free+j)//j)
        for d in range(max(0,top+1)):
            left=down(x,j,d)
            if not left:continue
            right=down(y,j,d+q)
            if not right:continue
            for u,p in left:
                if len(u)>n-j:continue
                for v,r in right:
                    if len(v)<=n-j:
                        s+=(-1)**(j-1)*p*r*raw(n-j,u,v)
    assert s>=0 and s%n==0,(n,x,y,s)
    return s//n


def coefficient(n,x,y,q):
    assert sum(y)-sum(x)==q*n
    total=0
    kmax=sum(x)-n+(len(y) if q else 1)
    for k in range(kmax+1):
        for h in parts(k,len(y),len(x)):
            left=skew(x,h,True)
            if not left:continue
            right=skew(y,h,False)
            for u,p in left:
                for v,r in right:total+=(-1)**k*p*r*raw(n,u,v)
    assert total>=0
    return total


def endpoints():
    for b in (3,5,7,9):
        a=b-1
        cnt=pos=ties=0
        for d in (0,1):
            for alpha in parts(2*a-d,a-1,2*a):
                lam=tuple(a+x for x in alpha)+(a,)*(a-1-len(alpha))+((d,) if d else ())
                s=direct(a,b,lam,0)
                z=direct(b,a,lam,0)
                assert z>=s and sum(lam)==a*b
                # Recompute at width b by the mixed formula.
                t=a-1-len(alpha)
                x=tuple(i-1 for i in alpha if i>1)
                y=(b-d,)+(1,)*t
                assert s==coefficient(a,x,y,0)
                assert z==coefficient(b,x,(b,)+y,1)
                cnt+=1
                pos+=s>0
                ties+=s==z
        print('a b',a,b,'labels',cnt,'positive',pos,'ties',ties)


if __name__=='__main__':endpoints()
