"""Exact exterior tests for Proof.md. Integer contractions, ranks modulo 1009."""
from itertools import combinations
from random import Random

def wedge(A,B):
    C={}
    for x,a in A.items():
        for y,b in B.items():
            if x&y:continue
            inv=sum((y&((1<<i)-1)).bit_count() for i in range(x.bit_length()) if x>>i&1)
            C[x|y]=C.get(x|y,0)+(-1)**inv*a*b
    return {x:a for x,a in C.items() if a}

def cont(A,i):
    return {x^(1<<i):a*(-1)**((x&((1<<i)-1)).bit_count()) for x,a in A.items() if x>>i&1}

def rank(cols,p=1009):
    basis={}
    for v in cols:
        v={i:k%p for i,k in v.items() if k%p}
        while v:
            j=min(v)
            if j not in basis:
                basis[j]={i:k*pow(v[j],-1,p)%p for i,k in v.items()}
                break
            c=v[j]
            for i,k in basis[j].items():
                t=(v.get(i,0)-c*k)%p
                if t:v[i]=t
                else:v.pop(i,None)
    return len(basis)

def run(b):
    s=b//2
    rng=Random(919+b)
    omega={sum(1<<i for i in I):rng.randrange(1,100) for I in combinations(range(b),3)}
    d=[cont(omega,i) for i in range(b)]
    X=[{0:1}]
    for _ in range(s-1): X.append(wedge(X[-1],d[0]))
    T=[wedge(X[s-2],y) for y in d]
    B=[wedge(wedge(omega,X[s-3]),y) for y in d]
    K=wedge(omega,X[s-2])
    vec=[(-1)**i*K.get((1<<b)-1-(1<<i),0) for i in range(b)]
    assert any(vec)
    assert all(sum(vec[i]*T[i].get(m,0) for i in range(b))==0 for m in set().union(*T))
    assert rank(T)==b-1 and rank(B)==b,(b,rank(T),rank(B))
    assert rank([wedge(X[s-3],y) for y in d])==b
    print('b',b,'T rank',rank(T),'B rank',rank(B),'T kernel identity ok',flush=True)

for b in (6,8,10,12,14):
    run(b)


def odd(b):
    rng=Random(555+b)
    X={sum(1<<i for i in I):rng.randrange(-12,13) for I in combinations(range(b),2)}
    top={0:1}
    for _ in range((b-1)//2):
        top=wedge(top,X)
    kernel=[(-1)**i*top.get((1<<b)-1-(1<<i),0) for i in range(b)]
    assert any(kernel[1:])
    pair=[cont(X,i) for i in range(b)]
    triple=[cont(cont(wedge(X,X),0),i) for i in range(b)]
    for cols in (pair,triple):
        for mask in set().union(*cols):
            assert sum(c*u.get(mask,0) for c,u in zip(kernel,cols))==0
    assert rank(pair)==b-1
    assert rank(triple)==b-2
    assert rank(triple+[X])==b-1
    print('b',b,'pair rank',rank(pair),'triple rank',rank(triple),'primitive kernels ok')


for b in (7,9,11,13):
    odd(b)
