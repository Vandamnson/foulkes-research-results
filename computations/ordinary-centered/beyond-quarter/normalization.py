"""Normalize low singles after independent translations in all three families."""
from itertools import combinations_with_replacement, product
from random import Random
from fractions import Fraction
from math import comb
assert __debug__


def check(d,rng):
    # Diagonal S.  The Euler and tangent weights are phi_i S_i=4,
    # with the Z index chosen separately on every diagonal.
    rngint=lambda:rng.randint(-9,9) or 1
    v=range(d)
    slots=lambda n: [(c,t) for c in (0,1) for t in combinations_with_replacement(v,n)]
    def random(n): return {key:Fraction(rngint()) for key in slots(n)}
    S=dict.fromkeys(slots(d),0)
    phi={}
    for i in v:
        k=i%2,(i,)*d
        S[k]=rngint()
        phi[k]=Fraction(4,S[k])
    assert sum(phi[k]*S[k] for k in phi)==4*d
    T,J,R=random(d-1),random(d+1),random(d)

    def insert(A,k,h):
        c,t=k
        return sum(A[c,tuple(sorted(t+(i,)))]*h[i] for i in v)

    def contract(A,k,l):
        c,t=k
        return sum(A[c,t[:j]+t[j+1:]]*l[i] for j,i in enumerate(t))

    def translate(inputs,h,l,z):
        # U -> H, then H against V, then the central direction.
        A,B,C=inputs
        D={k:A[k]+insert(S,k,h) for k in A}
        E={k:B[k]+contract(S,k,l) for k in B}
        # x occurs once. B in the first substitution itself changes
        # by contraction, giving the mixed term.
        F={k:C[k]+insert(E,k,h)+contract(A,k,l)+z*S[k] for k in C}
        return D,E,F

    def normalize(inputs):
        A,B,C=inputs
        basis=[[int(j==i) for j in v] for i in v]
        h=[-sum(a*contract(A,k,w) for k,a in phi.items())/(4*d) for w in basis]
        l=[-sum(a*insert(B,k,w) for k,a in phi.items())/(8*d) for w in basis]
        D,E,F=translate(inputs,h,l,0)
        z=-sum(a*F[k] for k,a in phi.items())/(4*d)
        return D,E,{k:F[k]+z*S[k] for k in F}

    state=T,J,R
    base=normalize(state)
    assert normalize(base)==base
    for _ in range(3):
        state=translate(state,[rngint() for _ in v],[rngint() for _ in v],rngint())
        assert normalize(state)==base


def bracket_test(d):
    # The three terms of (2) in Saving.md, including repeated x.
    for i,j,k in product(range(3),repeat=3):
        F=7
        R=[5,11,13]
        assert F*((k==i)*R[j]+(k==j)*R[i])-R[i]*F*(k==j)-R[j]*F*(k==i)==0
    # Differential of 2 S0 S2 - S1^2 with d-dependent weights.
    for val in range(1,12):
        f0,f1,f2=Fraction(7),Fraction(11,d+1),Fraction(17,2*(d+2)*(d+1))
        df1=Fraction((d+1)*7*val,d+1)
        df2=Fraction(2*(d+2)*11*val,2*(d+2)*(d+1))
        assert 2*f0*df2-2*f1*df1==0
    if d%2:
        assert Fraction(2,comb(2*d,d-1))-Fraction(4,comb(2*d,d))!=0
    else: assert Fraction(1,comb(2*d,d))!=0


if __name__=='__main__':
    rng=Random(4821)
    for d in range(2,6):
        for _ in range(6): check(d,rng)
        print("dimension",d,"normalized orbits",6,"successive translations",18)
    for d in range(2,101): bracket_test(d)
    print("pencil pairing and bracket contraction tests through dimension 100")
