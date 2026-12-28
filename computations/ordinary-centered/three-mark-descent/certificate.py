"""Exact primitive-integer elimination on the distinct-site coefficients."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement as multisets, permutations
from math import gcd
import sys
sys.path.insert(0, "../marked-wedge")
from descent import ext, anti, ordinary

def clean(A):
    return {i:a for i,a in A.items() if a}

def linear(C,D,a,b):
    Z={j:v*a for j,v in C.items()}
    for j,v in D.items():
        t=Z.get(j,0)+b*v
        if t:Z[j]=t
        else:Z.pop(j,None)
    return Z

def combine(cols,R):
    T=Counter()
    for i,a in R.items():
        for k,z in cols[i].items():
            T[k]+=a*z
    return clean(T)

def relations(cols,indices):
    # Both the image C and the recorded combination R are integral.
    rows={}
    for i in indices:
        C,R=cols[i],{i:1}
        while C:
            j=min(C)
            if j not in rows:
                rows[j]=C,R
                break
            D,S=rows[j]
            a,b=D[j],-C[j]
            g=gcd(a,b)
            C,R=linear(C,D,a//g,b//g),linear(R,S,a//g,b//g)
            g=gcd(*C.values(),*R.values())
            if g>1:
                C={k:v//g for k,v in C.items()}
                R={k:v//g for k,v in R.items()}
        if not C:
            assert R[i] and not combine(cols,R)
            yield R

def condition(R,I):
    # R is a triple of binary exponents, I the multiset on the other sites.
    A=Counter()
    for a,b,c in permutations(R):
        A[a+b,tuple(sorted(I+(c+1,)))]+=1
        A[a+b+1,tuple(sorted(I+(c,)))]-=1
    return clean(A)

def terms(n,h,w):
    for R in multisets(range(h),3):
        if not 0<=w-sum(R)<=(n-3)*h:continue
        for I in multisets(range(h+1),n-3):
            if sum(R)+sum(I)==w:yield R,I

@cache
def K(n,h,w):
    if not 0<=w<=n*h-3:return []
    X=list(terms(n,h,w))
    cols=[condition(*x) for x in X]
    order=sorted(range(len(X)),key=lambda i:len(cols[i]))
    out=[{X[i]:a for i,a in z.items()} for z in relations(cols,order)]
    assert len(out)==ordinary(n,h,(3,))[w]
    return out

def embed(g,J=()):
    A=Counter()
    for (R,I),z in g.items():
        for T,L,v in ext(3,I):
            U,t=anti(L+J)
            if not t:continue
            for S in permutations(R):
                B=tuple(a+b for a,b in zip(S,T))
                if B[0]<=B[1]<=B[2]:A[B,U]+=t*v*z
    return clean(A)

def test(s,h,d,w):
    # Input weight + sum(J) - d(d-1)/2 - sd = output weight.
    src=[]
    for J in combinations(range(s+h+d),d):
        k=w+d*(d-1)//2+s*d-sum(J)
        src.extend(embed(g,J) for g in K(s,h+d,k))
    src.sort(key=len)
    tar=[embed(g) for g in K(s+d,h,w)]
    cols=src+tar
    R=list(relations(cols,range(len(cols))))
    outputs=[r for r in R if max(r)>=len(src)]
    rank=len(cols)-len(R)
    assert len(outputs)==len(tar)
    size=max((len(r) for r in outputs),default=0)
    height=max((max(map(abs,r.values())) for r in outputs),default=0)
    print(w,len(src),rank,len(tar),size,height,flush=True)
    return len(tar)*(1 if 2*w==(s+d)*h-3 else 2)

if __name__=='__main__':
    print("weight source-columns rank target largest-support largest-absolute-entry")
    assert not any(ordinary(7,3,(3,))[:4])
    assert sum(test(4,3,3,w) for w in range(4,10))==52
    print("all 52 target dimensions accounted for")
