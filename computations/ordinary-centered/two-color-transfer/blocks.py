"""Expand the passive determinants and count every two-deletion pattern."""
from collections import Counter
from itertools import permutations, combinations, product
from math import prod
from fractions import Fraction


def block(profile):
    # Rank-three expression by fixing the fourth row of the 4 by 4 determinant power.
    target = tuple(2-c for c in profile)
    letters = range(4)
    terms = [(p, (-1)**sum(a>b for a,b in combinations(p,2))) for p in permutations(letters)]
    result = Counter()
    for factors in product(terms,repeat=4):
        rows = list(zip(*(p for p,s in factors)))
        if tuple(rows[3].count(i) for i in letters) != target:
            continue
        exponents = tuple(tuple(rows[j].count(i) for j in range(3)) for i in letters)
        result[exponents] += prod(s for p,s in factors)
    clean = result[tuple((1,1,c) for c in profile)]
    assert clean and clean%5
    out = set()
    for a,v in result.items():
        if v==0:
            continue
        for h in range(3):
            for rec in permutations(letters,h):
                if any(any(a[i][c] for c in range(3) if c!=j) for j,i in enumerate(rec)):
                    continue
                old = [r for i,r in enumerate(a) if i not in rec]
                if any(r[0]>1 or r[1]>1 for r in old):
                    continue
                assert h!=1
                residual = tuple(sorted((r[2] for r in old),reverse=True))
                assert sum(residual)==4
                if h==0:
                    assert residual==profile
                if h==2:
                    assert residual[0]>=2
                    if profile==(1,1,1,1):
                        assert residual[1]>=1
                    out.add(residual)
    print('profile',profile,'all-marked coefficient',clean,'two hits',sorted(out))


def deletion():
    blocks = [(2,2,0,0)]*5+[(1,1,1,1)]*10
    counts = Counter()
    for removed in combinations(range(len(blocks)),2):
        old = sum((block for i,block in enumerate(blocks) if i not in removed),())
        assert old.count(2)>=6 and sum(x>0 for x in old)>=42
        counts[old.count(2),old.count(1)]+=1
    print('two deletions (twos,ones)',sorted(counts.items()))
    assert sum(counts.values())==105
    for m in range(3,32):
        for p in range(10,80,2):
            for k in range(4,50,2):
                assert m*Fraction(p+k,p)-(m-1)==Fraction(p+m*k,p)
    print('rectangular ratios checked for 3 through 31 blocks')


if __name__=='__main__':
    for d in [(2,2,0,0),(2,1,1,0),(1,1,1,1)]:
        block(d)
    deletion()
