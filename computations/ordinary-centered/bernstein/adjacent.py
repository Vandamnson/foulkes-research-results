"""Compute signed Bernstein pieces with power sums and border-strip removal."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'rectangular-cut'))
from stretch import colored,trace,down
from restriction import partitions as pts
from math import factorial


def remove(lam,p):
    for i in range(max(0,-p),len(lam)+1):
        x=lam[i] if i<len(lam) else 0
        if x-i==p:
            return tuple(t+1 for t in lam[:i])+lam[i+1:],(-1)**i
    return None


@cache
def coefficient(lam,n,f,exterior):
    return colored(lam,f,(1,)*n if exterior else (n,))


@cache
def terms(v,f,p):
    ans=Counter()
    for lam,c in hpower({():1},v,f,v,True).items():
        pr=remove(lam,p)
        if pr is None:
            continue
        nu,sign=pr
        ans[nu]+=sign*c
    return {nu:n for nu,n in ans.items() if n}


def hpower(vals,n,f,R,ext=False):
    if n==0:
        return vals
    from stretch import adams
    from newton import power
    hs=[vals]
    for r in range(1,n+1):
        total=Counter()
        for j in range(1,r+1):
            for steps,m in adams(f,j,False):
                temp=hs[r-j]
                for s in steps:
                    nxt=Counter()
                    for lam,k in temp.items():
                        for nu,sign in power(lam,s,R):
                            nxt[nu]+=sign*k
                    temp={nu:k for nu,k in nxt.items() if k}
                for nu,k in temp.items():
                    total[nu]+=m*k*(-1 if ext and j%2==0 else 1)
        denominator=r*factorial(f)
        assert all(k%denominator==0 for k in total.values())
        hs.append({nu:k//denominator for nu,k in total.items() if k})
    return hs[-1]


def piece(b,j):
    ans=Counter()
    for v in range(1,j+1):
        u=j-v
        vals=terms(v,b,b-u)
        if vals:
            for nu,t in hpower(vals,u,b-1,j-1).items():
                ans[nu]+=(-1)**(v-1)*t
    return {nu:k for nu,k in ans.items() if k}


def scan(b):
    R=b-1
    A=Counter()
    for j in range(2,b+1):
        vals=piece(b,j)
        pos=sum(k>0 for k in vals.values())
        neg=sum(k<0 for k in vals.values())
        bad=[(nu,k) for nu,k in vals.items() if k<0]
        print("b,j",b,j,"+ -",pos,neg,"first negatives",sorted(bad)[:2],flush=True)
        for nu,val in hpower(vals,b-j,b,b-1).items():
            A[nu]+=val
    total=0
    for lam in pts(b*(b-1),b-1,b*(b-1)):
        total+=1
        d=coefficient(lam,b,b-1,False)-coefficient(lam,b-1,b,False)
        assert d==A[lam],(b,lam,A[lam],d)
    print("All coefficients checked",total)
    terms.cache_clear()
    coefficient.cache_clear()
    trace.cache_clear()
    down.cache_clear()
    from newton import power
    power.cache_clear()


if __name__=="__main__":
    for b in range(3,7):
        scan(b)
    for b,j in [(8,5),(9,4),(11,3)]:
        vals=piece(b,j)
        bad=[(lam,k) for lam,k in sorted(vals.items()) if k*(-1)**(b-j)<0]
        assert bad
        print("Sign failures at b,j",b,j,bad)

