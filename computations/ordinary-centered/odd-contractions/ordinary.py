"""Check both directions of transfer and the ordinary consequences."""
import sys
from collections import Counter
sys.path.insert(0, '../two-column-splitting')
from splitting import clean, add, mul, G, hw, string, character, direct, partial, coeff


def genuine(v):
    return min(hw(v).values(), default=0) >= 0


def diff(s, x, d, t):
    y = x+d
    return clean(add(mul(G(s+x, y), G(s, x+t)), mul(G(s+y, x), G(s, y+t)), -1))


def hook(s, x, d):
    return clean(add((), diff(s, x, d, -1), -1))


def check_transfer(counts):
    for s in range(1, 15):
        for d in range(3, 18, 2):
            for t in range(-2, 8):
                v = diff(s, 2, d, t)
                assert not v if t == 0 else genuine(v if t > 0 else tuple(-a for a in v))
                counts['four-form twists'] += 1
                if t >= -1:
                    v = diff(s, 1, d, t)
                    if t == 0:
                        assert not v
                    else:
                        w = v if t > 0 else tuple(-a for a in v)
                        if not genuine(w):
                            counts['failures before the matrix factor'] += 1
                        for h in range(1, 7):
                            assert genuine(mul(string(h+1), w))
                            counts['skew twists with matrix factor'] += 1
                if s >= 4 and 2 <= t <= s-2:
                    for x in (1, 3):
                        assert genuine(diff(s, x, d, t))
                        counts['additional positive twists'] += 1
            assert hook(s, 1, d) == hook(d, 1, s)
            counts['hook transpositions'] += 1
            if s % 2 == 0:
                assert genuine(hook(s, 1, d))
    assert hw(hook(1, 2, 1)) == {6: 1, 4: -1, 2: 1}
    assert hw(G(6, 3))[2] == hw(G(6, 3))[8] == 1


def check_ordinary(counts):
    for a in range(4, 15):
        for d in range(3, 12, 2):
            b = a+d
            for m in range(2, a-1):
                for l in range(2, m+1):
                    if m < a-5 and m+l < a-2:
                        continue
                    nu = (2,)*l+(1,)*(m-l)
                    v = clean(add(character(b, a, m, l), character(a, b, m, l), -1))
                    assert genuine(v)
                    counts['ordinary comparisons'] += 1
                    if m+l in (a-2, a-1):
                        counts['ordinary with one or two sites beyond the area'] += 1
                    if a <= 9 and b <= 14:
                        assert v == clean(add(direct(b, a, nu), direct(a, b, nu), -1))
                        counts['transverse involution comparisons'] += 1
            partial.cache_clear()
            coeff.cache_clear()


if __name__ == '__main__':
    counts = Counter()
    check_transfer(counts)
    check_ordinary(counts)
    for key, val in sorted(counts.items()):
        print(key, val)
