"""Two leading letters and arbitrary excess and deficit. Check against cycle traces."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-deviations"))
from exact import reference, splits, alternant, parts
assert __debug__


@cache
def raw(n, f, k, p, r, M, omit):
    # k symmetric sites of cap f+1, n-k exterior ones of cap f.
    if M < 0 or not 0 <= k <= n or M+sum(p)-sum(r) > n*f+k:
        return 0
    if n == 0:
        return int(not (M or sum(p) or sum(r)))
    degree = k or n
    ans = 0
    for b in range(1, degree+1):
        sign = 1 if k or b%2 else -1
        for i, u in splits(p, b):
            for h, v in splits(r, b):
                hi = min(M//b, f+(k > 0)+h-i)
                lo = int(omit and k and not i)
                for x in range(lo, hi+1):
                    ans += sign*raw(n-b, f, max(0, k-b), u, v, M-b*x, omit)
    assert ans >= 0 and ans % degree == 0
    return ans//degree


@cache
def shifts(p, r, k, one):
    # p, r are the auxiliary diagrams, k the requested y exponent.
    poly = Counter()
    for u, i in alternant(p):
        for v, j in alternant(r):
            poly[u+v+(k, 0)] += i*j
    def factor(indices, step, inverse=False):
        for mon, c in list(poly.items()):
            if not c:
                continue
            z = list(mon)
            for h in range(1, min(mon[i] for i in indices)+1 if inverse else 2):
                for i in indices:
                    z[i] -= 1
                z[-1] -= step
                if min(z[:-1]) >= 0:
                    poly[tuple(z)] += (-1)**h*c
    Y = len(p)+len(r)
    for i in range(len(p)):
        factor((i,), 0)
        factor((i,), -1)
        if one:
            factor((i, Y), 0, True)
        for j in range(len(p), Y):
            factor((i, j), 0)
    for j in range(len(p), Y):
        factor((j,), 0)
        factor((j,), 1)
    if one:
        for s in (0, 1):
            factor((Y,), s, True)
    z = Counter()
    for key, c in poly.items():
        a = tuple(sorted(key[:len(p)], reverse=True))
        b = tuple(sorted(key[len(p):Y], reverse=True))
        z[a, b, key[-2], key[-1]] += c
    return [(u, c) for u, c in z.items() if c]


def calc(n, f, B, tail, j, omit=False):
    excess = tuple(x-j for x in tail if x > j)
    full = tail+(0,)*(n-2-len(tail))
    deficit = () if j == 1 else tuple(j-x for x in reversed(full) if x < j)
    k = n-2-len(tail) if j == 1 else 0
    total = 0
    for (u, v, l, d), coeff in shifts(excess, deficit, k, j == 1):
        x = B-j+d
        total += coeff*(raw(n, f-j, l, u, v, x, omit)-raw(n, f-j, l, u, v, x-1, omit))
    return total


def main():
    stats = Counter()
    for a in (3, 4, 5, 6):
        b = a+1
        for size in range(1, 12):
            for tail in parts(size):
                if len(tail) > a-2 or tail[0] > 7:
                    continue
                for B in range(tail[0], min((a*b-size)//2, 11)+1):
                    lam = (a*b-B-size, B)+tail
                    source, target = reference(lam, a, b), reference(lam, b, a)
                    assert target >= source >= 0
                    stats["adjacent comparisons"] += 1
                    stats["strict comparisons"] += target > source
                    for j in (1, 3):
                        if B < j or a < j:
                            continue
                        if j == 3 and sum(abs(x-j) for x in tail+(0,)*(b-2-len(tail))) > 9:
                            continue
                        p = calc(a, b, B, tail, j)
                        q = calc(b, a, B, tail, j)
                        assert (p, q) == (source, target), (a, j, lam, p, q, source, target)
                        stats["paired base "+str(j)] += 1
                        stats["top tie"] += B == tail[0]
                        stats["positive source"] += source > 0
                        h0 = b-sum(abs(x-j) for x in tail+(0,)*(b-2-len(tail)))
                        stats["positive target with negative h0"] += h0 < 0 and target > 0
                        if j == 1:
                            gain = calc(b, a, B, tail, 1, True)
                            mid = calc(a, a, B, tail, 1)
                            assert gain == target-mid
                            assert gain-(source-mid) == target-source
                            stats["nonzero cap change"] += source != mid
                        else:
                            stats["both marked colors"] += tail[0] > j
        raw.cache_clear()
        shifts.cache_clear()
    for k, v in sorted(stats.items()):
        print(k, v)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
