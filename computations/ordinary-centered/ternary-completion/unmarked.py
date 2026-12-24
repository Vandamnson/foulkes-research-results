"""Exact tests of the unmarked coefficient, its cost and the changed cap."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-extras"))
from characters import choices
from check import minimum
assert __debug__


@cache
def coefficient(c, n, k, P, R, gain):
    if k < 0:
        return 0
    # Delta = 1 - x - u/x + xu + u^2/x - u^2.
    terms = [(0,0,1), (1,0,-1), (-1,1,-1), (1,1,1), (-1,2,1), (0,2,-1)]
    return sum(sign*choices(c, n, k, P-v, R-i, (), gain)
               for v,i,sign in terms)


def main():
    totals = Counter()
    for n, c in [(4, 6), (5, 6), (6, 7), (7, 7), (8, 8), (9, 8)]:
        for k in range(5):
            for R in range(9):
                for P in range(R, 19):
                    if 2*P+R > n*(c-1)+max(0,k-1)*c:
                        continue
                    A = coefficient(c,n,k,P,R,True)
                    assert A == coefficient(c,n,k,P,R,False)-coefficient(c,n,k-1,P,R,False)
                    assert A >= 0
                    D = coefficient(c+2,n,k-1,P,R,False)-coefficient(c,n,k-1,P,R,False)
                    totals["dominant coefficients"] += 1
                    totals["empty multiset"] += k == 0
                    totals["positive"] += A > 0
                    totals["nonzero changes"] += D != 0
                    hit = False
                    for p,q in [(1,1), (5,4), (3,2), (2,1), (3,1), (9,2)]:
                        F, last = minimum(n,p,q)
                        cost = q*P+p*R
                        if A:
                            assert cost >= F+k*q
                            hit |= cost == F+k*q
                            totals["support comparisons"] += 1
                        if D:
                            assert cost >= F-last+c*q
                            totals["new diagonal comparisons"] += 1
                    totals["positive attaining a minimum"] += hit
        choices.cache_clear()
        coefficient.cache_clear()
    for key, val in sorted(totals.items()):
        print(key, val)
    assert min(totals.values()) > 0


if __name__ == "__main__":
    main()
