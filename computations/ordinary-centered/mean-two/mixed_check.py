"""Direct ordinary coefficient checks in the three free families."""
import sys
from collections import Counter
from functools import cache
from math import comb

sys.path.insert(0, "../root-contraction")
import involution
from cluster import hw


def test(nu, end):
    m = len(nu)
    p = sum(nu)
    bound = comb(comb(end + m + 1, end) + end - 1, end)
    involution.BITS = bound.bit_length() + 2
    involution.B = 1 << involution.BITS

    @cache
    def character(n, c):
        if n < m + 2 or c < 1 or n*c < p + 2*nu[0]:
            return {}
        return hw(involution.direct(n, c, nu))

    def gap(a, b, B):
        weight = a*b - p - 2*B
        if weight < 0:
            return 0
        return character(b, a).get(weight, 0) - character(a, b).get(weight, 0)

    tally = Counter()
    for b in range(m + 2, end + 1):
        for a in range(1, b):
            for B in range(nu[0], (a*b - p)//2 + 1):
                z = a*b - p - 2*B
                A, C, D, E = (gap(u, v, B) for u, v in
                              ((a,b),(a,b-1),(a-1,b),(a-1,b-1)))
                assert A >= 0 and A-C >= D-E >= 0, (nu, a, b, B, A, C, D, E)
                tally[1 + (z >= a) + (z >= b) + (z >= a+b-1)] += 1
                tally[5] += A-C > D-E
    print(nu, end, *(tally[i] for i in range(1,6)), flush=True)
    involution.partial.cache_clear()
    involution.coeff.cache_clear()


if __name__ == "__main__":
    assert __debug__
    print("tail max-b one-legal two-legal three-legal four-legal strict")
    for shape in ((3,2,1), (3,3,2,1), (4,2,1), (4,4,2,1),
                  (5,2,2,1,1,1), (6,2,2,1,1,1,1)):
        test(shape, len(shape)+5)
