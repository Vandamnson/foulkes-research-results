"""Check the reflection sign and the logarithmic derivatives by exact arithmetic."""
from fractions import Fraction as Q
from functools import cache
from rows import original, evaluate, reflected, start

assert __debug__


def series(data):
    a, b, m, n = data
    B0 = start(a, m, n)
    D = a*b-m-n-2*B0
    ds = evaluate(original, *data)[B0:]
    half = []
    u = 0
    for z in ds:
        u += z
        half.append(u)
    assert min(half) > 0 and half[0] == 1
    full = half + list(reversed(half[:(D+1)//2]))
    assert len(full) == D+1

    def weight(j):
        if abs(j) > D or (j-D) % 2:
            return 0
        return full[(D-j)//2]

    for K, expected in enumerate(ds):
        s = D-2*K
        # Twice the constant term against -2 sinh((s+1)xi/2) sinh(xi/2).
        value = -sum(x*y*weight(-x*(s+1)-y) for x in (-1, 1) for y in (-1, 1))
        assert value == 2*expected
    return full, len(ds)


def check(q, data, full):
    @cache
    def string(i):
        assert i > 0
        if q == 1:
            return Q(i), Q(i-1, 2), Q(i*i-1, 12)
        coeffs = [q**j for j in range(i)]
        z = sum(coeffs)
        m = sum(j*v for j, v in enumerate(coeffs))/z
        return z, m, sum((j-m)**2*v for j, v in enumerate(coeffs))/z

    def combine(a, b):
        return a[0]*b[0], a[1]+b[1], a[2]+b[2]

    def invert(a):
        return 1/a[0], -a[1], -a[2]

    @cache
    def fact(i):
        assert i >= 0
        if not i:
            return Q(1), Q(0), Q(0)
        return combine(fact(i-1), string(i))

    a, b, m, n = data
    B0 = start(a, m, n)
    p0 = p1 = p2 = 0
    count = 0
    for B, rectangles, nums, dens in reflected(*data):
        K = B-B0
        w = (q**K, Q(K), Q(0))
        for r, s in rectangles:
            w = combine(w, combine(fact(r+s), invert(combine(fact(r), fact(s)))))
        for i in nums:
            w = combine(w, string(i))
        for i in dens:
            w = combine(w, invert(string(i)))
        mass, mean, var = w
        p0 += mass
        p1 += mass*mean
        p2 += mass*(mean*mean+var)
        count += 1

    z = sum(v*q**i for i, v in enumerate(full))
    mu = sum(i*v*q**i for i, v in enumerate(full))/z
    V = sum((i-mu)**2*v*q**i for i, v in enumerate(full))/z
    assert (p0, p1/p0, p2/p0-(p1/p0)**2) == (z, mu, V)
    if q == 1:
        assert mu*2 == len(full)-1
    return count


if __name__ == "__main__":
    pairs = [(a, a+d, m, n) for a in range(3, 10) for d in range(1, 5)
             for m in range(1, a-1) for n in range(1, m+1)]
    pairs += [(16, 19, 12, 9), (32, 36, 27, 27), (40, 45, 34, 26)]
    totals = {r: 0 for r in [Q(1), Q(3, 4), Q(1, 3)]}
    tests = 0
    for data in pairs:
        f, n = series(data)
        tests += n
        for q in totals:
            totals[q] += check(q, data, f)
    print("profiles", len(pairs), "reflection signs", tests)
    for q, count in totals.items():
        print("q", q, "rational terms", count, "exact mass, mean and variance agree")
