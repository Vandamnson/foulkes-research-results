"""Exact order-five test with a second implementation of the kernel pairing.
Construct highest vectors by averaging products of minors. The columns in
the output suffice to reproduce the selected bases independently.
"""
from functools import cache
from itertools import permutations, product, combinations
from random import Random
from math import factorial, prod
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sum-bound'))
from increments import F
assert __debug__
tails=[(7,2,2),(7,2,2,1),(7,3,2,1),(6,3,2,2),(5,4,3,1),(5,4,4,1),(8,4,2,1),(7,6,3)]
N=5
SLOTS=range(N)
PERM=list(permutations(SLOTS))
def sign(w):
    return (-1)**sum(x>y for j,y in enumerate(w) for x in w[:j])
def det(M):
    return sum(sign(p)*prod(row[i] for i,row in zip(p,M)) for p in permutations(range(len(M))))

def samples(P,r):
    rng=Random(753)
    data=[]
    for _ in range(r):
        X=[[rng.randrange(-6,7) for _ in SLOTS] for i in P]
        data.append({c:det([[1]*len(c)]+[[row[j] for j in c] for row in X[:len(c)-1]])
                     for h in range(2,len(P)+2) for c in combinations(SLOTS,h)})
    return data

def columns(P,r):
    data=samples(P,r)
    bank={}
    rng=Random(991)
    heights=[1+sum(x>i for x in P) for i in range(P[0])]
    for _ in range(10000):
        rows=[0]*N
        group=[]
        for h in heights:
            free=[i for i in SLOTS if rows[i]<N]
            if len(free)<h:break
            c=tuple(sorted(rng.sample(free,h)))
            for j in c:rows[j]+=1
            group.append(c)
        if len(group)<len(heights):continue
        orb=Counter()
        for p in PERM:
            q=[tuple(p[j] for j in c) for c in group]
            orb[tuple(sorted(tuple(sorted(c)) for c in q))]+=prod(map(sign,q))
        v=[sum(z*prod(A[c] for c in k) for k,z in orb.items() if z) for A in data]
        for j,y in bank.items():
            if v[j]:v=[a-v[j]*b for a,b in zip(v,y)]
        if any(v):
            j=next(j for j,a in enumerate(v) if a)
            bank[j]=[Q(a,v[j]) for a in v]
            yield tuple(group)
            if len(bank)==r:return
    raise ValueError(('basis',P,r))

# Transverse powers packed in groups of 3 bits. Each slot uses 12 bits.
def vector(v):
    return sum(i<<(3*j) for j,i in enumerate(v))
def unpack(x):
    return [(x>>(3*j))&7 for j in range(4)]
def norm(x):
    v=unpack(x)
    return factorial(N-sum(v))*prod(map(factorial,v))
def expand(group):
    w={0:1}
    for c in sorted(group,key=len,reverse=True):
        # For determinant columns the letter in row zero is omitted.
        choices=[(sum(1<<(12*i+3*(j-1)) for i,j in zip(c,p) if j),sign(p))
                 for p in permutations(range(len(c)))]
        out=defaultdict(int)
        for m,t in w.items():
            for u,z in choices:out[m+u]+=t*z
        w={m:t for m,t in out.items() if t}
    ans=defaultdict(int)
    for m,t in w.items():
        key=tuple(sorted((m>>(12*j))&4095 for j in SLOTS))
        ans[key]+=t
    return {m:t for m,t in ans.items() if t}

def rows(cols):
    return [{m:z*prod(norm(x) for x in m) for m,z in expand(g).items()} for g in cols]

@cache
def lowers(x,q):
    return all(t>=z for t,z in zip(unpack(x),unpack(q)))

def lower(V,q):
    # Adjoint of multiplication by one power sum, acting on functionals.
    out=defaultdict(int)
    for m,y in V.items():
        for i,x in enumerate(m):
            if lowers(x,q):
                v=m[:i]+m[i+1:]+(x-q,)
                out[tuple(sorted(v))]+=y
    return {m:y for m,y in out.items() if y}

def forms(P,R):
    vecs=sorted([v for v in product(*(range(i+1) for i in P)) if 0<sum(v)<=N],
                key=lambda v:(-sum(v),v))
    co={v:Q(factorial(sum(v)-1),prod(map(factorial,v))) for v in vecs}
    r=len(R)
    C=[[Q(0)]*r for i in R]
    B=[[Q(0)]*r for i in R]
    D=[[Q(0)]*r for i in R]
    U=[[Q(0)]*r for i in R]
    Z=[[Q(0)]*r for i in R]
    zero=(0,)*N
    edges=0
    def walk(R,w,start,prev,k,l,t,n1,u1,z2):
        nonlocal edges
        if not any(w):
            a=[row.get(zero,0) for row in R]
            for i,x in enumerate(a):
                for j,y in enumerate(a):
                    C[i][j]+=t*x*y
                    B[i][j]-=t*l*x*y
                    D[i][j]+=t*n1*x*y
                    U[i][j]-=t*u1*x*y
                    Z[i][j]-=2*t*z2*x*y
            edges+=1
            return
        for idx in range(start,len(vecs)):
            v=vecs[idx]
            if any(x>y for x,y in zip(v,w)):continue
            new=[lower(m,vector(v)) for m in R]
            if not any(new):continue
            c=k+1 if prev==v else 1
            walk(new,tuple(y-x for x,y in zip(v,w)),idx,v,c,l+1,-t*co[v]/c,n1+int(sum(v)==1),
                 u1+int(v[0]==sum(v)==1),z2+int(v[1]==sum(v)==2))
    walk(R,P,0,(),0,0,Q(1),0,0,0)
    return C,B,D,U,Z,edges

def coefficient(C,B):
    r=len(C)
    # The linear coefficient of det(C+tB).
    return sum(det(C[:j]+[B[j]]+C[j+1:]) for j in range(r))

def test(P):
    r=F(5,5,P)
    cols=list(columns(P,r))
    print('shape',(25-sum(P),)+P,'multiplicity',r,'columns',cols,flush=True)
    R=rows(cols)
    C,B,D,U,Z,terms=forms(P,R)
    v=coefficient(C,B)
    assert det(C)==0
    print('nonzero features',terms,'determinant derivative',v,flush=True)
    assert v and coefficient(C,D) and coefficient(C,U) and coefficient(C,Z)
    print('singletons',coefficient(C,D),flush=True)
    print('one fixed linear',coefficient(C,U),'one fixed quadratic',coefficient(C,Z),flush=True)
if __name__=='__main__':
    for P in tails:
        test(P)
