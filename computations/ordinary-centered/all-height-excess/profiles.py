"""Test large partitions by runs of equal parts and exact integer arithmetic."""
from collections import Counter
from fractions import Fraction as F
from random import Random

stats = Counter()


def profile(a, b, runs):
    M = max(runs)
    d = sum(w*n for w, n in runs.items())
    h = sum(runs.values())
    if a*b-d < M:
        return False
    R, s, m = b-1, M-a, a-1-h
    g, U = b-a, R-h
    assert a >= 2**37 and 2 <= s <= a//2**36
    assert h >= 1 and m >= 0 and U == g+m and 1 <= g <= a//1000
    E = sum(max(0, w-a-1)*n for w, n in runs.items())
    assert s-1 <= E <= (s-1)*h
    blocks, height, left, deficit, high = [], h, 0, 0, 0
    for w, n in sorted(runs.items()):
        width = w-left
        blocks.append((min(height, R-height), width))
        deficit += (R-height)*max(0, min(w, a+1)-left)
        high += n*(w > a)
        left = w
        height -= n
    cap = R
    W = 0
    for score, width in sorted(blocks, reverse=True):
        take = min(cap, width)
        W += score*take
        cap -= take
    G = F(a*R-d, R)
    Q = F(deficit, R)
    assert G == F(a*b-d-a, R)
    assert Q == G+1+F(E, R) and deficit >= U*(a+1)
    assert W*M*h >= min(R, M)*d*min(h, U)
    assert R*G >= a*(U-s)+s*(m+1)
    stats['legal'] += 1
    # Upper bound on log(2a) by ln 2 < .694 and ln(1+x) <= x.
    p = a.bit_length()-1
    L = (p+1)*F(694, 1000)+F(a-2**p, 2**p)
    assert L/a < F(192, 10**12)
    if 10000*d <= a*a or (2*h >= a and 28*d <= h*h):
        stats['area'] += 1
        return True
    if W < 1000*R*L:
        assert h*10 >= 9*a and U < 32000*L
        stats['low score'] += 1
    elif (G+1)**2 >= 16*(1+F(M, R))*(s+G)*L:
        stats['both tests'] += 1
        return True
    else:
        assert G < 33*L or (G-33*L)**2 < 36*s*L
        assert U < s+34*L or (U-s-34*L)**2 < F('6.01')**2*s*L
        stats['large score only'] += 1
    assert U < F(62, 10**7)*a
    if h > high+E+s:
        stats['cover'] += 1
        return True
    assert Q < 1003*s*L
    if s == 2:
        assert Q < 1001*L and U < 1003*L and d > R*(a-1001*L)
        stats['two excess'] += 1
    if E*3 <= a:
        assert 2*high > R and (a+1)*W >= a*deficit
        assert U < F(194, 10**9)*a
        if E*48500 <= a:
            assert 48000*(E+s+m+1) <= M
            stats['uniform'] += 1
        if (a % 2 == 0 or g >= 2) and E*1201 <= a:
            assert 1200*(E+s+m+1) <= M
            stats['improved'] += 1
    else:
        stats['dense'] += 1
    return True

def main():
    rng = Random(213211)
    for _ in range(2400):
        p = rng.choice([37, 38, 43, 50, 62, 84, 118, 147])
        a = 2**p+rng.choice([0, 1, rng.randrange(2**p)])
        g = rng.choice([1, 2, 32, a//1000, rng.randint(1, a//1000)])
        m = rng.choice([0, 1, 2, 400, a//200, a//2, a-a//40000])
        h = a-1-m
        s = rng.choice([2, a//2**36, rng.randint(2, a//2**36)])
        t = rng.randint(1, h)
        for w in (1, a//5, a-1, a, a+1):
            profile(a, a+g, {a+s: t, w: h-t})
        for t in (a//48500, a//1201, a//3, 2*a//3):
            profile(a, a+1, {a+2: t, a+1: a-2-t})
            profile(a, a+2, {a+2: t, a+1: a-2-t})
        t = (a-2)//2
        profile(a, a+1, {a+s: t, a-s: a-2-t})
        profile(a, a+1, {a+s: 1, 1: a//100000})
    for key in ('legal', 'area', 'low score', 'both tests', 'large score only',
                'cover', 'two excess', 'uniform', 'improved', 'dense'):
        print(key, stats[key])
        assert stats[key] > 0
    print('All profile implications passed.')


if __name__ == '__main__':
    main()
