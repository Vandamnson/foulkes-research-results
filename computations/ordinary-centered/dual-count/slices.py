"""Check the slice and recovery formulas in an exact finite field."""
from collections import Counter
from itertools import permutations, product
from math import prod, comb, factorial
from random import Random
from small import compositions, sign

MOD=1000000007
rng=Random(125079)
def inv(x):return pow(x,-1,MOD)


def invariant(d):
    # d even: det^d on d slots.  d=3: product of the four face
    # determinants of a tetrahedron.  d=1: the generator itself.
    D=4 if d==3 else d
    faces=[tuple(i for i in range(4) if i!=j) for j in range(4)] if d==3 else [tuple(range(d))]*d
    A=Counter({((0,)*d,)*D:1})
    for face in faces:
        new=Counter()
        for pi in permutations(range(d)):
            s=sign(pi)
            for term,v in A.items():
                rows=[list(t) for t in term]
                for i,k in zip(face,pi):rows[i][k]+=1
                new[tuple(map(tuple,rows))]+=s*v
        A=new
    P=Counter()
    for term,v in A.items():P[tuple(sorted(term))]+=v
    return D,{t:v for t,v in P.items() if v}


def shift(k,i,m):
    return k[:i]+(k[i]+m,)+k[i+1:]


def check(d):
    D,P=invariant(d)
    assert P
    # One x and one y suffice to check noncommuting shifts and degree costs.
    # Points have independent bracket coordinates (u multi-index, x and y degrees).
    R=3
    basis=[(k,x,y) for x,y in product(range(R+1),repeat=2) if d+y>=x
           for k in compositions(d+y-x,d)]
    pure=list(compositions(d,d))
    def root(A):
        return sum(v*prod(A[k,0,0] for k in term) for term,v in P.items())%MOD
    def gradient(A):
        return {k:sum(v*term.count(k)*prod(A[t,0,0] for t in term) for term,v in P.items()
                      if k in term)*inv(A[k,0,0])%MOD for k in pure}
    def coords(A):
        G=gradient(A)
        w=inv(D*root(A))
        L=[sum(G[k]*k[i]*A[shift(k,i,-1),1,0] for k in pure if k[i])*w%MOD for i in range(d)]
        M=[sum(G[k]*A[shift(k,i,1),0,1] for k in pure)*w*inv(2)%MOD for i in range(d)]
        H=sum(G[k]*A[k,1,1] for k in pure)*w%MOD
        return L,M,H
    def step(A,fam,i,t):
        out=A.copy()
        for k,x,y in basis:
            n=x if fam=='A' else min(k[i],y) if fam=='B' else min(x,y)
            for h in range(1,n+1):
                if fam=='A':
                    v=comb(x,h)*A[shift(k,i,h),x-h,y]
                elif fam=='B':
                    v=comb(k[i],h)*comb(y,h)*factorial(h)*A[shift(k,i,-h),x,y-h]
                else:
                    v=comb(x,h)*comb(y,h)*factorial(h)*A[k,x-h,y-h]
                out[k,x,y]=(out[k,x,y]+pow(t,h,MOD)*v)%MOD
        return out
    def normal(A):
        L,M,H=coords(A)
        for i in range(d):A=step(A,'A',i,-L[i])
        for i in range(d):A=step(A,'B',i,-M[i])
        A=step(A,'C',0,-coords(A)[2])
        assert coords(A)==([0]*d,[0]*d,0)
        return A
    def recover(A,s):
        # Test (44) for c=s and R(F)=P(F), one marked generator.
        Z=normal(A)
        G=gradient(A)
        return pow(root(A),2*s,MOD)*sum(G[k]*Z[k,s,s] for k in pure)%MOD
    trials=12
    for trial in range(trials):
        A={b:rng.randrange(1,MOD) for b in basis}
        assert root(A)!=0
        norm=normal(A)
        T=A
        for i in range(15):
            fam=rng.choice('ABC')
            T=step(T,fam,rng.randrange(d),rng.randrange(MOD))
        assert normal(T)==norm
        scale=rng.randrange(1,MOD)
        Z={b:v*scale%MOD for b,v in A.items()}
        for s in (2,3):
            assert recover(Z,s)==pow(scale,D*(2*s+1),MOD)*recover(A,s)%MOD
            m=rng.randrange(1,MOD)
            W={(k,x,y):(A[k,0,0]*(1 if x==0 else m)%MOD if x==y and x in (0,s) else 0)
               for k,x,y in basis}
            assert recover(W,s)==pow(root(W),2*s+1,MOD)*D*m%MOD
    print('d',d,'D',D,'invariant monomials',len(P),'coordinates',len(basis),
          'orbits',trials,'degree and recovery checks',4*trials)


if __name__=='__main__':
    assert __debug__
    for d in range(1,5):check(d)

