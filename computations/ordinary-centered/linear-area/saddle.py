"""Diagnostic for (21) on individual lists, including an interpolated value of x."""
from collections import Counter
from math import exp, expm1, log, log1p, sqrt, pi, fsum

assert __debug__


def factors(a, b, lists, m):
    # Keys (i, True) stand for 1 - ((1-s) q^(i+d) + s q^i).
    # Signed multiplicity is positive for a denominator factor.
    counts = Counter()
    for i in range(1, a+1):
        counts[i, False] += 1
        counts[b+i, False] -= 1
    j = m
    for i, shape in lists.items():
        j += sum(shape)
        for row, n in enumerate(shape):
            for col in range(n):
                h = n-col+sum(l > col for l in shape[row+1:])
                counts[h, False] += 1
                counts[a+1-i-int(i == 1)+col-row, True] -= 1
    for i in range(j):
        counts[a-i, False] -= 1
        counts[b-i, False] -= 1
        counts[a+b-i, False] += 1
        counts[a-i, True] += 1
    return [(i, mix, c) for (i, mix), c in counts.items() if c]


def coefficient(fac, d, twice_s, k):
    # Scale by a power of two for every mixed factor, with exact divisions.
    bits = sum(abs(c)*(k//i+1) for i, mix, c in fac if mix)
    v = [1 << bits]+[0]*k
    for i, mix, c in fac:
        for _ in range(abs(c)):
            for j in (range(i, k+1) if c > 0 else range(k, i-1, -1)):
                h = v[j-i]
                if mix:
                    h = twice_s*h+(2-twice_s)*(v[j-i-d] if j >= i+d else 0)
                    assert h % 2 == 0
                    h //= 2
                v[j] += h if c > 0 else -h
    y = v[k]-(v[k-d] if k >= d else 0)
    assert y > 0
    return log(y)-bits*log(2)


def cumulants(fac, d, s, t):
    z, mu, var = [], [], []
    for i, mix, c in fac:
        left = s if mix else 1
        x, y = left*exp(-i*t), (1-left)*exp(-(i+d)*t)
        den = 1-(x+y)
        u = (i*x+(i+d)*y)/den
        z.append(-c*log1p(-x-y))
        mu.append(c*u)
        var.append(c*((i*i*x+(i+d)**2*y)/den+u*u))
    return fsum(z), fsum(mu), fsum(var)


def main():
    print("a d p K s a*t estimate/exact for a single list")
    for a, d, k in ((128, 1, 1400), (256, 3, 4600), (512, 1, 13000)):
        p = a//64
        # The distinguished factor has size two, the other factors use p-2.
        lists = {1: (1,)*(p-2-2*(p//4)), 2: (p//4,)} if p >= 4 else {}
        assert sum(i*sum(r) for i, r in lists.items())+2 == p
        fac = factors(a, a+d, lists, 1)
        for w in range(3):
            exact = coefficient(fac, d, w, k)
            lo, hi = 0.01/a, 1.
            for _ in range(60):
                t = (lo+hi)/2
                val, mu, var = cumulants(fac, d, w/2, t)
                if mu > k:
                    lo = t
                else:
                    hi = t
            assert abs(mu-k) < 1e-6 and var > 0
            est = val+k*t+log(-expm1(-d*t))-log(2*pi*var)/2
            ratio = exp(est-exact)
            print(a, d, p, k, w/2, "%.4f %.6f" % (a*t, ratio))
            assert abs(ratio-1) < 0.1


if __name__ == "__main__":
    main()
