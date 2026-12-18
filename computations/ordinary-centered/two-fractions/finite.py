"""Exact checks of the finite coefficient formula with several positive letters."""
from collections import Counter
from itertools import product
from math import comb,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'binary-holes'))
from holes import character,raw,colored,perms
from edge import plus
assert __debug__


def sites(A,w):
    D=tuple(v for v in product(*(range(1+A//x) for x in w))
            if sum(x*y for x,y in zip(w,v))<A)
    R=tuple(A-sum(x*y for x,y in zip(w,v)) for v in D)
    rho=tuple(sum(r*v[i] for r,v in zip(R,D)) for i in range(len(w)))
    K=min(min(R),min(x-r for r in R for x in w if x>=r))
    assert min(rho)>0 and tuple(sorted(rho,reverse=True))==rho
    assert K<=min(w)-1 and sum(R)-A>=K
    return D,R,rho,K


def lattice(D,K):
    out=Counter()
    def visit(i,total,diff,sq):
        if total**2>(len(D)-i)*(2*K-sq):
            return
        if i==len(D):
            assert total==0 and sq%2==0
            out[diff,sq//2]+=1
            return
        bound=isqrt(2*K-sq)
        for z in range(-bound,bound+1):
            visit(i+1,total+z,tuple(x+z*y for x,y in zip(diff,D[i])),sq+z*z)
    visit(0,0,(0,)*len(D[0]),0)
    return out


def prediction(A,w):
    D,R,rho,K=sites(A,w)
    z=lattice(D,K)
    theta=[0]*(K+1)
    cancelled=extra=0
    for shift,sign in perms(len(w)):
        sigma=-sum(x*y for x,y in zip(shift,w))
        assert sigma>=0
        for j in range(K+1-sigma):
            k=z[shift,j]
            theta[j+sigma]+=sign*k
            cancelled+=int(sign<0)*k
            extra+=int(j>0 and not any(shift))*k
    assert theta[0]==1
    v=theta.copy()
    for _ in D:
        for j in range(1,K+1):
            plus(v,j)
    F=[x-(v[i-1] if i else 0) for i,x in enumerate(v)]
    assert min(F)>=0 and F[0]==1
    return rho,sum(R),sum(comb(r,2) for r in R),K,F,cancelled,extra


def multiply(v,n):
    v=v.copy()
    for j in range(1,n+1):
        plus(v,j)
    return v


def run(A,w,l,q,tally):
    rho,N,E,K,F,cancelled,extra=prediction(A,w)
    a=N+l
    b=a+q
    S=character(a,b-1,rho,(1,)*l)
    T=character(b,a-1,rho,(1,)*(l+q))
    M=a*(b-1)+l-sum(rho)-2*E
    s,t=multiply(F,l),multiply(F,l+q)
    assert all(v==0 for k,v in S.items() if k>M)
    assert all(v==0 for k,v in T.items() if k>M)
    for J in range(K+1):
        k=M-2*J
        assert k>=0 and E+J>=rho[0]
        assert (S[k],T[k])==(s[J],t[J]),(A,w,l,q,J,S[k],T[k],s[J],t[J])
        assert 0<=S[k]<=T[k] and (S[k]==T[k])==(J<=l)
        tally['weights']+=1
        tally['strict']+=int(S[k]<T[k])
        tally['ties among lower rows']+=int(len(set(rho))<len(rho))
    tally['full exterior groups']+=1
    tally['groups with negative Weyl contributions']+=int(cancelled>0)
    tally['groups with nonzero lattice deviations']+=int(extra>0)
    if (A,w,l,q)==(15,(6,),0,1):
        assert s[-1]==15 and t[-1]==24
        print('Example (568,148,16,1^24) at the endpoint',s[-1],t[-1])
    raw.cache_clear()
    colored.cache_clear()


def large(tally):
    for A,w in [(5,(2,)),(7,(3,5)),(5,(2,2)),(3,(2,2,2)),
                (4,(3,3,3,3)),(11,(4,6)),(8,(3,6)),(9,(4,4,8))]:
        for scale in (1,2,3):
            rho,N,E,K,F,neg,other=prediction(A*scale,tuple(k*scale for k in w))
            for q in (1,2,7,50,300):
                for l in range(K+2):
                    s,t=multiply(F,l),multiply(F,l+q)
                    for j,(x,y) in enumerate(zip(s,t)):
                        assert 0<=x<=y and (x==y)==(j<=l)
                        tally['lattice-only inequalities']+=1


if __name__=='__main__':
    tally=Counter()
    for A,w,options in [
       (5,(2,),[(0,1),(1,1),(0,2)]),
       (10,(4,),[(0,1)]),(15,(6,),[(0,1)]),
       (3,(2,2),[(0,1),(1,1),(0,3),(2,1)]),
       (6,(4,4),[(0,1),(0,2),(1,1)]),
       (9,(6,6),[(0,1)]),
       (4,(3,3,3),[(0,1),(1,1)]),
       (8,(6,6,6),[(0,1)]),
       (7,(3,5),[(0,1)]),
       (5,(2,2),[(0,1)])]:
        for l,q in options:
            run(A,w,l,q,tally)
    large(tally)
    for key,value in sorted(tally.items()):
        print(key,value)
    assert all(tally.values())
