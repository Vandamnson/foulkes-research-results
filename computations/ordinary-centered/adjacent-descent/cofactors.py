"""Signed Cramer identities, repeated omissions and coefficient extraction."""
from itertools import combinations, permutations, product
from math import prod
from functools import cache
from random import Random


def test(a,r):
    rng = Random(9031+a+31*r)
    n = a-r
    X = [[rng.randrange(-20,21) for _ in range(a)] for _ in range(n)]
    labels = tuple(range(a))

    @cache
    def det(cols):
        if not cols:
            return 1
        row = n-len(cols)
        return sum((-1)**i*X[row][l]*det(cols[:i]+cols[i+1:])
                   for i,l in enumerate(cols))

    def om(I,changed=None,by=None):
        v = tuple(j for j in labels if j not in I)
        perm = I+v
        sign = (-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        return sign*det(tuple(by if j==changed else j for j in v))

    checks = 0
    for B in combinations(labels,r-1):
        others = [j for j in labels if j not in B]
        cof = {j:om((j,)+B) for j in others}
        for row in X:
            assert sum(row[j]*cof[j] for j in others)==0
            checks += 1
    print('a',a,'rank',r,'adjugate vector components',checks)
    # Prescribe three different donors among four internal labels.
    internal = labels[:4]
    chosen = (0,1,3)
    for c in range(r+1):
        C = labels[4:4+c]
        d = r-c
        if 4+c+3*d>a:
            continue
        omitted = [C+labels[4+c+j*d:4+c+(j+1)*d] for j in range(3)]
        M = [[om(omitted[k],i,j) for j in internal]
             for k,i in enumerate(chosen)]
        target = prod(om(I) for I in omitted)
        assert target != 0
        for donors in combinations(internal,3):
            # Extract the product of the three auxiliary parameters
            # by inclusion-exclusion on the sum of cofactor vectors.
            value = sum((-1)**(3-sum(mask))*
                        prod(sum(mask[k]*M[k][j] for k in range(3)) for j in donors)
                        for mask in product((0,1),repeat=3))
            assert value==(target if donors==chosen else 0)
        print('  core size',c,'selected coefficient',target)


for a,r in [(7,1),(10,2),(13,3),(11,4)]:
    test(a,r)
