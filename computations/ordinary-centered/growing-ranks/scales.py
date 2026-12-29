"""Exact checks of (12) and both counts of independent pairs."""
from math import prod
from random import Random

rng = Random(19287412)


def shape(d, r):
    if r == 1:
        return [d]
    kind = rng.randrange(3)
    if kind == 1:
        return [d - r + 1] + [1] * (r - 1)
    if kind == 2:
        return [d // r + 1] * (d % r) + [d // r] * (r - d % r)
    cuts = [0] + sorted(rng.sample(range(1, d), r - 1)) + [d]
    return sorted((y - x for x, y in zip(cuts, cuts[1:])), reverse=True)


def power_scale(parts):
    # Return (c,h) for the scale c^(1/h). Equality is inactive.
    c = h = 1
    for x in sorted(parts, reverse=True):
        if x**h <= c:
            break
        c *= x
        h += 1
    active = [x for x in parts if x**h > c]
    assert len(active) == h - 1 and prod(active) == c
    return c, h


def check_count(alpha, beta, m, shift, c, h):
    d = sum(alpha)

    def scaled(x, up=False):
        bound = x**h
        low, high = 0, x + 1
        while high - low > 1:
            mid = (low + high) // 2
            if c * mid**h <= bound:
                low = mid
            else:
                high = mid
        return low + int(up and c * low**h != bound)

    r0 = m**10
    first = (scaled(20 * r0 * d) - scaled(10 * r0 * d, up=True) + 1) // 2
    assert first**h * c >= d**h
    pairs = first * (scaled(d) + 1)**shift
    pairs *= prod(scaled(x) + 1 for x in alpha[1:] + beta[1:])
    assert pairs**h >= c


def check(alpha, beta, g):
    d = sum(alpha)
    assert d == sum(beta)
    m = len(alpha) + len(beta) + g
    entries = alpha + beta[1:]
    bpow, k = power_scale(entries)
    npow, h = power_scale(entries + [d] * g)
    # N^(k+g) >= d^g B^k and B^k <= d^(k-1).
    assert npow**(k + g) >= (d**g * bpow)**h
    assert bpow <= d**(k - 1)
    assert bpow**2 >= alpha[0]**k and npow**2 >= d**h
    check_count(alpha, beta, m, 0, bpow, k)
    check_count(alpha, beta, m, g, npow, h)


for d in range(1, 40):
    for g in (1, 2, 7, 17):
        check([d], [d], g)
        check([1] * d, [1] * d, g)
        check([d**2, d], [d**2 + d], g)
print("Checked 468 boundary examples including exact ties and d=1")
for _ in range(4000):
    r, p, g = (rng.randrange(1, 30) for _ in range(3))
    d = rng.randrange(50, 10**10)
    check(shape(d, r), shape(d, p), g)
print("Checked 4,000 sampled pairs of shapes using integer arithmetic")
