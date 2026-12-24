"""Loss on a scalar line, exterior coefficients and partition bounds."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, isqrt
assert __debug__


def partitions(n):
    p = [1]+[0]*n
    for l in range(1, n+1):
        for r in range(l, n+1):
            p[r] += p[r-l]
    return p


def main():
    stats = Counter()
    p = partitions(1400)
    for n in range(2, len(p)):
        assert (p[n]-p[n-1])*(n+1) >= p[n]
        m = 1+isqrt(9*n-1)
        for k in range(n+1):
            assert (p[n-k] << (k//m)) <= p[n]
            stats["partition shifts"] += 1
    for F in (7, 11, 22, 48, 64):
        # Multiply the distinct-letter factors one at a time.
        D = [Counter() for i in range(F+2)]
        D[0][0] = 1
        for i in range(F+1):
            for h in range(i+1, 0, -1):
                for s, c in D[h-1].items():
                    D[h][s+i] += c
        for h in range(1, F+2):
            assert sum(D[h].values()) == comb(F+1, h)
            w = F-h+1
            # Compute the rectangular coefficients by a bounded product.
            v = [1]+[0]*(h*w)
            for b in range(1, h+1):
                for j in range(b, len(v)):
                    v[j] += v[j-b]
                for j in range(len(v)-1, w+b-1, -1):
                    v[j] -= v[j-w-b]
            for d, val in enumerate(v):
                s = comb(h, 2)+d
                assert val == D[h][s]
                ans = val-D[h][s-1]
                assert ans <= p[d]
                if d >= 2:
                    lower = p[d]-p[d-1]
                    if d > min(w, h):
                        lower -= 2*d*p[d-min(w, h)-1]
                    assert ans >= lower
                    stats["strict lower bounds"] += lower > 0
                stats["negative away from boundary"] += ans < 0
                stats["rectangle coefficients"] += 1
                if d > 10:
                    continue
                for Y in (Q(h), Q(3*h+2, 3), Q(4*h-1, 4)):
                    r = -(-Y.numerator//Y.denominator)
                    lhs = s+sum(Y-i for i in range(r))-h*Y
                    rhs = d+((h-Y-Q(1, 2))**2-(r-Y-Q(1, 2))**2)/2
                    assert lhs == rhs >= 0
                    stats["exact scalar losses"] += 1
    for k, v in sorted(stats.items()):
        print(k, v)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
