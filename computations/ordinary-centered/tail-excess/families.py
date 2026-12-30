"""Finite diagnostics for the one-site kernel and the odd content equality."""
from collections import Counter
from itertools import product
from random import Random

rng=Random(123456)
assert __debug__

def det(matrix):
    a=[list(row) for row in matrix]
    n=len(a)
    prev=1
    sign=1
    for i in range(n-1):
        if not a[i][i]:
            u=next((j for j in range(i+1,n) if a[j][i]),None)
            if u is None:return 0
            a[i],a[u]=a[u],a[i]
            sign=-sign
        for j in range(i+1,n):
            for k in range(i+1,n):
                t=a[i][i]*a[j][k]-a[j][i]*a[i][k]
                assert t%prev==0
                a[j][k]=t//prev
        prev=a[i][i]
    return a[-1][-1]*sign

def parity(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))

def obstruction(j):
    n=2*j
    s=3
    q=n+s
    ell=(8*j-3,q)+(q-1,)*(j-2)+(n,)+(n-4,)*(j-1)
    assert len(ell)==n and sum(ell)==n*(n+2)
    assert sum(max(0,x-n-1) for x in ell[1:])==sum(x<n+1 for x in ell[1:])==j
    assert tuple(q-x for x in ell[:0:-1])==(7,)*(j-1)+(3,)+(1,)*(j-2)+(0,)
    assert ell[0]-q>=2*n+2
    if j<=7:
        Y=[tuple(rng.randrange(-9,10) for _ in range(j-1)) for i in range(j+1)]
        def anchored(p):
            z=[tuple(a-b for a,b in zip(Y[t],Y[p[0]])) for t in p[1:]]
            return det([v+(v[0]**2,) for v in z])
        base=anchored(tuple(range(j+1)))
        assert base!=0
        for i in range(j+1):
            p=list(range(j+1))
            p[0],p[i]=p[i],p[0]
            assert parity(p)*anchored(p)==base
    return True

def test_highest_words():
    # Once all X letters must be b=0, projection of each swap equation
    # forces one 0 in each Q_i. Raising leaves a unique word witness at
    # the first outside position for every possible nonzero tensor.
    tested=0
    for m in range(1,4):
        for groups in product((1,2),repeat=m):
            for outside in (1,2):
                for w in product(range(3),repeat=sum(groups)+outside):
                    if max(Counter(w).values())>m or w.count(0)!=m:continue
                    a=0
                    for size in groups:
                        if w[a:a+size].count(0)!=1:break
                        a+=size
                    else:
                        assert 0 not in w[a:]
                        for p in range(a,len(w)):
                            x=w[:p]+(0,)+w[p+1:]
                            assert [t for t in range(a,len(w)) if x[t]==0]==[p]
                        tested+=1
    return tested

if __name__=='__main__':
    for j in range(4,201):
        obstruction(j)
    print('Family arithmetic j=4..200, direct anchored determinants j=4..7 checked.')
    print('Checked highest-word projections:',test_highest_words())

for j in range(6,201):
    n=j-1
    a=2*j
    q=a+3
    lam=(2*j*j-4*j+17,q)+(a+2,)*(j-2)+(a,)+(6,)*(j-3)+(1,1)
    assert len(lam)==a and sum(lam)==a*(a+2)
    assert sum(max(0,x-a-1) for x in lam[1:])==sum(x<a+1 for x in lam[1:])==j
    assert tuple(q-x for x in lam[:0:-1])==((a+2,)*2+(a-3,)*(j-3)+(3,)+(1,)*(j-2)+(0,))
    assert lam[0]-q-2*a-2==2*(j-2)*(j-3)
    if j<=22:
        x=[n]+[-1]*n
        y=[0]+[pow(2,z,31) for z in range(5)]+[0]*(n-5)
        assert sum(y)%31==0
        total=0
        for k in range(j):
            br=[x[i]*y[k]-x[k]*y[i] for i in range(j)]
            total+=sum(z*z for z in br)*sum(z**3 for z in br)
        assert total%31==5*n*n*(n-1)*j*j%31!=0
print('Two bottom ones j=6..200 and explicit centered bracket evaluations j=6..22 modulo 31 passed.')
