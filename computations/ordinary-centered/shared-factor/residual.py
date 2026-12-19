"""Expand the within-group differences in Section 4 of Comparison.md."""
from collections import Counter

from choices import estimate, pairs, sums


def factor(word, i, color):
    v = list(word)
    a = list(v[i])
    a[color] += 1
    v[i] = tuple(a)
    return tuple(v)


def test_group(n, u, chosen):
    """Expand all coefficients on the pure power (y+Tz)^u.

    Slot 0 is the extra slot A. Slots 1,...,n have equal size.
    """
    assert 0 <= u <= n and (not chosen or u >= 2)
    pos = 1
    edges = []
    if chosen:
        edges += [(pos, 0)]*2
        pos += 1
    while len(edges)+2 <= u:
        edges += [(pos, pos+1)]*2
        pos += 2
    if len(edges) < u:
        edges.append((pos, 0))
        pos += 1
    assert pos <= n+1
    poly = {((0, 0),)*(n+1): 1}
    for i, j in edges:
        nxt = Counter()
        for key, v in poly.items():
            for color in (0, 1):
                nxt[factor(key, i, color)] += v
                nxt[factor(key, j, color)] -= v
        poly = {k: v for k, v in nxt.items() if v}

    derivative = Counter()
    kept = Counter()
    for key, v in poly.items():
        assert max(sum(x) for x in key[1:]) <= 2
        for i, alpha in enumerate(key):
            for color in (0, 1):
                if alpha[color]:
                    w = list(key)
                    t = list(alpha)
                    t[color] -= 1
                    w[i] = tuple(t)
                    derivative[color, tuple(w)] += alpha[color]*v
        if not sum(key[0]):
            kept[tuple(sorted(key[1:]))] += v
    assert not any(derivative.values())
    # Different powers of T have different marked weights. Check that
    # every weight in the prescribed symmetric power has nonzero image.
    assert {sum(x[1] for x in key) for key, v in kept.items() if v} == set(range(u+1))


def large_case():
    a, b, d = 240, 600, 952
    e = d-b-1
    A, J = estimate(a, b, d)
    assert A >= 4*J
    # The all-quadratic profile has e equal slots. Remainder ten.
    R = b+1-e-a
    assert sums(a, R, 0) == (10,)
    extra = [v for v in pairs(a, R, True) if 2 not in v]
    assert len(extra) >= 2
    # project the selected group to the single marked variable and A=0.
    # At largest support, every fresh squared difference must use both
    # slots. This fixes its mixed coefficient to -2.
    r0 = b+1-e
    n = 0
    for u in range(r0+1, e+1):
        q, last = divmod(u-2, 2)
        assert 1+2*q+last <= e and 2+last <= a
        assert (-2)**q != 0
        n += 1
    print('a b d', a, b, d, 'all-quadratic slots', e,
          'high group degrees', n, 'extra pairs', extra)


if __name__ == '__main__':
    count = 0
    for n in range(2, 9):
        for u in range(n+1):
            for chosen in range(1+int(u >= 2)):
                test_group(n, u, chosen)
                count += 1
    print('two-color group maps', count)
    large_case()
