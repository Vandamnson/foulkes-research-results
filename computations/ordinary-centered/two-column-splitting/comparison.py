"""Exact trace interpolation and tests of the two-column comparison."""
from collections import Counter
from math import comb
from splitting import G, add, mul, clean, string, hw, total, product, character, multiplier
from clusters import direct, partial, coeff


def trace(n):
    value = 0
    for r in range(n+1):
        for i in range(6):
            for sign, blocks in ((1, (3+i, 4, 5-i, 4)), (-1, (3, 4, i, 4, 5-i, 0))):
                # Read powers of F,E alternately from right to left.
                index = r
                v = sign * (-1)**i * comb(5, i)
                for j, length in enumerate(blocks):
                    for _ in range(length):
                        if j % 2:
                            v *= index
                            index -= 1
                        else:
                            v *= n-index
                            index += 1
                assert index == r
                value += v
    return value


def genuine(v):
    return min(hw(v).values(), default=0) >= 0


def layers(s, x, d, t, counts):
    y = x+d
    L = x+y
    for i in range(1, min(y, t)+1):
        v = clean(add(G(x+i, y-i), G(y+i, x-i), -1))
        assert min(v, default=0) >= 0
        assert genuine(mul(string((L+1)//2), v))
        f = product(G(s-i, L+t), G(i, t-i), v)
        assert genuine(f), (s, x, d, t, i)
        counts['individual common-root terms'] += 1
        if not genuine(v):
            counts['raw differences requiring correction'] += 1
        yield f


def block(s, x, d, t, counts):
    a, b = s+x, s+x+d
    v = clean(add(mul(G(a, x+d), G(s, x+t)), mul(G(b, x), G(s, x+d+t)), -1))
    assert v == total(layers(s, x, d, t, counts))
    counts['differences at one shift'] += 1
    return v


if __name__ == '__main__':
    counts = Counter()
    for n in range(18):
        assert 11*trace(n) == 1658880*(3*n*n+6*n-94)*comb(n+5, 9), n
        counts['trace values for interpolation'] += 1
    for n in range(4, 35):
        for q in range(1, 35):
            c = hw(G(n, q))
            assert min(c.get(4, 0), c.get(8, 0)) >= c.get(0, 0)
            counts['invariant inequalities'] += 1
    table = {}
    for s in range(4, 14):
        for t in range(2, s-1):
            for x in range(9):
                for d in range(3, 14, 2):
                    table[s, x, d, t] = block(s, x, d, t, counts)
    for a in range(4, 12):
        for d in range(3, 10, 2):
            b = a+d
            for m in range(2, a-1):
                for l in range(2, m+1):
                    if m+l < a:
                        continue
                    nu = (2,)*l + (1,)*(m-l)
                    delta = clean(add(character(b, a, m, l), character(a, b, m, l), -1))
                    assert genuine(delta)
                    paired = total(mul(multiplier(m, l, s, t), table[s, a-s, d, t])
                                   for s in range(m+2, a+1)
                                   for t in range(m+l-s+2, l+1))
                    assert genuine(clean(add(delta, paired, -1)))
                    counts['ordinary comparisons'] += 1
                    if a <= 9 and b <= 13:
                        assert delta == clean(add(direct(b, a, nu), direct(a, b, nu), -1))
                        counts['ordinary by transverse involution'] += 1
            partial.cache_clear()
            coeff.cache_clear()
    for label, count in sorted(counts.items()):
        print(label, count)
