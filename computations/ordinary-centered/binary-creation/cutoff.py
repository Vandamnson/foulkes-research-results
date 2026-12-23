"""Exact Koszul homology for configurations truncated at total order q-1."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations,combinations_with_replacement
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-syzygies"))
from relations import rank
assert __debug__


@cache
def jets(q,t):
    # Symmetric cluster differences indexed by a sorted list. Normalization
    # is the average over permutations, so adjoining a factor has scalar one.
    return tuple(a for a in combinations_with_replacement(range(q-1),t)
                 if sum(a)<=q-2)


@cache
def differential(q,t,j,c):
    # Input t symmetric additions to a fixed cluster, j exterior arguments.
    # In the coordinates Y-X all primitive vectors are independent of X.
    dim = Counter()
    matrix = defaultdict(list)
    for a in jets(q,t):
        for I in combinations(range(c+1),j):
            wt = sum(a)+sum(I)
            dim[wt] += 1
            col = {}
            for k,u in enumerate(I):
                if sum(a)+u<=q-2:
                    row = tuple(sorted(a+(u,))),I[:k]+I[k+1:]
                    col[row] = (-1)**k
            matrix[wt].append(col)
    rk = Counter({w:rank(cols) for w,cols in matrix.items()})
    return dim,rk


@cache
def homology(q,t,j,c):
    if j<0:
        return Counter()
    dim,rk = differential(q,t,j,c)
    out = dim.copy()
    out.subtract(rk)
    if t:
        out.subtract(differential(q,t-1,j+1,c)[1])
    assert min(out.values(),default=0)>=0
    return +out


def main():
    comparisons = nontrivial = ranks = higher = 0
    for q in (3,4,5):
        for t in range(4):
            for j in range(5):
                for c in range(q+j,q+j+3):
                    old = homology(q,t,j,c)
                    new = homology(q,t,j,c+1)
                    lower = homology(q,t,j-1,c)
                    test = old.copy()
                    test.update({w+c+1:x for w,x in lower.items()})
                    assert new==test
                    comparisons += 1
                    OUT = sum(differential(q,t,j,c)[1].values())
                    IN = sum(differential(q,t-1,j+1,c)[1].values()) if t else 0
                    ranks += OUT
                    nontrivial += int(min(IN,OUT,sum(new.values()))>0)
                    higher += int(j>=2 and bool(lower))
    print("cutoff recurrences tested by exact ranks",comparisons)
    print("higher exterior tests with nonzero increment",higher)
    print("nonzero incoming, outgoing and homology",nontrivial)
    print("sum of ranks at the lower cutoff",ranks)


if __name__ == "__main__":
    main()
