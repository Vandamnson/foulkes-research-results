"""Independent reduction of disjoint shear equations on zero-weight invariants."""
from itertools import combinations
from math import prod

def partitions(n,m,k=2):
    if n==0: yield ()
    for i in range(k,min(n,m)+1):
        for t in partitions(n-i,m,i):
            yield (i,)+t

def row(z,i,j,k,l,ps):
    d=len(z)
    p=[sum(x**a for x in z) for a in range(d+1)]
    u=[0]+[a*(z[i]**(a-1)-z[j]**(a-1)) for a in range(1,d+1)]
    v=[0]+[a*(z[k]**(a-1)-z[l]**(a-1)) for a in range(1,d+1)]
    return [sum((u[a]*v[b]+u[b]*v[a])*prod(p[c] for r,c in enumerate(q) if r not in (x,y)) for (x,a),(y,b) in combinations(enumerate(q),2)) for q in ps]

def rank(m,n):
    ps=list(partitions(n,m))
    R={}
    P=1000000007
    for h in range(200):
        z=[pow(j+2,3*h+1,P) for j in range(m-1)]
        z.append(-sum(z))
        x=row(z,0,1,2,3,ps)
        for i,y in R.items():
            x=[(a-x[i]*b)%P for a,b in zip(x,y)]
        if any(a%P for a in x):
            i=next(i for i,a in enumerate(x) if a%P)
            inv=pow(x[i],-1,P)
            R[i]=[a*inv%P for a in x]
        if len(R)==len(ps)-1:
            break
    assert len(R)==len(ps)-1,(m,n,len(R),len(ps))
for m in range(4,9):
    for n in range(2,21):
        rank(m,n)
    print('m=',m, 'all degrees through 20')
