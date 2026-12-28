"""Degree budgets for the matching construction and its last donor."""
from itertools import product
from math import comb
from collections import Counter

assert __debug__


def run():
    cases = Counter()
    for p,h,g,leaves,pairs in product(range(6),range(7),range(6),
                                     (8,10,12),range(16,30)):
        if h==0 and g:
            continue
        # h marked positions, q total incidences on them.
        # There are "pairs" two-leaf edges, and p collections of stars.
        q = 2*h+g
        k = p*leaves+q+pairs
        if k%2==0:
            continue
        low = p*leaves+q+2*pairs
        s = p+h+low
        assert s>=k
        # Remove one leaf edge and one matching edge per guard, three
        # matching edges at u and the paired edges at every center.
        rem = k-p*leaves-2*h-3
        rem_low = low-p*leaves-3*h-6
        assert rem>=8 and rem%2==0 and rem+2<=rem_low
        assert h+h+p*leaves+rem == k-3
        for a in (s,s+1,s+7):
            D = a+1-k
            zeros = a-s
            used = low-(h+p*leaves+rem)
            assert zeros+used+p == D+2
            assert zeros<=D
            assert zeros+used <= D+1 if p else zeros+used == D+2
            if not p:
                # Fixing the last of two labels gives a nonempty set
                # of common earlier choices.
                assert comb(rem_low-2,rem-1)>0
                cases["equal last"] += 1
            else:
                cases["strict last"] += 1
    print("matching budgets",dict(sorted(cases.items())))


def zero_count():
    count = 0
    for s in range(2,81):
        p = max(8,s+s%2)
        k = 2*(p+4)*s*s
        assert k > (p+3)*comb(s,2)
        for a in (k,k+1,k+5):
            D = a+1-k
            leaves = k-p-3
            n = a-s
            assert n>=D+5 and n-(p-s)-leaves == D+2
            count += 1
    print("bounded support budgets",count)


if __name__ == "__main__":
    run()
    zero_count()
