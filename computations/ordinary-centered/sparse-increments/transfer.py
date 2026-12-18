"""Check the two-row transfers on all polynomials of the recorded multidegrees."""
from collections import Counter
from itertools import product
from math import comb
from quotient import Eliminate,P
from increments import atoms

def act(v,i,j):
    # Replace a letter at j by a letter at i in the raw monomial basis.
    w=Counter()
    for m,c in v.items():
        for h,b in enumerate(m[j]):
            if not b:continue
            z=list(m)
            for s,sign in ((i,1),(j,-1)):
                z[s]=tuple(x+sign*(l==h) for l,x in enumerate(m[s]))
            w[tuple(z)]+=b*c
    return {k:n for k,n in w.items() if n}

def E(v):return act(v,0,1)
def F(v):return act(v,1,0)

def project(v,p):
    # Orthogonal projection scaled by 2p(p+1). Integral coefficients.
    w=Counter({k:2*p*(p+1)*c for k,c in v.items()})
    e=E(v)
    w.subtract({k:2*(p+1)*c for k,c in F(e).items()})
    w.update(F(F(E(e))))
    out={k:c for k,c in w.items() if c}
    assert not E(out)
    return out

def shift(v,p,i):
    return project(act(v,i,0),p-1)

def run(R,p,d,e):
    assert p>=5+max(d,e)
    dims=lambda t:comb(t+R-1,t)
    expected=(dims(p)*dims(2)-dims(p+1)*R)*dims(d)*dims(e)
    basis=lambda t:[w for w in atoms((t,)*R,t) if sum(w)==t]
    x,y,z=(Eliminate() for _ in range(3))
    total=0
    for m in product(*(basis(t) for t in (p,2,d,e))):
        total+=1
        v=project({m:1},p)
        u=shift(v,p,2)
        w=shift(u,p-1,3)
        assert w==shift(shift(v,p,3),p-1,2)
        # Each prefix is injective on the entire projected input.
        assert x.add(v)==y.add(u)==z.add(w)
    assert len(z.rows)==expected
    return total,expected,len(y.rows),len(z.rows)

if __name__=='__main__':
    print('prime',P)
    print('letters p d e columns projected rank-first rank-both')
    for args in [(2,7,2,2),(2,10,5,4),(2,12,7,2),(3,6,1,1),(3,7,2,1),
                 (3,7,2,2),(4,6,1,1)]:
        print(*args,*run(*args),flush=True)
