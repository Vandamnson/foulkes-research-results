"""Direct ordinary multiplicities and the estimate (4). Standard library only."""
from functools import cache
from itertools import permutations
from math import factorial, prod
from collections import Counter

@cache
def shifts(k):
    return [(tuple(j-i for i,j in enumerate(p)),
             (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:]))
            for p in permutations(range(k))]

def atoms(v,cap):
    if not v:
        yield ()
        return
    for x in range(min(v[0],cap)+1):
        for y in atoms(v[1:],cap-x):
            yield (x,)+y

@cache
def weight(n,c,v):
    # Dehomogenize the first letter. Newton recurrence for the remaining
    # multiset weights with at most c letters per atom (including zero).
    if sum(v)>n*c:return 0
    if n==0 or not v:return 1
    s=0
    for t in range(1,n+1):
        for m in atoms(tuple(x//t for x in v),c):
            s+=weight(n-t,c,tuple(sorted((x-t*y for x,y in zip(v,m) if x!=t*y),reverse=True)))
    assert s%n==0
    return s//n

def ordinary(n,c,lam):
    assert sum(lam)==n*c and min(lam)>0
    wts=Counter()
    for d,sign in shifts(len(lam)):
        v=tuple(x+y for x,y in zip(lam,d))
        if min(v)>=0:
            wts[tuple(sorted(filter(None,v[1:]),reverse=True))]+=sign
    val=sum(m*weight(n,c,w) for w,m in wts.items() if m)
    assert val>=0
    return val

def cycles(n,b):
    if n==0:
        yield ()
        return
    for i in range(1,min(n,b)+1):
        for rest in cycles(n-i,i):
            yield (i,)+rest

def det(a):
    # Fraction-free elimination with row pivots.
    n=len(a)
    m=[list(row) for row in a]
    sign=den=1
    for i in range(n-1):
        r=next((r for r in range(i,n) if m[r][i]),None)
        if r is None:return 0
        if r!=i:
            m[r],m[i]=m[i],m[r]
            sign=-sign
        for j in range(i+1,n):
            for h in range(i+1,n):
                x=m[j][h]*m[i][i]-m[j][i]*m[i][h]
                assert x%den==0
                m[j][h]=x//den
        den=m[i][i]
    return sign*m[-1][-1] if n else 1

@cache
def centered(n,mu):
    # Independent of the multiset recurrence. Average the Schur trace
    # on the (n-1)-dimensional permutation hyperplane via Jacobi-Trudi.
    value=0
    for cyc in cycles(n,n):
        z=prod(i**m*factorial(m) for i,m in Counter(cyc).items())
        h=[1,-1]+[0]*(max(mu,default=0)+len(mu))
        for i in cyc:
            for j in range(i,len(h)):h[j]+=h[j-i]
        val=det([[h[x-i+j] if x-i+j>=0 else 0 for j in range(len(mu))]
                 for i,x in enumerate(mu)])
        value+=val*(factorial(n)//z)
    assert value>=0 and value%factorial(n)==0
    return value//factorial(n)

def horizontal(mu,extra):
    if not mu:
        yield (extra,) if extra else ()
        return
    def rec(i,left):
        if i<0:
            yield (mu[0]+left,)
            return
        for j in range(min(left,mu[i]-(mu+(0,))[i+1])+1):
            for prefix in rec(i-1,left-j):
                yield prefix+((mu+(0,))[i+1]+j,)
    for shape in rec(len(mu)-1,extra):
        yield tuple(x for x in shape if x)

def check(a,b,mu):
    lam=(a*b-sum(mu),)+mu
    assert len(lam)<=a and a*(a+1)-sum(mu)>=mu[0]
    S=ordinary(a,b,lam)
    T=ordinary(b,a,lam)
    D=centered(a+1,mu)-centered(a,mu)
    Z=sum(centered(a,v) for t in range(mu[0]-a) for v in horizontal(mu[1:],t))
    assert S<=centered(a,mu) and D>=0 and T-S>=D-Z
    if mu[0]<=b:assert S==centered(a,mu)
    if mu[0]==b==a+1 and all(x%2==0 for x in mu):assert S>0 and Z>0
    assert T>=S
    print(a,b,lam,S,T,T-S,D,Z,D-Z,flush=True)

if __name__=='__main__':
    print('a b lambda S T T-S D Z D-Z')
    for a,b,examples in [
        (5,6,[(6,6,4,2),(7,5,3,1),(8,6,2)]),
        (6,7,[(7,7,4,2,2),(8,7,3,2,1)]),
        (7,8,[(8,8,4,2),(8,8,6,4,2),(8,8,4,2,2,2),(8,8,6,4,2,2)])]:
        for mu in examples:check(a,b,mu)
        weight.cache_clear()
