"""Incidence and shifted-degree constraints at a tight inequality."""
from itertools import combinations
from math import comb


if __name__ == "__main__":
    choices = tested = 0
    for k in range(2,12):
        for l in range(1,k):
            for j in range(1,k+1):
                A = set(range(j))
                missing = set()
                for n in range(l,k+1):
                    if (n-j)%2==0:
                        continue
                    for v in combinations(range(k),n):
                        B = set(v)
                        d,u = len(A-B),len(B-A)
                        assert n-l==j-l+u-d
                        assert d+u==1 or d+u>=3
                        if d+u==1:
                            missing.update(A-B)
                        tested += 1
                assert (missing==A)==(j>=l+1)
                if missing==A:
                    # For j=l+1 this first matrix has a single coordinate per row.
                    for t in range(1,9):
                        rank_bound = comb(t+j-l-2,j-l-1)
                        if rank_bound>=j:
                            assert t>=2 and j>=l+2
                            choices += 1
    print("subset and degree checks",tested,"admissible first-matrix ranks",choices)
