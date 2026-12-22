"""Direct odd-column expansions near both thresholds, plus a small finite survey."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb, prod

from characters3 import machine, digit, lists
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"column-profile"))
from transposed import alternating

assert __debug__


def boundaries(a, b, h):
    x, y, z = h
    return (1+z+(a-1-x)+comb(max(0, 2+x-y-z), 2),
            3+3*(b-2)-2*x-y+comb(max(0, sum(h)-2*b+6), 2))


def small(a, b):
    bound = comb(8*(b+1)+b, b)*comb(b+2, 2)**3*12
    bits = bound.bit_length()+2
    S, T = machine(b, bits), machine(a, bits)
    stats = Counter()
    example = None
    for w in combinations_with_replacement(range(1, a-1), 3):
        h = w[::-1]
        if abs(sum(h)-2*a) > 3:
            continue
        val = sum(T(*v) for v in lists(b, h))-sum(S(*v) for v in lists(a, h))
        t = max(boundaries(a, b, h))
        for B in range(3, (a*b-sum(h))//2+1):
            v = digit(val, bits, B)
            assert v >= 0, (a, b, h, B, v)
            stats["dominant"] += 1
            stats["strict"] += v > 0
            if (v > 0) != (B >= t) or (B == t and v != 1):
                stats['outside predicted behavior'] += 1
                example = example or (h, B, t, v)
    print("small", a, b, dict(stats), "first exception (h,B,threshold,difference)", example)


@cache
def splits(s, k):
    if k == 1:
        return ((s,),)
    return tuple((j,)+v for j in range(s+1) for v in splits(s-j, k-1))


def raw(n, f, h, c, upper, bits):
    # Directly expand the eight monomial factors of (6). For odd c the
    # empty and pair factors are exterior. Do not group any Schur factors.
    u = 3-c
    p = h[c:]+tuple(n-2-i for i in h[:c][::-1])
    R = n-sum(p)
    assert R > 1
    offset = c+comb(R, 2)
    cap = upper-offset
    if cap < 0:
        return offset, 0, 0
    mask = (1 << (bits*(cap+1)))-1
    q = 1 << bits
    F = f-c+1
    letters = (-1,)*u+(1,)*c
    crossings = tuple((i, j) for i in range(u) for j in range(u, 3))

    @cache
    def rect(a, b):
        if min(a, b) < 0:
            return 0
        if min(a, b) == 0:
            return 1
        return (rect(a, b-1)+(rect(a-1, b) << (bits*b))) & mask

    total = terms = 0
    # excess=e=k-R. Apart from the empty exterior factor the least
    # possible Laurent exponent is at least -e.
    for e in range(cap//(R-1)+1):
        k = R+e
        if k > F or comb(k, 2)-comb(R, 2)-e > cap:
            break
        for pairset in product((0, 1), repeat=len(crossings)):
            left = e-2*sum(pairset)
            if left < 0:
                continue
            nums = tuple(sum(val for val, pair in zip(pairset, crossings) if i in pair)
                         for i in range(3))
            for t in range(left//2+1):
                for vals in splits(left-2*t, 6):
                    pair, den = vals[:3], vals[3:]
                    shift = (comb(k, 2)-comb(R, 2)
                             +sum(comb(i, 2) for i in pair)-sum(den[:u]))
                    if shift > cap:
                        continue
                    factor = (rect(F-k, k)*rect(F+sum(letters)-1, t)) & mask
                    for i, a in enumerate(pair):
                        factor *= rect(F+sum(letters)-letters[i]-a, a)
                        factor *= (q**(den[i]+1)-1)//(q-1)
                        factor &= mask
                    factor *= (-1)**(sum(pairset)+sum(den))
                    for delta, sgn in alternating((u, c)):
                        single = tuple(p[i]+delta[i]-t-sum(pair)+pair[i]-den[i]-nums[i]
                                       for i in range(3))
                        if min(single) < 0:
                            continue
                        assert sum(single)+sum(pair)+k+t == n
                        v = sgn*factor*prod(rect(F+letters[i]-1, x)
                                           for i, x in enumerate(single))
                        total = (total+(v << (shift*bits))) & mask
                        terms += 1
    return offset, ((1-q)*total) & mask, terms


def test(a, gap, R, c):
    b = a+gap
    h = (a-3, a-2-R, 1) if c == 1 else (a-2, a-3, R+2*gap-1)
    assert tuple(sorted(h, reverse=True)) == h
    t = max(boundaries(a, b, h))
    upper = t+2*R+3
    assert 2*upper+sum(h) <= a*b
    bits = (48*comb(8*(b+1)+b, b)*comb(b+2, 2)**3).bit_length()+2
    S = raw(a, b, h, c, upper, bits)
    T = raw(b, a, h, c, upper, bits)
    def coeff(data, B):
        start, value, _ = data
        return digit(value, bits, B-start+3) if B >= start else 0
    diff = []
    for B in range(3, upper+1):
        old, new = coeff(S, B), coeff(T, B)
        assert new >= old >= 0
        assert (new > old) == (B >= t), (a, b, h, t, B, old, new)
        if B == t:
            assert new-old == 1
        if t <= B < t+6:
            diff.append(new-old)
    print("c", c, "a,b", a, b, "h", h, "threshold", t, "checked through", upper,
          "signed terms", S[-1]+T[-1], "first six gains", diff)


def partition_series(parts, d):
    v = [1]+[0]*d
    for x in parts:
        for i in range(x, d+1):
            v[i] += v[i-x]
    return v


def family(t, a):
    b = a+1
    assert t >= 4 and a >= 3*t+6
    h = (a-2, a-2, t)
    lo = 6+comb(t, 2)
    hi = 3+comb(t+2, 2)
    assert lo == max(boundaries(a, b, h)) and 2*hi+sum(h) <= a*b
    bits = (48*comb(8*(b+1)+b, b)*comb(b+2, 2)**3).bit_length()+2
    S = raw(a, b, h, 3, hi, bits)
    T = raw(b, a, h, 3, hi, bits)
    assert S[0] == hi and T[0] == lo-3
    first = partition_series([2]+list(range(1, t+1))+list(range(1, 2*t)), 2*t-2)
    second = partition_series(list(range(1, t+2))*2, t+1)
    for B in range(3, hi+1):
        i = B-lo
        old = digit(S[1], bits, B-S[0]+3) if B >= S[0] else 0
        new = digit(T[1], bits, B-T[0]+3) if B >= T[0] else 0
        want = (first[i] if i >= 0 else 0)+(second[i+3-t] if i+3 >= t else 0)
        assert old == int(B == hi) and new == want, (a, b, t, B, old, new, want)
        assert (new > old) == (i >= 0)
    print("family", a, b, "t", t, "p", sum(h), "target starts", lo,
          "source starts", hi, "source and target there", old, new)
    return hi-2


if __name__ == "__main__":
    for a, b in ((6, 7), (7, 8), (8, 10), (9, 10), (10, 11)):
        small(a, b)
    for c in (1, 3):
        for a, g, R in ((24, 1, 8), (40, 3, 13), (72, 2, 21), (120, 5, 32)):
            test(a, g, R, c)
    tests = sum(family(t, 3*t+6) for t in (4, 5, 6, 8, 10, 20, 30, 45))
    tests += sum(family(t, 4*t+11) for t in (4, 7, 12, 23))
    print("family indices", tests)
