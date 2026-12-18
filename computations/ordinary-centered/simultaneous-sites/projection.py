"""Check the actual simultaneous projection on a scalar pair of old alphabets at q=1."""
from math import comb,factorial
from fractions import Fraction as Q
from itertools import permutations
from random import Random
from restriction import prime,rank
assert __debug__


def profiles(m,maxpart):
    if m==0:
        yield ()
        return
    for v in range(2,min(m,maxpart)+1):
        for tail in profiles(m-v,v): yield (v,)+tail


def elementary(y):
    e=[1]+[0]*len(y)
    for x in y:
        for i in range(len(y),0,-1): e[i]=(e[i]+x*e[i-1])%prime
    return e


def weight(n,m,k):
    return Q((-1)**k*(n-m+1),(n+1)*comb(n,k))


def check():
    count=0
    for n in range(2,21):
        for m in range(2,n+1):
            for k in range(m+1):
                w=sum(Q((-1)**j*comb(m-k,j-k),comb(n-m+1+j,j)) for j in range(k,m+1))
                assert w==weight(n,m,k)
                count+=1
    print('Projector coefficients checked exactly:',count)


def evaluate(n,m,prf,x,y):
    # Sum the coefficient vector in the scalar shift z for f(Y+z).
    # Ordered assignments allow a fixed nonzero multiplicity for repeated parts.
    row=[0]*(m+1)
    for sites in permutations(range(n),len(prf)):
        p=[1]
        for i,k in zip(sites,prf):
            q=[0]*(len(p)+k)
            for j in range(k+1):
                factor=pow(x[i],k,prime)*comb(k,j)*pow(y[i],k-j,prime)%prime
                for a,v in enumerate(p): q[j+a]=(q[j+a]+v*factor)%prime
            p=q
        row=[(a+b)%prime for a,b in zip(row,p)]
    e=elementary(y)
    return sum(v*e[k]*pow(comb(n,k),-1,prime)*(-1)**k for k,v in enumerate(row))%prime


def sample(n,rng):
    y=rng.sample(range(1,prime),n)
    x=[rng.randrange(prime) for _ in range(n-2)]
    u=sum(x)
    v=sum(a*b for a,b in zip(x,y))
    x.append((u*y[-1]-v)*pow(y[-2]-y[-1],-1,prime)%prime)
    x.append(-sum(x)%prime)
    assert sum(x)%prime==0 and sum(a*b for a,b in zip(x,y))%prime==0
    return x,y


def trial(n,m,rng):
    parts=list(profiles(m,m))
    points=[sample(n,rng) for i in range(len(parts)+2)]
    columns=[{j:evaluate(n,m,p,x,y) for j,(x,y) in enumerate(points)} for p in parts]
    r=rank(columns)
    print('b %2d, M %d, projected evaluation rank %d of %d'%(n,m,r,len(parts)))
    assert r==len(parts)


if __name__=='__main__':
    check()
    rng=Random(4074)
    for n,m in [(6,2),(6,3),(8,4),(8,5),(10,6),(12,7),(12,8)]:
        trial(n,m,rng)

