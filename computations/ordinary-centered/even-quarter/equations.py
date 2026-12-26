"""Exact rational tests of the three corrections, d=3, q=2, one Z and one X."""
from fractions import Fraction as F
from itertools import permutations,product
from math import factorial as fac, prod
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'staged-lift'))
from contractions import poly,add,mul
assert __debug__


def sign(p):
    return (-1)**sum(x>y for j,x in enumerate(p) for y in p[j+1:])


def square():
    def term(p,q):
        return tuple(tuple((i==j)+(i==k) for i in range(3))+(0,0)
                     for j,k in zip(p,q))
    return poly((term(p,q),sign(p)*sign(q))
                for p,q in product(permutations(range(3)),repeat=2))


def act(P,minus,plus,ground=False):
    def terms():
        for m,c in P.items():
            for i,v in enumerate(m):
                if ground and any(v[3:]): continue
                a=list(v)
                value=c
                for j in minus:
                    value*=a[j]
                    a[j]-=1
                if not value: continue
                for j in plus: a[j]+=1
                assert sum(a[:4])-a[4]==2
                yield m[:i]+(tuple(a),)+m[i+1:],value
    return poly(terms())


def C(P): return act(P,(3,4),())
def B(P,i): return act(P,(i,4),())
def A(P,i): return act(P,(3,),(i,))


def first(P,D):
    n=len(next(iter(D)))
    out=[]
    k=0
    while P:
        assert k<=n
        out.append(mul(D,P,F((-1)**k,fac(k))))
        P=C(P)
        if not P: break
        D={m:F(z,n-k) for m,z in act(D,(),(3,4),True).items()}
        k+=1
    return add(*out)


def dual(D):
    n=len(next(iter(D)))
    kappa=2*n//3
    @cache
    def J(a):
        if sum(a)==0: return D
        i=next(i for i in range(3) if a[i])
        b=tuple(t-(i==j) for j,t in enumerate(a))
        R=act(J(b),(),(i,4))
        return {m:F(z,a[i]*(n+kappa+sum(a)-1)) for m,z in R.items()}
    return J


def derivatives(P,op,a=()):
    if len(a)==3:
        yield a,P
        return
    k=0
    while P:
        yield from derivatives(P,op,a+(k,))
        P=op(P,len(a))
        k+=1


def second(P,J):
    return add(*(mul(J(a),Q,(-1)**sum(a)) for a,Q in derivatives(P,B)))


def third(P,D):
    kappa=2*len(next(iter(D)))//3
    out=[]
    for a,Q in derivatives(P,A):
        assert sum(a)<=kappa
        R=D
        for i,count in enumerate(a):
            for _ in range(count): R=act(R,(i,),(3,))
        c=F((-1)**sum(a)*fac(kappa-sum(a)),fac(kappa)*prod(map(fac,a)))
        out.append(mul(R,Q,c))
    return add(*out)


def read(P,v):
    out={}
    for m,c in P.items():
        if any((w[3] and not w[4]) or w[3:]==(1,1) for w in m): continue
        r=sum(w[4] for w in m if w[3])
        assert r<=v
        if r==v: out[m]=c
    return out


def test(D1,D2,D3,w):
    J=dual(D2)
    P={(w,):1}
    R=first(P,D1)
    assert not C(R)
    S=second(R,J)
    assert not C(S) and all(not B(S,i) for i in range(3))
    T=third(S,D3)
    assert not C(T) and all(not f(T,i) for i in range(3) for f in (A,B))
    assert read(T,w[-1])==mul(mul(mul(D1,D2),D3),P)
    print("sites C B A",*(len(next(iter(F))) for F in (D1,D2,D3)),
          "s t",*w[3:],"terms at C CB CBA recovery",len(R),len(S),len(T),len(read(T,w[-1])))


if __name__=="__main__":
    D=square()
    E=mul(D,D)
    assert len(D)==5
    for R in D,E:
        J=dual(R)
        count=0
        for a in product(range(4),repeat=3):
            if sum(a)>3: continue
            for i in range(3):
                b=tuple(t-(i==j) for j,t in enumerate(a))
                assert B(J(a),i)==(J(b) if a[i] else {})
                count+=1
        print("sites",len(next(iter(R))),"dual lowering tests",count)
    test(D,D,D,(1,1,0,2,2))
    test(E,E,E,(3,0,0,1,2))
