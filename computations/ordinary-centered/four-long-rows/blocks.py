"""Exact subdivision at large gaps using column heights and cumulative floors."""
from collections import Counter
from fractions import Fraction as F
from random import Random


def iroot(x, h):
    l, r = 0, 1
    while r**h <= x:
        r *= 2
    while r > l+1:
        mid = (l+r)//2
        if mid**h <= x:
            l = mid
        else:
            r = mid
    return l


def area(cols):
    return sum(i*x for i, x in cols.items())


def check(cols, a, b, j):
    assert area(cols) == a*b and (b**5 > 32*a**6 and b < a*a)
    L = iroot(a**11, 10)
    assert L**10 <= a**11 < (L+1)**10
    left, h = Counter(), cols.copy()
    room = L
    for i in sorted(cols, reverse=True):
        left[i] = min(room, cols[i])
        h[i] -= left[i]
        room -= left[i]
    assert room == 0
    t = min(i for i in left if left[i])
    assert t >= j >= 4
    E = area(left)
    assert E <= a*L and h[j] >= a*b//(3*j)
    v = j*(iroot((a**6-1)//j**5, 5)+1)
    assert (v-j)**5 < a**6 <= v**5
    s = b//v
    totals = Counter()
    low = F(1)
    for l in range(1, s+1):
        start = (l-1)*v
        stop = b if l == s else l*v
        m = stop-start
        assert v <= m < 2*v
        block = Counter()
        for i, x in h.items():
            if i == j:
                continue
            prior = j*((start*x)//(b*j))
            now = x if l == s else j*((stop*x)//(b*j))
            block[i] = now-prior
            assert 0 <= block[i] and abs(b*block[i]-m*x) <= j*b
        residual = m*a-area(block)-(E if l == s else 0)
        assert residual % j == 0
        block[j] = residual//j
        assert abs(b*block[j]-m*h[j]) <= b*(E//j+a*(a+1)//2+1)
        low = min(low, F(j*block[j], a*m))
        if l == s:
            block.update(left)
            assert sum(x for i, x in block.items() if i >= t) >= L
            assert all(x == block[i] for i, x in cols.items() if i > t)
        assert area(block) == a*m and min(block.values()) >= 0
        assert sum(x for i, x in block.items() if i >= 4) >= block[j] > 0
        totals.update(block)
    assert cols == totals
    return s, t, low


rng = Random(58029)
tested = blocks = full = 0
least = F(1)
for a in (10003, 42017, 100003, 10**6+7, 10**9+9):
    r = iroot(a**6, 5)
    for j in (4, 5, 7, 11):
        for factor in (3, 9, 31, 64):
            for tail in (0, 1, 2, 3):
                b = factor*r+rng.randrange(r)
                if b >= a*a:
                    continue
                cols = Counter({j: (a*b)//(2*j)})
                if tail:
                    cols[a] += (1 if tail == 1 else (b//50 if tail == 2 else b//5))
                    for _ in range(30):
                        i = rng.randrange(j+1, a)
                        cols[i] += rng.randrange(1, b//400+2)
                for i in range(1, j):
                    cols[i] += rng.randrange(a*b//(8*j*j))
                cols[1] += a*b-area(cols)
                assert min(cols.values()) >= 0
                s, t, low = check(cols, a, b, j)
                least = min(least, low)
                full += t == a
                tested += 1
                blocks += s
print("Partitions, blocks and cases with all rows at the cutoff or longer:", tested, blocks, full)

print("Smallest observed share allocated at the chosen height:", least)
