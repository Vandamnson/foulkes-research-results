"""Exact convex combinations for (13) and the odd-neighbor cancellation (15)."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random
assert __debug__


def distance(x,I):
    return sum(1-v if i else v for i,v in zip(I,x))


def main():
    cnt=Counter()
    rng=Random(987)
    for m in range(1,7):
        sets=list(product((0,1),repeat=m))
        ev=[I for I in sets if sum(I)%2==0]
        odd=[I for I in sets if sum(I)%2==1]
        for _ in range(80):
            odds=[Q(rng.choice((1,1,2,3,7)),rng.choice((1,1,2,3))) for j in range(m)]
            z={I:prod(v for v,b in zip(odds,I) if b) for I in sets}
            top=max(z[I] for I in ev)
            face=[I for I in ev if z[I]==top]
            q={I:rng.randrange(1,11) for I in face}
            delta=Q(rng.randrange(1,10),10)
            x=[delta*v/(1+v)+(1-delta)*Q(sum(I[j]*q[I] for I in face),sum(q.values()))
               for j,v in enumerate(odds)]
            # Exact stationarity at the chosen log odds and (14).
            for j,v in enumerate(odds):
                assert sum(z[I]*I[j] for I in sets)/sum(z.values())==v/(1+v)
            assert min(distance(x,I) for I in odd)>1-delta
            cnt["interior combinations"]+=1
            cnt["even ties"]+=len(face)>1
            # Verify the affine distance identity with unequal one-bit weights.
            J=rng.choice(odd)
            T=Q(rng.randrange(7,40))
            eta=[Q(rng.randrange(1,10),10) for j in range(m)]
            weights={I:T*prod(y/T for y,i,j in zip(eta,I,J) if i!=j) for I in sets}
            mass=sum(weights.values())
            assert weights[J]==max(weights.values())
            assert all(weights[I]<1 for I in ev)
            g=[rng.randrange(1,10) for j in range(m)]
            s=Q(rng.randrange(1,10),10)
            x=[s*sum(weights[I]*I[j] for I in sets)/mass+
               (1-s)*Q(sum(w*(1-b if j==k else b) for k,w in enumerate(g)),sum(g))
               for j,b in enumerate(J)]
            r=1-distance(x,J)
            assert r==s*(1-sum(y/(T+y) for y in eta))
            assert r>0 and all(distance(x,I)>1 for I in odd if I!=J)
            assert weights[(0,)*m]==T**(1-sum(J))*prod(y for y,i in zip(eta,J) if i)
            cnt["odd vertex identities"]+=1
            cnt["odd vertex of size above one"]+=sum(J)>1
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
