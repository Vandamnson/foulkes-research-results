"""Alternating critical extraction in divided monomial bases."""
from itertools import product
from collections import defaultdict
from functools import cache

P=1000003
@cache
def mons(n,d):
    if n==1:return ((d,),)
    return tuple((x,)+a for x in range(d+1) for a in mons(n-1,d-x))
def inputs(n,d,m,wt,first=0):
    W=mons(n,d)
    if m==1:
        if first<len(W) and wt>=W[first]:yield (wt,)
        return
    for i in range(first,len(W)-m+1):
        rem=tuple(w-x for w,x in zip(wt,W[i]))
        if min(rem)>=0:
            for tail in inputs(n,d,m-1,rem,i+1):
                yield (W[i],)+tail
@cache
def outs(g):
    return tuple(g[:i]+(x-1,)+g[i+1:] for i,x in enumerate(g) if x)
def column(C):
    v=defaultdict(int)
    for u in product(*(outs(g) for g in C)):
        if len(set(u))==len(u):
            v[tuple(sorted(u))]+=(-1)**sum(y>x for i,x in enumerate(u) for y in u[:i])
    return {k:x for k,x in v.items() if x}
def binary(wt):
    # Jacobi-Trudi for the rectangle with two equal rows.
    b=sum(wt)//2
    z=[1]+[0]*(b+1)
    for w in wt:
        z=[sum(z[max(0,i-w):i+1]) for i in range(b+2)]
    return z[b]-z[b+1]

def test(n,d,wt):
    assert d>=3 and d%2 and sum(wt)==d*(d+1) and len(wt)==n and n<=d+1
    N=0
    piv={}
    for c in inputs(n,d,d+1,wt):
        N+=1
        v=column(c)
        while v:
            k=max(v)
            if k not in piv:
                t=pow(v[k],-1,P)
                piv[k]={j:x*t%P for j,x in v.items()}
                break
            t=v[k]
            for j,x in piv[k].items():
                u=(v.get(j,0)-t*x)%P
                if u:v[j]=u
                else:v.pop(j,None)
    r=binary(wt)
    f=int(wt==(d,)*(d+1))
    print("letters",n,"d",d,"weight",wt,"columns",N,"rank",len(piv),
          "kernel",N-len(piv),"expected",r,f,flush=True)
    assert N-len(piv)==r+f

if __name__=="__main__":
    print("prime",P)
    for d,w in [(3,(6,6)),(3,(4,4,4)),(3,(3,3,3,3)),
                (5,(15,15)),(5,(10,10,10)),(5,(10,10,9,1))]:
        test(len(w),d,w)
