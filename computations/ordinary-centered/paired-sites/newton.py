"""Second source calculation using cycles of every length on the full site sum."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, combinations_with_replacement


def search(n, core, h, gap=2):
    modes = []
    for degree in (gap, gap+1, gap+2):
        group = []
        for indices in combinations_with_replacement(range(4), degree):
            group.append(tuple(indices.count(i) for i in range(4)))
        modes.append(group)

    @lru_cache(None)
    def moves(wt):
        # Compress permutations only on the four positive weights.
        out = []
        for j in range(1, min(n, wt[0])+1):
            cols = []
            for group in modes:
                terms = Counter()
                for v in group:
                    z = tuple(a-j*b for a, b in zip(wt, v))
                    if min(z) >= 0:
                        terms[tuple(sorted(z, reverse=True))] += 1
                cols.append(tuple(terms.items()))
            if not cols[0]:
                break
            out.append(tuple(cols))
        return out

    @lru_cache(None)
    def constant(wt, b):
        # The two reciprocal factors at site count zero have absolute
        # coefficient [t^b] prod_i (1+t+...+t^wt_i).
        a = [1]+[0]*b
        for u in wt:
            a = [sum(a[max(0, i-u):i+1]) for i in range(b+1)]
        return a[b]*(-1)**sum(wt)

    @lru_cache(None)
    def value(t, wt, b):
        a = sum(wt)-gap*t-b
        assert a >= b >= 0
        if t == 0:
            return constant(wt, b)
        ans = 0
        for j, (empty, single, pair) in enumerate(moves(wt), 1):
            if j > t:
                break
            for u, count in empty:
                ans += count*value(t-j, u, b)
            if a >= j:
                sg = 1 if j % 2 else -1
                small = min(a-j, b)
                for u, count in single:
                    ans += sg*count*value(t-j, u, small)
                    if b >= j:
                        ans += sg*count*value(t-j, u, b-j)
            if b >= j:
                for u, count in pair:
                    ans += count*value(t-j, u, b-j)
        assert ans % t == 0
        return ans//t

    ans = 0
    assert sum(core) == gap*n+2*h
    for pi in permutations(range(4)):
        wt = tuple(sorted((x+pi[i]-i for i, x in enumerate(core)), reverse=True))
        if min(wt) >= 0:
            sign = (-1)**sum(x > y for i, x in enumerate(pi) for y in pi[i+1:])
            ans += sign*(value(n, wt, h)-value(n, wt, h-1))
    print("n", n, "core", core, "h", h, "states", value.cache_info().currsize, "coefficient", ans)
    value.cache_clear()
    moves.cache_clear()
    constant.cache_clear()
    return ans


assert search(6, (7, 5, 4, 0), 2) == 3
assert search(15, (18, 18, 18, 0), 12) == 11
assert search(16, (18,)*4, 12, 3) == 1431
assert search(19, (22, 22, 22, 2), 15) == 569
