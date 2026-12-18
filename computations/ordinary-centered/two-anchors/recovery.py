"""Check the recovery polynomial over Z, keeping all scalar variables formal."""
from itertools import permutations
from random import Random
from collections import Counter
from spaces import det

def plus(a,b,k=1):
    out=a.copy()
    for u,y in b.items():
        v=out.get(u,0)+k*y
        if v:out[u]=v
        else:out.pop(u,None)
    return out

def times(a,b):
    out={}
    for u,x in a.items():
        for v,y in b.items():
            e=tuple(i+j for i,j in zip(u,v))
            if max(e[1:])<=H+1:
                out[e]=out.get(e,0)+x*y
    return {k:v for k,v in out.items() if v}

def power(a,d):
    assert d>=0
    out=one
    for _ in range(d):out=times(out,a)
    return out

def minor(y,cols):
    return det([[y[i][j] for i in cols] for j in range(len(cols))])

def value(cols,powers,scalar,y):
    # Directly evaluate the symmetrized formula in the localization x_A != 0.
    # Use the determinant lemma to stay over the integers.
    ans=0
    for A,B,*f in permutations(range(N+2)):
        t=scalar[A]**(R-len(cols))*scalar[B]**Bpow
        for i,e in zip(f,powers):t*=scalar[i]**e
        for c in cols:
            z=[f[i] for i in c]
            m=scalar[A]*minor(y,z)
            for j,i in enumerate(z):
                m-=scalar[i]*minor(y,z[:j]+[A]+z[j+1:])
            t*=m
        ans+=t
    return ans

def formal(cols,powers,y):
    # Expand even the terms with the wrong anchors, with no prefilter on A,B.
    # The multiplication takes place in Z[T,x_3,...]/(x_i^(H+2)).
    X=[{tuple(int(i==j) for j in range(N+1)):1} for i in range(N+1)]
    x=[X[0],{next(iter(u)):-1 for u in X}]+X[1:]
    total={}
    source={}
    for A,B,*f in permutations(range(N+2)):
        term=one
        for c in cols:
            z=[f[i] for i in c]
            m=plus({},x[A],minor(y,z))
            for j,i in enumerate(z):
                m=plus(m,x[i],-minor(y,z[:j]+[A]+z[j+1:]))
            term=times(term,m)
        for i,e in zip(f,powers):term=times(term,power(x[i],e))
        term=times(term,power(x[A],R-len(cols)))
        term=times(term,power(x[B],Bpow))
        if A>=2 or B>=2:assert not term
        total=plus(total,term)
        if (A,B)==(0,1):
            m=1
            for c in cols:m*=minor(y,[f[i] for i in c])
            orig={(R+Bpow,)+(0,)*N:m} if m else {}
            for i,e in zip(f,powers):orig=times(orig,power(x[i],e))
            source=plus(source,orig)
    assert max((k[0] for k in total),default=0)<=R+Bpow
    assert {k:c for k,c in total.items() if k[0]==R+Bpow}==plus({},source,2*(-1)**R)
    return len(source),len(total)

rng=Random(160251)
stats=Counter()
for N in (1,2,3,4):
    one={(0,)*(N+1):1}
    for H in (0,1,2):
        for sample in range(50 if N<4 else 5):
            w=rng.randint(1,4)
            R=H+w+2
            Bpow=H+2+w%2 if sample%2==0 else R
            stats["unequal exponents"]+=int(Bpow!=R)
            heights=sorted([rng.randint(1,N) for _ in range(w)],reverse=True)
            cols=[rng.sample(range(N),j) for j in heights]
            used=set().union(*cols)
            powers=[rng.randint(0,H) if i in used else rng.randint(1,H+1) for i in range(N)]
            f=lambda:[rng.randint(-5,5) for _ in range(N)]
            y=[f() for _ in range(N)]
            y=[[0]*N,[-sum(e) for e in zip(*y)]]+y
            s,t=formal(cols,powers,y)
            stats['formal recoveries']+=1
            stats['nonzero recovered inputs']+=int(s>0)
            stats['nonzero scalar monomials after reduction']+=t
            y=[f() for _ in range(N+2)]
            x=rng.sample(range(1,13),N+2)
            sh=f()
            z=[[v+c*x[i] for v,c in zip(row,sh)] for i,row in enumerate(y)]
            v=value(cols,powers,x,y)
            assert v==value(cols,powers,x,z)
            stats['shear evaluations']+=1
            stats['nonzero shear evaluations']+=int(v!=0)
for k,v in sorted(stats.items()):print(k,v)

