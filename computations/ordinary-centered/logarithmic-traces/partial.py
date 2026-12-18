"""Exact alternating bounds at every truncation from independent Schur extractions."""
from collections import Counter
from pathlib import Path
import sys
base = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(base/'dual-count'))
from small import terms
from monomials import grid, partitions

assert __debug__


def main():
    N = 7
    values = grid(N,4)
    counts = Counter()
    steps = strict = checked = 0
    witness = {}
    for n in range(2,N+1):
        for d in range(1,N+1):
            for lam in partitions(n*d,min(n,4),n*d):
                rho = lam[1:]
                if rho and rho[0] > d+5:
                    continue
                expected = values[n,d][rho]
                cs = terms(n,d,rho)
                partial = 0
                for j,c in enumerate(cs):
                    assert c>=0
                    partial += (-1)**j*c
                    rank = (-1)**j*(partial-expected)
                    assert 0<=rank<=c, (n,d,lam,cs,j,expected,rank)
                    if rank:
                        witness[j] = (n,d,lam,tuple(cs),expected)
                    strict += rank>0
                    steps += 1
                assert partial == expected
                counts[len(cs)-1] += 1
                checked += 1
    print('Exact Schur comparisons:', checked, 'labels,', steps, 'partial sums,', strict, 'strict')
    print('Counts by last retained index:',sorted(counts.items()))
    print('Last strict truncation witnessed at',max(witness),'for',witness[max(witness)])


if __name__ == '__main__':
    main()

