"""Symmetric pair of degree-five donors times one quadratic power sum on five centered sites."""
from collections import Counter
from itertools import combinations_with_replacement
from math import prod
from random import Random

P=1000003

def triples(d):
    return tuple((i,j,d-i-j) for i in range(d+1) for j in range(d-i+1))

def columns():
    for a,b in combinations_with_replacement(triples(5),2):
        c=tuple(4-x-y for x,y in zip(a,b))
        if min(c)>=0:yield a,b,c

def row(rng,cols):
    sites=[tuple(rng.randrange(P) for _ in range(3)) for _ in range(4)]
    sites.append(tuple(-sum(v)%P for v in zip(*sites)))
    e={(0,0,0):1}
    for site in sites:
        new=Counter()
        for alpha,value in e.items():
            for i,x in enumerate(site):
                b=list(alpha)
                b[i]+=1
                new[tuple(b)]+=x*value%P
        e=new
    power={g:sum(prod(v**a for a,v in zip(g,z)) for z in sites)%P for g in triples(2)}
    return [e[a]*e[b]*power[c]%P for a,b,c in cols]

def rank(mat):
    n=len(mat[0])
    k=0
    det=1
    for j in range(n):
        t=next((i for i in range(k,len(mat)) if mat[i][j]%P),None)
        if t is None:continue
        if t!=k:
            mat[t],mat[k]=mat[k],mat[t]
            det=-det
        det=det*mat[k][j]%P
        inv=pow(mat[k][j],-1,P)
        for i in range(k+1,len(mat)):
            z=mat[i][j]*inv%P
            mat[i]=[(a-z*b)%P for a,b in zip(mat[i],mat[k])]
        k+=1
    return k,det if k==n else 0

if __name__=='__main__':
    cols=list(columns())
    print('prime seed dimension rank determinant')
    for seed in (21,2026):
        rng=Random(seed)
        r,d=rank([row(rng,cols) for _ in cols])
        print(P,seed,len(cols),r,d)
        assert r==len(cols) and d
