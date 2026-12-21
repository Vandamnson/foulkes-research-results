"""Deleting a uniformly chosen coordinate at unequal weights and adding a slot."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from paths import child, minor, parts


def equal(v, n):
    q, r = divmod(v, n)
    return (q+1,)*r+(q,)*(n-r)


@cache
def weight(a, w):
    if sum(a) != sum(w):
        return 0
    if len(w) == 1:
        return int(w == a)
    return sum(weight(c, w[:-1]) for c in child(a) if sum(c) == sum(a)-w[-1])


@cache
def skew(a, removed):
    if not removed:
        return Counter({a: 1})
    out = Counter()
    for c in child(a):
        if sum(a)-sum(c) == removed[0]:
            out.update(skew(c, removed[1:]))
    return out


checked = varying = enlarged = labels = extra = 0
for n in range(3, 8):
    for total in range(n+1, 19):
        if total % n == 0:
            continue
        w = equal(total, n)
        for a in parts(total, n, total):
            K = weight(a, w)
            assert K > 0
            labels += 1
            for h in range(1, n):
                values = []
                for u in sorted(set(w)):
                    rest = list(w)
                    rest.remove(u)
                    val = sum(minor(c, h)*weight(c, tuple(rest))
                              for c in child(a) if sum(a)-sum(c) == u)
                    values.append((val, w.count(u)))
                assert sum(x*f for x, f in values) == n*K*minor(a, h)
                checked += 1
                varying += len(set(x for x, _ in values)) > 1
            s = min(n-1, 4)
            for rem in sorted(set(combinations(w, n-s))):
                keep = list(w)
                for x in rem:
                    keep.remove(x)
                old, new = 0, 0
                for c, times in skew(a, rem).items():
                    old += times*weight(c, tuple(keep))
                    new += times*weight(c+(0,), equal(sum(c), s+1))
                assert old == K
                want = equal(sum(keep), s+1)+rem
                assert new <= weight(a+(0,), want)
                extra += new < weight(a+(0,), want)
                assert weight(a+(0,), equal(total, n+1)) >= weight(a+(0,), want)
                enlarged += 1
assert varying > 0
print("Labels at nonintegral mean:", labels)
print("Random deletions, with unequal conditional means:", checked, varying)
print("Local enlargements with unchanged complementary weights:", enlarged)

print("Enlargements with extra local labels:", extra)
