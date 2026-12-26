"""Check the pair-flip test and the low-degree root accounting."""
from itertools import combinations, combinations_with_replacement as sorted_words


def minima(k,d):
    masks = [n for n in range(1<<k)]
    pairs = [(1<<i)+(1<<j) for i,j in combinations(range(k),2)]
    flips = 0
    for b in masks:
        if b.bit_count()<d+2:
            continue
        assert all((b^p).bit_count()>=d for p in pairs)
        flips += len(pairs)
    comparisons = 0
    for y in sorted_words(range(-2,3),k):
        val = [sum(x for i,x in enumerate(y) if b>>i&1) for b in masks]
        best = [min(val[p] for p in masks if p.bit_count()%2==s) for s in (0,1)]
        for b in masks:
            if b.bit_count()<d+2:
                continue
            local = all(val[b^p]>=val[b] for p in pairs)
            assert local==(best[b.bit_count()%2]==val[b])
            comparisons += 1
    return flips,comparisons


def classes(k):
    # Represent outcomes by membership on the split class. This maximizes
    # possible coincidence between the two constructions in the large layer.
    pairs = tuple(combinations(range(k),2))
    count = 0
    for y in sorted_words(range(-3,4),k):
        unequal = sum(y[i]!=y[j] for i,j in pairs)
        add,delete = set(),set()
        for i,j in pairs:
            s = y[i]+y[j]
            if s<0:
                add.add((1<<i)+(1<<j))
            if s>0:
                delete.add((1<<k)-1-(1<<i)-(1<<j))
        multiplicity = max(y.count(x) for x in set(y))
        assert unequal<=k*(k-multiplicity)
        for x in range(-3,4):
            assert sum(a!=x for a in y)>=k-multiplicity
        assert unequal<=3*(len(add)+len(delete))
        if k==4:
            assert unequal<=2*(len(add)+len(delete))
            assert all(b.bit_count()==2 for b in add|delete)
            assert unequal<=4*len(add|delete)
        else:
            assert not add&delete
            assert unequal<=3*len(add|delete)
        count += 1
    return count


if __name__ == "__main__":
    tests = [minima(k,d) for k in range(4,9) for d in range(k-3)]
    print("admissible pair changes",sum(x for x,_ in tests))
    print("pair minimum vs global parity minimum",sum(x for _,x in tests))
    print("class counts checked",sum(classes(k) for k in range(3,11)))
    cases = 0
    for a,b in combinations(range(-4,5),2):
        for x in range(-6,7):
            for s in (1,-1):
                delta = (-b-s*x,a+s*x)
                assert sum(delta)==a-b and min(delta)<0
                cases += 1
    print("two-member classes",cases)
