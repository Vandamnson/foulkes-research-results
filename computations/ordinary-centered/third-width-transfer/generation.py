"""Incidence obstructions and the shuffle size test. Standard library."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb


def eligible(nu):
    z = nu.count(nu[0])
    m = len(nu)
    q = nu[0]
    excess = sum(max(i-2, 0) for i in nu)
    return q <= m+1 and (q+excess <= m+1 or sum(nu)+q+comb(q, 2) < 3*(m+1))


def shuffles(nu):
    for t in range(1, len(nu)+1):
        for h in range(nu[t] if t < len(nu) else 0, nu[t-1]):
            rho = tuple(i for i in tuple(k-1 for k in nu[:t])+(h,)+nu[t:] if i)
            if sum(rho) >= 2*len(rho)+rho.count(1):
                yield t, h, rho


def tests():
    counts = Counter()
    # Encode supports off the common site, ignoring order of the sites.
    for q, stop in [(3, 12), (4, 9), (5, 7)]:
        weights = [bin(i).count("1") for i in range(1 << q)]
        for s in range(q+1, stop+1):
            for row in combinations_with_replacement(range(1 << q), s-1):
                heights = [1+sum((i >> j) & 1 for i in row) for j in range(q)]
                if min(heights) < 3:
                    continue
                # Only need one order of the columns, as before fixing minors.
                if heights != sorted(heights, reverse=True):
                    continue
                nu = tuple(sum(h >= i for h in heights) for i in range(3, heights[0]+1))
                if not eligible(nu):
                    continue
                e = [q]+[weights[i] for i in row]
                counts[q, "eligible configurations"] += 1
                for j in range(1, q-1):
                    assert sum(v >= j+2 for v in e) < s-j
                if min(e) >= 2:
                    twos = [i for i in row if weights[i] == 2]
                    assert len(twos) > len(set(twos))
                    counts[q, "top obstructions killed by a transposition"] += 1
    for v in range(1, 15):
        for w in range(15):
            for f in range(15):
                nu = (3,)*v+(2,)*w+(1,)*f
                m = len(nu)
                if w+f >= 2:
                    assert eligible(nu)
                expected = []
                if not f:
                    expected.append((v, 2, (2,)*(m+1)))
                if not w:
                    expected.append((m, 0, (2,)*v))
                assert sorted(expected) == list(shuffles(nu))
                counts[3, "tails checked against the complete shuffle list"] += 1
    for q in range(3, 14):
        for count in range(1, 5):
            for extras in range(4):
                top = (q,)*count+(3,)*extras
                v = len(top)
                e = sum(i-3 for i in top)
                f = (v+e+q-3-top.count(q))//2+1
                w = max(e//2+1, e+q-1-f)
                nu = top+(2,)*w+(1,)*f
                assert eligible(nu) and not list(shuffles(nu))
                counts[0, "padded tails with empty list"] += 1
    for (q, label), v in sorted(counts.items()):
        print("width "+str(q) if q else "various widths", label, v)


if __name__ == "__main__":
    tests()
