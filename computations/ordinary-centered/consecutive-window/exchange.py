"""Check the refined exchange bound and the pair inequality."""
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
    budget = sum(3 if A.bit_count()==m else 4 for A in negative)
    assert unequal+len(replacements)<=budget, (x,family)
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


def pairs(u):
    total = 0
    ij = tuple(combinations(range(u),2))
    for x in words(range(-3,4),u):
        total += 1
        assert sum(x[i]!=x[j] for i,j in ij)<=2*sum(x[i]+x[j]!=0 for i,j in ij)
    return total


if __name__ == "__main__":
    rng = Random(118)
    for k in range(3,10):
        print("k",k,"refined budgets",count(k,rng),
              "exhaustive in the grid" if k<=5 else "sampled")
    print("pair bounds",sum(pairs(u) for u in range(3,13)))
