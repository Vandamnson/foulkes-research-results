"""Squarefree coefficient by finite differences and by a permanent."""
from math import factorial,prod
from random import Random
assert __debug__

def det(M):
    a=[list(x) for x in M]
    b=s=1
    for i in range(len(a)-1):
        if not a[i][i]:
            j=next((j for j in range(i+1,len(a)) if a[j][i]),None)
            if j is None:return 0
            a[i],a[j]=a[j],a[i]
            s=-s
        t=a[i][i]
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                v=a[j][k]*t-a[i][k]*a[j][i]
                assert v%b==0
                a[j][k]=v//b
        b=t
    return s*a[-1][-1]

def coords(X):
    return [(-1)**i*det(X[:i]+X[i+1:]) for i in range(len(X))]

def test(X,u):
    n=len(X)
    def move(mask):
        return coords([tuple(t+s for t,s in zip(x,u)) if (mask>>i)&1 else x
                       for i,x in enumerate(X)])
    p=move(0)
    C=[[a-b for a,b in zip(move(1<<i),p)] for i in range(n)]
    assert all(C[i][j]==-C[j][i] for i in range(n) for j in range(n))
    v=sum((-1)**(n-mask.bit_count())*prod(move(mask)) for mask in range(1<<n))
    dp={0:1}
    for mask in range(1,(1<<n)):
        i=mask.bit_count()-1
        dp[mask]=sum(C[i][j]*dp[mask^(1<<j)] for j in range(n) if (mask>>j)&1)
    assert v==dp[(1<<n)-1]
    if n%2:assert not v
    return v

if __name__=='__main__':
    rng=Random(177)
    for n in range(3,11):
        d=n-1
        X=[tuple(rng.randrange(-3,5) for _ in range(d)) for _ in range(n)]
        v=test(X,tuple(rng.randrange(1,7) for _ in range(d)))
        if n%2:
            print('d',d,'generic sample',v)
        else:
            q=n//2
            X=[]
            for i in range(2):
                block=[tuple(int(j==i*(q-1)+l) for j in range(d)) for l in range(q-1)]
                X+=block+[tuple(-sum(c) for c in zip(*block))]
            b=test(X,(0,)*(d-1)+(1,))
            assert b==(-1)**q*factorial(q)**2
            print('d',d,'generic sample',v,'two equal blocks',b)
