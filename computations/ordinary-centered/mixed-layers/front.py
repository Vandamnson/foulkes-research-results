"""The positive leading term in the mixed comparison. Exact Schur arithmetic."""
from collections import defaultdict
from functools import cache
from pathlib import Path
import sys
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"linear-area"))
from support import schur, mul, chi, parts, partitions
assert __debug__

def integrate(into,term,sign=1):
    for tau,v in term.items():
        into[tau]+=sign*v

def coeff(data,nu):
    t=sum(chi(nu,r)*w for r,w in data.items())
    assert t==int(t) and t>=0,(t,nu)
    return int(t)

@cache
def marked(n,top):
    # h_k[H_+] of total degree n, generator sizes at most top
    if not n:return {0:{():1}}
    if not top:return {}
    if top>n:return marked(n,n)
    data=defaultdict(lambda:defaultdict(int))
    for i in range(n//top+1):
        p=schur((i,) if i else (),top)
        for k,s in marked(n-i*top,top-1).items():
            integrate(data[k+i],mul(p,s))
    return data

@cache
def relations(n):
    d={}
    for k,part in marked(n,n).items():
        p=defaultdict(int,part)
        if k==(n+1)//2:
            integrate(p,schur((1,),n),-1)
        for nu in parts(n):
            t=coeff(p,nu)
            if nu[0]==1:assert not t
            if k==n and n>=2:assert t==int(nu==(n,))
        if any(p.values()):d[k]=p
    return d

@cache
def marked_product(n):
    d=defaultdict(lambda:defaultdict(int))
    for t in range(2,n+1):
        for k,v in relations(t).items():
            for l,u in marked(n-t,n-t).items():
                integrate(d[2*k+l],mul(v,u))
    return d

@cache
def principal(n,top):
    if not n:return [(0,(),{():1})]
    if not top:return []
    if top>n:return principal(n,n)
    out=[]
    for m in range(n//top+1):
        for rho in parts(m):
            extra=m*(top==1)+sum(j*v for j,v in enumerate(rho))
            hooks=tuple(y-j+sum(z>=j+1 for z in rho[k+1:])
                        for k,y in enumerate(rho) for j in range(y))
            for d,h,s in principal(n-m*top,top-1):
                out.append((d+extra,tuple(sorted(h+hooks)),mul(schur(rho,top),s)))
    return out

@cache
def data(n):
    table=defaultdict(lambda:defaultdict(int))
    for m in range(2,n+1):
        for k,part in marked_product(m).items():
            for d,h,s in principal(n-m,n-m):
                integrate(table[d-k,h],mul(part,s))
    out={}
    for nu in parts(n):
        vals={key:t for key,v in table.items() if (t:=coeff(v,nu))}
        assert bool(vals)==(nu[0]>=2)
        if vals:
            first=min(e for e,_ in vals)
            assert first>=-2*n
            assert (first==-2*n)==(nu==(n,))
            if n>2:assert any(e==first+1 or (e==first and hooks) for e,hooks in vals)
            else:assert vals=={(-4,()):1}
        out[nu]=vals
    return out

def lead(a,b,B,vals):
    u=B-2*a-b+1
    return sum(v*partitions(b-a,hooks,u-i)[u-i] for (i,hooks),v in vals.items() if u>=i)

if __name__=="__main__":
    tot=0
    for n in range(2,12):
        vals=data(n)
        samples=[]
        for nu,t in vals.items():
            if not t:continue
            start=min(i for i,_ in t)
            k=sum(u for (i,h),u in t.items() if i==start)
            tot+=1
            if nu==(n,) or nu[0]==2 and len(nu) in [n-1,(n+1)//2]:
                samples.append((nu,start,k))
        print("size",n,"noncolumns",len(vals)-1,"examples (shape, shift, value)",samples,flush=True)
    print("noncolumn checks",tot)
