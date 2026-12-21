"""Compare (25) with exact coefficients in the three interpolation fibers."""
from math import exp, expm1, log, pi
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "linear-area"))
from saddle import factors, coefficient as reference, cumulants

assert __debug__


def coefficient(factors, d, w, k):
    # A term through degree k uses at most k // m mixed letters, where
    # m is the smallest exponent in such a letter. One bit pays for each.
    m = min((i for i, mix, c in factors if mix), default=k+1)
    bits = k//m
    v = [1 << bits]+[0]*k
    for i, mixed, c in factors:
        for _ in range(abs(c)):
            for j in (range(i, k+1) if c > 0 else range(k, i-1, -1)):
                val = v[j-i]
                if mixed:
                    val = w*val+(2-w)*(v[j-i-d] if j >= i+d else 0)
                    assert val % 2 == 0
                    val //= 2
                v[j] += val if c > 0 else -val
    num = v[k]-(v[k-d] if k >= d else 0)
    assert num > 0
    return log(num)-bits*log(2)


print("a d p K m mixture a*t estimate/exact")
for a, d, k, m, groups in [
        (80, 1, 360, 2, {1: (20, 10, 4), 2: (5, 5, 3)}),
        (120, 4, 900, 9, {1: (1,)*21, 2: (7, 6, 5), 17: (1,)}),
        (180, 1, 1600, 3, {1: (25, 12, 2), 2: (14, 4), 60: (1,)}),
        (256, 3, 4000, 7, {1: (29, 18), 2: (15, 5, 4), 3: (18,), 48: (1,)}),
        (360, 1, 6200, 25, {1: (35, 32, 20, 7), 2: (24, 11, 3), 100: (1,)}),
        (512, 2, 10000, 20, {1: (130, 20, 7), 2: (45, 21, 4), 123: (1,)})]:
    p = 2*m+sum(i*sum(v) for i, v in groups.items())
    assert 3*a//4 <= p < a
    f = factors(a, a+d, groups, m)
    for w in range(3):
        actual = coefficient(f, d, w, k)
        if a <= 120:
            assert abs(actual-reference(f, d, w, k)) < 1e-9
        lo, hi = 0.1/a, 1.
        for j in range(65):
            t = (lo+hi)/2
            val, mu, var = cumulants(f, d, w/2, t)
            if mu > k:
                lo = t
            else:
                hi = t
        assert abs(mu-k) < 1e-6 and var > 0
        estimate = val+k*t+log(-expm1(-d*t))-log(2*pi*var)/2
        ratio = exp(estimate-actual)
        assert abs(ratio-1) < .12
        print(a, d, p, k, m, w/2, "%.4f %.6f" % (a*t, ratio))
