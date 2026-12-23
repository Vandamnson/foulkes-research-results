"""Check the shifted coefficient against ordinary cycle traces."""
from functools import cache
from pathlib import Path
import sys
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-extras"))
from characters import splits, correction, parts, oracle, marked, choices, contracted
assert __debug__


@cache
def shifted(c, s, t, v, i, labels):
    # v already includes the -1 for each of the t multiset letters.
    if min(s, t, v+t, i) < 0 or v+i+sum(labels) > (s+t)*(c-1):
        return 0
    if s+t == 0:
        return int(v+i+sum(labels) == 0)
    # Take a cycle in the multiset first. The zero pair is excluded only
    # for an unmarked multiset letter. Marked v can be negative.
    size = t or s
    total = 0
    for cycle in range(1, size+1):
        sign = -1 if t == 0 and cycle % 2 == 0 else 1
        for deg, rest in splits(labels, cycle):
            cap = c-deg-int(t == 0)
            for b in range(min(cap, i//cycle)+1):
                for a in range(min(cap-b, (v+t)//cycle)+1):
                    if t and deg == a == b == 0:
                        continue
                    ns, nt = (s, t-cycle) if t else (s-cycle, t)
                    total += sign*shifted(c, ns, nt, v-cycle*(a-int(t > 0)),
                                          i-cycle*b, rest)
    assert total >= 0 and total % size == 0
    return total//size


def gain(n, c, L, M, Q, gamma):
    k = n+1-L
    total = 0
    # Work at x^(M-k). A crossing has one r, and x-degree -1 or 0.
    pad = k+sum(gamma)+3
    for (v, i, P, _), weight in correction(M-k+pad, Q+pad, gamma, (), True):
        for extra, rem in splits(P, 1):
            for ell in range(extra, k+1):
                for dx in range(ell-extra+1):
                    for du in range(ell-extra-dx+1):
                        total += (-1)**ell*weight*shifted(
                            c, L+ell, k-ell, v-pad+ell-dx, i-pad-du, rem)
    return total


def main():
    all_stats = Counter()
    for n, c, d in [(5, 5, 2), (6, 6, 3), (7, 6, 2), (8, 7, 3)]:
        stats = Counter()
        for L in range(4, n+1):
            k = n+1-L
            for m in range(1, 5):
                for gamma in parts(m):
                    if len(gamma) > L-3:
                        continue
                    for Q in range(gamma[0], min(4, 14-m-L)+1):
                        for M in range(Q, min(10, (n*c-L-Q-m)//2)+1):
                            a = (L, M, Q, gamma)
                            base = oracle(n, c, *a)
                            G = gain(n, c, *a)
                            D = marked(n, c+d, *a)-marked(n, c, *a)
                            assert G == oracle(n+1, c, *a)-base >= 0, (n, c, a, G)
                            assert D == oracle(n, c+d, *a)-base
                            stats["steps"] += 1
                            stats["positive gain"] += G > 0
                            stats["nonzero cap change"] += D != 0
                            stats["negative requested x degree"] += M < k
                            stats["positive gain at negative x degree"] += M < k and G > 0
                            stats["multiple marked rows"] += len(gamma) > 1
                            stats["at least two missing rows"] += k >= 2
        print("outer, cap, cap step", n, c, d, "steps", stats["steps"])
        all_stats.update(stats)
        for fn in shifted, choices, contracted:
            fn.cache_clear()
    for key, value in sorted(all_stats.items()):
        print(key, value)
    assert min(all_stats.values()) > 0


if __name__ == "__main__":
    main()
