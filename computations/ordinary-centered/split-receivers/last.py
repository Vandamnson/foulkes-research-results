"""Numerically exact weighted derivative, projections, and growth in the last position."""
from fractions import Fraction as Q
from math import prod
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"several-free-slots"))
from splitting import averaged,split,evalform,mult,basis
from degrees import ceil
assert __debug__


def trial(a,m,q,r,h,s,k,seed):
    rng=Random(seed)
    def vec():
        return tuple(rng.randint(1,7) for i in range(h))
    def dot(x,v):
        return sum(u*w for u,w in zip(x,v))
    U=[vec() for i in range(a-m)]
    T=[vec() for i in range(m-1)]
    x,y,z=vec(),vec(),vec()
    X,Y,w=prod(dot(x,v) for v in U),prod(dot(x,v) for v in T),dot(x,z)
    Z=dot(y,z)
    O=X*Y
    b=a+q+r
    g=q+r
    A=split(U+T)
    V=split([z]*a)
    e=[tuple(int(i==j) for j in range(h)) for i in range(h)]
    def restrict(P):
        return tuple(evalform(P,mult(A,split([v]))) for v in e)
    def pure(B):
        return {l:B[0]**(a-len(l))*prod(B[i] for i in l) for l in basis(a,h)}
    def linear(B,L):
        return {l:B[0]**(a-len(l))*prod(B[i] for i in l)*(
             (a-len(l))*Q(L[0],B[0])+sum(Q(L[i],B[i]) for i in l)) for l in basis(a,h)}
    def S(B,which):
        return sum(Q(dot(B,v),dot(x,v)) for v in which)
    def lifted(B):
        R={l:(f-S(B,U+T)*pure(x)[l])/O for l,f in linear(x,B).items()}
        assert restrict(R)==B
        return (evalform(R,V),dot(B,z))
    H=lifted(x)
    J=lifted(y)
    M=O**k*Y**r
    base=X**(k-1)*Y**(k-1+r)
    D0=base*w**b
    D1=base*w**(b-1)*Z
    assert M*averaged([H]*(g+1),1)==(g+1)*D0
    one=M*averaged([J]+[H]*g,1)
    assert one==b*D1-S(y,U+T)*D0
    def diff(points):
        f,t=1,0
        for v in points:
            t,f=t*dot(x,v)+f*dot(y,v),f*dot(x,v)
        return t
    delta=diff(U*(k-1)+T*(k-1+r)+[z]*b)
    assert Y*(delta+(k-1)*one)-r*diff(T)*D0==Y*k*b*D1
    if r:
        assert delta+(k-1)*one!=k*b*D1

    # Coefficients of the allowed P=x^s B of degree a by polarization.
    P={}
    l=a-s
    from itertools import combinations
    B={key:rng.randint(-5,5) for key in basis(l,h)}
    for key in basis(a,h):
        word=key+(0,)*(a-len(key))
        P[key]=sum(B[tuple(word[i] for i in I if word[i])]*prod(x[j] for u,j in enumerate(word) if u not in I)
                   for I in combinations(range(a),l))
    R=restrict(P)
    raw=(evalform(P,V),dot(R,z))
    lifted_R=lifted(R)
    ell=1
    steps=0
    while ell<a-s+q:
        j=min(q,ell-1)
        tests=[J]*j+[H]*(g-j)
        left=M*(averaged([raw]+tests,1)-averaged([lifted_R]+tests,1))
        assert left==M*(raw[0]-lifted_R[0])*Z**j*w**(g-j)
        # Coefficient left after factoring out the preceding test.
        rem=O**2*lifted_R[0]/w**(a-1)
        assert rem.denominator==1
        assert O**2*lifted_R[0]*w**(g-j)*Z**j==w**(b-ell)*rem*w**(ell-1-j)*Z**j
        ell=a-s+j
        steps+=1
    assert steps==1+ceil(q,a-s-1)
    return steps


if __name__=="__main__":
    for args in [(4,2,0,2,3,1,3),(5,2,2,0,3,2,6),(6,3,2,3,4,4,4),
                 (8,4,5,2,3,5,7),(9,5,6,4,3,7,5),(8,4,10,1,2,6,3)]:
        n=sum(trial(*args,i) for i in range(8))
        print("a m q r letters s beta",*args,"tuples 8 growth identities",n,flush=True)
