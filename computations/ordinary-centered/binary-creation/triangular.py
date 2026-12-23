"""Expand the insertion adjoining a free argument and then contract at its cap."""
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-syzygies"))
from relations import rank

assert __debug__


def column(M,l,h,b):
    # The old cluster variables are zero on this diagonal. Choose the
    # selected old free factors, then expand their product (Y-z_i).
    j = len(b)
    output = Counter()
    for t in range(j+1):
        for selected in combinations(range(j),t):
            for d in range(t+1):
                for neg in combinations(selected,d):
                    entries = [w+(p in neg) for p,w in enumerate(b)]+[h-d]
                    if h not in entries or len(set(entries))<j+1:
                        continue
                    sign = (-1)**(d+sum(x>h-d for x in entries[:-1]))
                    output[tuple(sorted(entries)[:-1])] += sign*comb(M,l-t)
    return {key:v for key,v in output.items() if v}


def main():
    blocks = n = beyond = off = ties = 0
    for k in range(1,6):
        for M in (k,k+1,k+5):
            for j in range(5):
                l = k+j
                for h in range(l,l+4):
                    cols = []
                    for b in combinations(range(h),j):
                        col = column(M,l,h,b)
                        for c in col:
                            assert sum(c)==sum(b)
                            assert all(sum(c[-i:])<=sum(b[-i:]) for i in range(1,j+1))
                        expected = sum(comb(M+j-t,l-t) for t in range(j+1)
                                       if not t or b[-t:]==tuple(range(h-t,h)))
                        assert col[b]==expected and expected>0
                        ties += int(expected>comb(M+j,l))
                        off += len(col)-1
                        cols.append(col)
                    assert rank(cols)==len(cols)
                    n += len(cols)
                    beyond += int(h>M+j)
                    blocks += 1
    print("contracted insertion matrices",blocks)
    print("blocks with new exponent above the number of old sites",beyond)
    print("full rank columns",n)
    print("columns with more than one diagonal contribution",ties)
    print("nonzero entries strictly off the diagonal",off)


if __name__ == "__main__":
    main()
