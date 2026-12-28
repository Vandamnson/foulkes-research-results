"""Test the positive expansion in both degrees, including small site degrees."""
from collections import Counter
from functools import cache
import sys
sys.path.insert(0, "../even-gap-transfer")
from decomposition import occupied, hook, string, clean, add, mul, G, hw, coefficient
from clusters import direct, partial, coeff


def product(*args):
    v = (1,)
    for f in args:
        v = mul(v, f)
    return v


def total(args):
    v = ()
    for f in args:
        v = add(v, f)
    return clean(v)


@cache
def schur(u, v, t):
    assert u >= v >= 0
    return clean(add(mul(G(t, u), G(t, v)), mul(G(t, u+1), G(t, v-1)), -1))


@cache
def multiplier(m, l, s, t):
    r = m+l-s
    assert r+2 <= t <= l
    return mul(G(r, t-r-2), schur(m-t, l-t, t))


@cache
def prediction(s, c, m, l):
    return total(mul(multiplier(m, l, s, t), G(s, c-s+t))
                 for t in range(m+l-s+2, l+1))


def character(n, c, m, l):
    v = total(mul(prediction(s, c, m, l), G(c, n-s))
              for s in range(m+2, min(n, m+l)+1))
    return clean(add(v, mul(string(m-l+1), hook(n, c, m+l))))


if __name__ == '__main__':
    counts = Counter()
    for m in range(2, 10):
        for l in range(2, m+1):
            for s in range(m+2, m+l+1):
                for t in range(m+l-s+2, l+1):
                    assert min(hw(multiplier(m, l, s, t)).values()) > 0
                    counts['multipliers'] += 1
                for c in range(1, 16):
                    v = prediction(s, c, m, l)
                    assert v == occupied(s, c, m, l), (s, c, m, l)
                    counts['occupied characters'] += 1
                    if c < s and v:
                        counts['nonzero below site count'] += 1
    for n in range(1, 13):
        for c in range(1, 11):
            for m in range(2, min(7, n-2)+1):
                for l in range(2, m+1):
                    nu = (2,)*l + (1,)*(m-l)
                    v = character(n, c, m, l)
                    assert v == clean(direct(n, c, nu)), (n, c, m, l)
                    counts['transverse involution'] += 1
                    if n <= 9 and c <= 7 and m <= 4:
                        weights = hw(v)
                        for B in range(2, (n*c-m-l)//2+1):
                            assert weights.get(n*c-m-l-2*B, 0) == coefficient(n, c, (B,)+nu)
                            counts['full Weyl comparisons'] += 1
            partial.cache_clear()
            coeff.cache_clear()
    for label, count in sorted(counts.items()):
        print(label, count)
