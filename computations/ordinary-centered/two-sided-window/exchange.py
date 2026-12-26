"""Compare the full root charge with the budget from supported sizes."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement as words
from random import Random


def test(k,x,lev,family,values):
    # Each entry of signatures encodes membership through all supports.
    signatures = [sum(1<<s for s,B in enumerate(family) if B>>i&1)
                  for i in range(k)]
    n = (1<<len(family))-1
    if any(b in (0,n) for b in signatures):
        return False
    m = min(B.bit_count() for B in family)
    negative = {B for B,w in enumerate(values)
                if w<lev and B.bit_count()>=m and (B.bit_count()-m)%2==0}
    replacements = set()
    unequal = 0
    for i,j in combinations(range(k),2):
        if x[i]==x[j]:
            continue
        if signatures[i]==signatures[j]:
            unequal += 1
        for B in family:
            if ((B>>i)^(B>>j))&1:
                A = B^(1<<i)^(1<<j)
                if values[A]<lev:
                    replacements.add(A)
    assert replacements<=negative
    assert unequal+len(replacements)<=4*len(negative), (x,family)
    return True


def count(k,rng):
    total = 0
    for x in words(range(-2,3),k):
        if x[0]==x[-1]:
            continue
        values = [sum(v for j,v in enumerate(x) if B>>j&1) for B in range(1<<k)]
        levels = defaultdict(list)
        for B,w in enumerate(values):
            levels[B.bit_count()%2,w].append(B)
        for (_,w),group in levels.items():
            n = len(group)
            if n<2:
                continue
            if k<=5:
                samples = (fam for i in range(2,n+1) for fam in combinations(group,i))
            else:
                samples = [group]+[rng.sample(group,rng.randint(2,n)) for _ in range(5)]
            total += sum(test(k,x,w,F,values) for F in samples)
    return total


def finite(k):
    # Take eigenvalues to be seventh roots. Count missed eigenvectors.
    for x in words(range(4),k):
        J = sum(x[i]!=x[j] for i,j in combinations(range(k),2))
        if J==0:
            continue
        for h in range(2,k-1):
            dims = [0]*7
            for S in combinations(range(k),h):
                dims[sum(x[i] for i in S)%7] += 1
            miss = sum(dims)-max(dims)
            assert 2*miss>=J and 6*miss>2*J


if __name__ == "__main__":
    rng = Random(427)
    for k in range(3,10):
        print("k",k,"varying supports",count(k,rng),
              "exhaustive in the grid" if k<=5 else "sampled")
        finite(k)
    print("finite row losses checked in dimensions 3 through 9")
