"""Checks for skew tableaux, orbit separation and harmonic histograms."""
from itertools import permutations, product, combinations
from functools import cache
from fractions import Fraction as Q
from math import comb, factorial


def part(n, cap=100):
    if not n:
        yield ()
    for t in range(min(cap, n), 0, -1):
        for a in part(n-t, t):
            yield (t,)+a


def skew():
    trials = 0
    for n in range(1, 14):
        for p in part(n):
            for k in range(n):
                for q in part(k):
                    if len(q) > len(p) or any(y > x for x, y in zip(p, q)):
                        continue
                    q = q+(0,)*(len(p)-len(q))
                    heights = [0]*(p[0]+1)
                    counts = [0]*(len(p)+1)
                    for x, y in zip(p, q):
                        prev = len(p)+1
                        for j in range(x, y, -1):
                            heights[j] += 1
                            t = heights[j]
                            assert t <= prev
                            prev = t
                            counts[t] += 1
                            assert t == 1 or counts[t] <= counts[t-1]
                    for h in range(len(p)+1):
                        assert sum(counts[h+1:]) == sum(max(0, t-h) for t in heights)
                    trials += 1
    print("skew fillings", trials)


def interpolate():
    trials = 0
    for t in range(3, 9):
        z = list(range(1, t))
        z.append(-sum(z))
        p2, p3 = (sum(x**k for x in z) for k in [2, 3])
        assert p2*p3
        val = [0, 0]
        for s in permutations(range(t)):
            w = [z[i] for i in s]
            x = 1
            for i in range(t):
                for j in range(t):
                    if i != j:
                        x *= (w[i]*p2*p3-z[j]*p2*p3)
            assert bool(x) == all(i == j for i, j in enumerate(s))
            inv = sum(i > j for k, i in enumerate(s) for j in s[k+1:])
            val[0] += x
            val[1] += (-1)**inv*x
            trials += 1
        assert val[0] == val[1] != 0
    print("ordered interpolation evaluations", trials)


def nullspace(weights, d):
    # Relations on symmetric or exterior powers in one letter per sign.
    # Use a transposed echelon basis in the histogram order.
    eps, n, k = weights
    from itertools import combinations_with_replacement
    choose = combinations if eps < 0 else combinations_with_replacement
    cols = [a for a in choose(range(k+1), n) if sum(a) == k]
    # Order by sum of squares, then lexicographic counts.
    cols.sort(key=lambda a: (sum(i*i for i in a),
                             tuple(a.count(i) for i in range(k+1))))
    pivots, free = {}, []
    for a in reversed(cols):
        z = {}
        for j, v in enumerate(a):
            if not v or (eps < 0 and j and a[j-1] == v-1):
                continue
            b = tuple(sorted(a[:j]+(v-1,)+a[j+1:]))
            z[b] = z.get(b, Q(0))+v*(d+v)
        while z:
            p = min(z)
            if p not in pivots:
                pivots[p] = {b: x/z[p] for b, x in z.items()}
                break
            c = z[p]
            for b, x in pivots[p].items():
                z[b] = z.get(b, Q(0))-c*x
                if not z[b]:
                    del z[b]
        else:
            free.append(a)
    return free


def harmonic():
    tests = products = 0
    for eps in [1, -1]:
        for d in range(3):
            lists = {}
            for n in range(2, 5):
                for k in range(17):
                    v = nullspace((eps, n, k), d)
                    # In this model multiplication by sum x_i y_i is
                    # injective, so contraction onto degree k-1 is onto.
                    def total(size):
                        return sum(len(p) <= n and (eps > 0 or
                            len(p) >= n-1 and len(set(p)) == len(p))
                            for p in part(size)) if size >= 0 else 0
                    assert len(v) == total(k)-total(k-1)
                    lists[n, k] = v
                    tests += 1
            for k in range(17):
                for l in range(17-k):
                    for a in lists[2, k]:
                        for b in lists[2, l]:
                            if not set(a).intersection(b):
                                assert tuple(sorted(a+b)) in lists[4, k+l]
                                products += 1
    print("harmonic leading spaces / disjoint products", tests, products)


if __name__ == "__main__":
    skew()
    interpolate()
    harmonic()
