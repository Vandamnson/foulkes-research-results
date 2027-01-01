"""Exact Euler moments and centered exclusions in the finite two-box range."""
import sys
from math import comb
assert __debug__
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "mean-two"))
from ranksweep import sweep

def parts(n,h):
    if n==0:
        yield ()
    else:
        for j in range(min(n,h),0,-1):
            for rest in parts(n-j,j):
                yield (j,)+rest

def minimum(v,w):
    total=0
    j=2
    while w:
        a=min(w,comb(v+j-1,j))
        total+=a*j
        w-=a
        j+=1
    return total

exceptional=[]
def shapes(m):
    for N in range((m+3)//2,20):
        k=m+2-N
        for C in range(20-N):
            for delta in parts(C,C):
                v=1+len(delta)
                w=k-v
                q=N+2-C
                nu=(q,)+tuple(t+2 for t in delta)+(2,)*w+(1,)*(N-2)
                assert v<=k<=N and w>=6 and nu==tuple(sorted(nu,reverse=True))
                assert len(nu)==m and sum(nu)==2*m+2
                if minimum(v,w)<=N-v:
                    exceptional.append((m,N,delta))
                yield nu

count=sites=0
for m in range(24,37):
    mm=ss=0
    for nu in shapes(m):
        mm+=1
        rows=sweep(nu)
        assert {r[0] for r in rows if r[0]>=m+5}==set(range(m+5,2*m+3))
        for s,R,T,J in rows:
            if s<m+5:continue
            assert 12*s*s*(T-2*R)>=J,(nu,s,R,T,J)
            ss+=1
    print(m,mm,ss,flush=True)
    count+=mm
    sites+=ss
print("tails",count,"moment checks",sites)
assert exceptional==[(24,16,(1,1,1)),(24,17,(1,1)),(24,18,(1,))]
print("exceptional",exceptional)
