"""Exact polarized equations in the last marked position, with a variable outside power."""
from fractions import Fraction as Q
from math import prod
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'several-free-slots'))
from splitting import basis,split,evalform,averaged,mult
assert __debug__


def run(a,g,h,k,seed):
    rng=Random(seed)
    def vec():
        return tuple(rng.randrange(1,5) for _ in range(h))
    def pairing(v,y):
        return sum(p*q for p,q in zip(v,y))
    def power(y,c):
        return {r:y[0]**(c-len(r))*prod(y[i] for i in r) for r in basis(c,h)}
    v=[vec() for _ in range(a-1)]
    U=split(v)
    z=vec()
    x=vec(); y=vec()
    X=prod(pairing(x,t) for t in v)
    w=pairing(x,z)
    bar=tuple(sum(Q(t[i],pairing(x,t)) for t in v) for i in range(h))
    assert pairing(x,bar)==a-1
    Z=split([z]*a)
    e=[tuple(int(i==j) for i in range(h)) for j in range(h)]
    def H(r):
        # Evaluate the lift on the powers and directly on every basis vector.
        B={b:0 for b in basis(a,h)}
        for k0,c in power(x,a-1).items():
            # Product of x^(a-1) and r has its average over all a positions.
            for i in range(h):
                b=tuple(sorted(k0+((i,) if i else ())))
                if b in B:
                    B[b]+=c*r[i]*(b.count(i) if i else a-len(b))
        d=pairing(r,bar)
        B={b:Q(B[b]-c*d,X) for b,c in power(x,a).items()}
        assert [evalform(B,mult(U,split([u]))) for u in e]==list(r)
        return evalform(B,Z)
    def derivative(t,F=None):
        # Coefficient of s in the product at x+s*t, before collecting terms.
        terms=[(pairing(x,u),pairing(t,u)) for u in v]*(k-1)+[(w,pairing(t,z))]*F
        v0,v1=1,0
        for c,d in terms:
            v1,v0=v1*c+v0*d,v0*c
        return v1
    n=g+1
    R=[vec() for _ in range(n)]
    P=prod(pairing(r,z) for r in R)
    dp=sum(pairing(r,bar)*prod(pairing(t,z) for j,t in enumerate(R) if i!=j)
           for i,r in enumerate(R))
    assert X**k*averaged([(H(r),pairing(r,z)) for r in R],1)==(
        X**(k-1)*w**(a-1)*(a*n*P-w*dp))
    for j in range(n+1):
        r=[x]*(n-j)+[y]*j
        op=X**k*averaged([(H(t),pairing(t,z)) for t in r],1)
        M=X**(k-1)*w**(a+g-j)*pairing(y,z)**j
        c=a*n-(a-1)*(n-j)+Q(j*(a+g-j+1),k-1)
        adj=Q(j,k-1)*derivative(y,a+g-j+1)*pairing(y,z)**(j-1) if j else 0
        assert c>0 and op+adj==c*M
    B={b:rng.randint(-4,5) for b in basis(a,h)}
    r=tuple(evalform(B,mult(U,split([u]))) for u in e)
    assert X**k*H(r)==((a+Q(a-1,k-1))*X**(k-1)*w**(a-1)*pairing(r,z)
                          -Q(w,k-1)*derivative(r,a-1))
    return n+1


if __name__=="__main__":
    for a,g,h,k in [(4,1,2,2),(6,4,3,5),(7,5,4,18),(9,8,3,30),(12,10,3,60)]:
        c=sum(run(a,g,h,k,i) for i in range(6))
        print("a g letters weight",a,g,h,k,"tuples 6 induction identities",c,flush=True)
