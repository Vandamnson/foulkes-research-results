"""Recheck the finite table using torus weights before Weyl alternation.

Use the multiset generating function and sort weights for symmetry. Count
by the cycle containing a marked position (formal logarithmic derivative).
No reduction by a shifted-exponent interlacing rule is used.
"""
from functools import cache
from itertools import permutations
from collections import Counter
assert __debug__


def compositions(d, h):
    if h == 1:
        yield (d,)
    else:
        for u in range(d+1):
            for rest in compositions(d-u,h-1):
                yield (u,)+rest


def trace(h, qs):
    monomials = list(compositions(h,h))

    @cache
    def count(a):
        m,rem = divmod(sum(a),h)
        assert rem == 0 and min(a) >= 0
        if m < 2:
            return 1
        # A monomial and the length of a marked cycle determine its
        # contribution. Cache by ordinary sorted weight.
        ans = 0
        for v in monomials:
            limit = min(x//y for x,y in zip(a,v) if y)
            for length in range(1,limit+1):
                t = tuple(sorted(x-length*y for x,y in zip(a,v)))
                ans += count(t)
        r,rem = divmod(ans,m)
        assert rem == 0
        return r

    for q, target in qs:
        signed = Counter()
        for p in permutations(range(h)):
            inv = sum(a>b for i,a in enumerate(p) for b in p[i+1:])
            signed[tuple(sorted(q+i-p[i] for i in range(h)))] += (-1)**inv
        value = sum(s*count(a) for a,s in signed.items() if s)
        print("h",h,"q",q,"central weight",count((q,)*h),
              "signed sum",value,flush=True)
        assert value == target
    count.cache_clear()


if __name__ == "__main__":
    trace(4, [(4,1),(8,3),(10,5)])
    trace(5, [(6,1),(10,6),(12,33),(14,370)])
