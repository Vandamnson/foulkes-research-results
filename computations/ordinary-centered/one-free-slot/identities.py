"""Check both marked equations, the elimination and the last derivative as polynomial identities."""
from math import factorial,prod
from random import Random
from functools import cache
from fractions import Fraction as Q
assert __debug__


def pair(x,y):
    return sum(u*v for u,v in zip(x,y))


def add(x,y):
    return tuple(u+v for u,v in zip(x,y))


def scale(x,c):
    return tuple(c*i for i in x)


def polar(rows):
    # Polarization of a product of linear functions, independently of the
    # single-letter formula for x^(a-1) times another linear function.
    @cache
    def permanent(W):
        if not W:
            return 1
        return sum(pair(rows[len(W)-1],v)*permanent(W[:i]+W[i+1:]) for i,v in enumerate(W))
    return lambda W: Q(permanent(tuple(W)),factorial(len(rows)))


def run(a,g,h,seed):
    rng=Random(seed)
    def random_vec():
        return tuple(rng.randrange(-4,5) for _ in range(h))
    x=random_vec()
    assert any(x)
    def regular():
        while True:
            z=random_vec()
            if pair(x,z):
                return z
    z=regular()
    U=tuple(regular() for _ in range(a-1))
    X=prod(pair(x,v) for v in U)
    w=pair(x,z)
    bar=tuple(sum(Q(v[i],pair(x,v)) for v in U) for i in range(h))
    def test(T):
        u=tuple(T(U+(e,)) for e in basis)
        c=T(U+(bar,))
        def q(W):
            prodx=prod(pair(x,v) for v in W)
            return X*X*T(W)-a*X*polar((x,)*(a-1)+(u,))(W)+X*prodx*c
        for e in basis:
            assert q(U+(e,))==0
        assert q((z,)*a)==X**2*T((z,)*a)-a*X*w**(a-1)*T(U+(z,))+X*w**a*c
        return q
    basis=tuple(tuple(int(i==j) for j in range(h)) for i in range(h))
    P=[polar(tuple(random_vec() for _ in range(a))) for _ in range(g)]
    R=[test(T) for T in P]
    def marked(U0,L,B=False):
        # No swaps, followed by one omitted receiver at a time.
        return U0((z,)*(a-int(B)))*prod(T(U+(z,)) for T in L)+sum(
            U0(U if B else U+(z,))*T((z,)*a)*prod(S(U+(z,)) for j,S in enumerate(L) if i!=j)
            for i,T in enumerate(L))/(a if B else 1)
    def pure(W):
        return Q(prod(pair(x,v) for v in W))
    pol=prod(T(U+(z,)) for T in P)
    deriv=sum(T(U+(bar,))*prod(S(U+(z,)) for j,S in enumerate(P) if i!=j)
              for i,T in enumerate(P))
    for B in (False,True):
        n=a-int(B)
        eps=int(B)
        c=a**eps+1+a*(g-1)
        for i,T in enumerate(R):
            left=P[:i]+P[i+1:]
            H=polar(tuple(random_vec() for _ in range(n)))
            iso=marked(H,[T]+left,True)*a if B else marked(T,P,False)
            assert iso==(H(U) if B else 1)*T((z,)*a)*prod(S(U+(z,)) for S in (left if B else P))
            # Differentiate X w^(n+1) along the direction P_i(U,-).
            s=P[i](U+(z,))
            t=P[i](U+(bar,))
            dx=(n+1)*w**n*X*s+w**(n+1)*X*t
            assert w**(1-eps)*T((z,)*a)==(X**2*w**(1-eps)*P[i]((z,)*a)
                     -(a+n+1)*w**n*X*s+dx)
        # One receiver specialized to x^a, all others free.
        rest=P[1:]
        pp=prod(S(U+(z,)) for S in rest)
        dd=sum(S(U+(bar,))*prod(A(U+(z,)) for j,A in enumerate(rest) if i!=j)
               for i,S in enumerate(rest))
        r=sum(T((z,)*a)*prod(A(U+(z,)) for j,A in enumerate(rest) if j!=i)
              for i,T in enumerate(R[1:]))
        lhs=a**eps*marked(pure,[pure]+rest,B)-w**(2-eps)*r
        assert lhs==X*w**(n+1)*(c*pp-w*dd)
        for p in range(g):
            assert c-(a-1)*(g-1-p)+p*(n+g-p+1)>0
        # Return to all g independent receivers.
        r=sum((X**2*w**(1-eps)*T((z,)*a)-(a+n+1)*X*w**n*T(U+(z,)))
               *prod(S(U+(z,)) for j,S in enumerate(P) if j!=i)
               for i,T in enumerate(P))
        assert a**eps*X*marked(pure,P,B)-r==(a**eps+g*(a+n+1))*X*w**n*pol
    return bool(pol*deriv*prod(T((z,)*a) for T in R))


if __name__=="__main__":
    for a,g,h in [(4,1,2),(5,2,3),(7,3,4),(8,6,3),(9,7,5)]:
        total=sum(run(a,g,h,i) for i in range(6))
        assert total
        print("a g h",a,g,h,"exact tuples 6, all key factors nonzero",total,flush=True)
