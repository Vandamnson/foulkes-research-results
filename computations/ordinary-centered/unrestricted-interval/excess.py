"""Verify the all-row budget identity and its projection from each truncated rank."""
from collections import Counter
from itertools import product, combinations_with_replacement
from functools import cache
assert __debug__


@cache
def slack(p, budget):
    if not p:
        return budget
    return sum(slack(p[1:], budget-v*p[0]) for v in range(1+budget//p[0]))


def check():
    stats = Counter()
    for a in (4, 5, 6):
        for tail in combinations_with_replacement(range(7), a-2):
            rows = tail[::-1]
            B = 14
            for j in (1, 3, 5):
                deficit = sum(max(j-x, 0) for x in rows)
                excess = tuple(max(0, x-j) for x in rows)
                for K in range(3, a+1):
                    den = 15
                    kept = (1,)+tuple(2+i for i in range(K-2))
                    p = kept+(den,)*(a-K)
                    total = (B-j)*p[0]+sum(d*x for d, x in zip(excess, p[1:]))+slack(p, den)
                    old = B*kept[0]+sum(d*x for d, x in zip(rows, kept[1:]))+slack(kept, den)
                    outside = sum(abs(x-j) for x in rows[K-2:])
                    assert total+den*deficit <= old+den*(outside+K*j)
                    extra = slack(p, den)-slack(p[:1], den)
                    charges = sum((den-x)*v for x, v in zip(p[1:], excess))
                    for n in (a+1, a+2):
                        h0 = n-sum(excess)-deficit-(n-a)*j
                        if j == 1:
                            assert h0 == 2+sum(x > 0 for x in rows)-sum(excess)
                        lhs = (B-j)*p[0]+slack(p[:1], den)-den*h0
                        rhs = total+den*(deficit-a)+charges-extra+den*(n-a)*(j-1)
                        assert lhs == rhs
                        stats["budget identities"] += 1
                        stats["short row inside retained list"] += min(rows[:K-2]) < j
                        stats["excess after retained list"] += any(excess[K-2:])
                        stats["deficit and excess"] += deficit > 0 and any(excess)
                        stats["negative starting count"] += h0 < 0
    for k, v in sorted(stats.items()):
        print(k, v)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    check()
