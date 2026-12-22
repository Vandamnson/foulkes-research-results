"""Test (8) directly on a balanced weight of the entire pair space."""
from itertools import combinations_with_replacement, combinations
from math import prod,comb
from random import Random
from collections import Counter

assert __debug__
P=10009
assert all(P%k for k in range(2,101))
pairs=list(combinations(range(4),2))

def brackets(a,b):
    return tuple((a[i]*b[j]-a[j]*b[i])%P for i,j in pairs)

def basis(d):
    Z={}
    for word in combinations_with_replacement(range(6),d):
        # One Plucker relation. Take its leading term [14][23].
        if 2 in word and 3 in word:
            continue
        exps=Counter(j for k in word for j in pairs[k])
        Z[word]=tuple(exps[j] for j in range(4))
    assert len(Z)==comb(d+3,3)*comb(d+2,2)//(d+1)
    return Z

def columns(d):
    B=basis(d-1)
    h=(d,d,d-1,d-1)
    return [(m,n) for m,x in basis(d).items() for n,y in B.items()
            if all(u+v==z for u,v,z in zip(x,y,h))]

def rank(d):
    cols=columns(d)
    first={i for i,j in cols}
    second={j for i,j in cols}
    rng=Random(d*932)
    piv={}
    def derivative(m,x,dx):
        v=1
        a=0
        for k in m:
            a=(a*x[k]+v*dx[k])%P
            v=v*x[k]%P
        return a
    for i in range(len(cols)+10):
        U,X,W,Y=[tuple(rng.randrange(P) for _ in range(4)) for _ in range(4)]
        p=brackets(U,X)
        q=brackets(W,Y)
        t=brackets(U,W)
        z=brackets(W,U)
        dp={m:derivative(m,p,t) for m in first}
        dq={m:derivative(m,q,z) for m in first}
        pp={n:prod(p[k] for k in n)%P for n in second}
        qq={n:prod(q[k] for k in n)%P for n in second}
        row=[(dp[m]*qq[n]-dq[m]*pp[n])%P for m,n in cols]
        for j,x in enumerate(row):
            if not x:
                continue
            if j in piv:
                row[j:]=[(u-x*v)%P for u,v in zip(row[j:],piv[j])]
            else:
                b=pow(x,-1,P)
                piv[j]=[b*u%P for u in row[j:]]
                break
        if len(piv)==len(cols):
            break
    assert len(piv)==len(cols)
    print('d',d,'four-letter weight',(d,d,d-1,d-1),
          'columns',len(cols),'rank mod',P,len(piv),flush=True)

if __name__=='__main__':
    for d in range(2,7):
        rank(d)
