"""Check restriction of the pure factors at the boundary of the lemma."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb
assert __debug__


def rank(n,d,v,rows):
    # U_{j,i}=i^j. Each X row is (-1)^i binom(n-1,i) P(i), deg P<n-d.
    # Omit those nonzero weights during rank calculation, as this rescales
    # every input monomial separately.
    for j in range(d):
        for t in range(n-d):
            assert sum((-1)**i*comb(n-1,i)*i**(j+t) for i in range(n))==0
    pivots={}
    total=0
    for mon in combinations_with_replacement(range(n*rows),v):
        if 1 in Counter(u//rows for u in mon).values(): continue
        total+=1
        z={():1}
        for u in mon:
            i,row=divmod(u,rows)
            w=Counter()
            for x,a in z.items():
                for t in range(n-d):
                    w[tuple(sorted(x+(row*(n-d)+t,)))]+=a*i**t
            z={x:a for x,a in w.items() if a}
        while z:
            lead=min(z)
            if lead not in pivots:
                pivots[lead]={x:Fraction(a,z[lead]) for x,a in z.items()}
                break
            coef=z[lead]
            for x,a in pivots[lead].items():
                z[x]=z.get(x,0)-coef*a
                if z[x]==0: del z[x]
    return total,len(pivots)


if __name__=="__main__":
    for d in (2,3,4):
        for v,rows in ((2,1),(3,2),(4,1),(4,2)):
            n=v+2*d-1
            total,r=rank(n,d,v,rows)
            assert total==r
            print("d v rows n",d,v,rows,n,"rank = size",r)
        total,r=rank(2*d,d,2,1)
        assert total>r
        print("d",d,"one column short, degree two, rank",r,"of",total)
