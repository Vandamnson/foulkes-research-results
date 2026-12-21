"""Two reserves and cumulative column allocations with exact integer powers."""
from collections import Counter
from random import Random


def area(cols):
    return sum(i*x for i, x in cols.items())


def reserve(cols, u):
    left, right = Counter(), cols.copy()
    for i in sorted(cols, reverse=True):
        x = min(u, cols[i])
        if x:
            left[i] = x
        right[i] -= x
        u -= x
    assert u == 0
    return left, right


def length(cols, l):
    return sum(x for i, x in cols.items() if i >= l)


def test(a, b, z, cols, want_l):
    # z = a**(1/300), delta = 1/8, D0 = 32, delta0 = 1/2048.
    assert a == z**300 and area(cols) == a*b
    assert length(cols, 3)*8 >= a*b
    assert 2*a*z*z < b < a*a
    L, P = a*z, z**420
    assert P**5 == a**7
    left, h = reserve(cols, L)
    use_l = area(left) >= a*z**3
    assert use_l == want_l
    if not use_l:
        left, h = reserve(cols, P)
        assert length(left, 1000) >= P
    E, t = area(left), min(left)
    j = max(range(3, 33), key=lambda i: h[i])
    assert j <= t and 1024*h[j] >= a*b
    K = 2**20
    v = j*((K*a+j-1)//j)
    nblocks = (b-a*z*z)//v+1
    start = 0
    totals = Counter()
    for index in range(nblocks):
        last = index+1 == nblocks
        stop = b if last else start+v
        n = stop-start
        block = Counter()
        for i, x in h.items():
            if i == j:
                continue
            before = j*(start*x//(b*j))
            after = x if last else j*(stop*x//(b*j))
            block[i] = after-before
            assert block[i] >= 0
            assert abs(b*block[i]-n*x) <= j*b
        val = a*n-area(block)-int(last)*E
        assert val % j == 0
        block[j] = val//j
        assert 2048*block[j] >= a*n
        err = abs(b*val-j*n*h[j])
        assert err <= abs(n-int(last)*b)*E+j*b*(a*(a+1)//2)
        if last:
            assert a*z*z <= n < a*z*z+v
            block.update(left)
            assert all(block[i] == x for i, x in cols.items() if i > t)
            assert length(block, t) >= L
            if use_l:
                assert (n-a)*area(left) >= (n*n-1)*z//4
            else:
                assert length(block, 1000)**3 >= n**3*a
        else:
            assert K*a <= n <= (K+1)*a
        assert area(block) == a*n
        assert 2048*length(block, 3) >= a*n
        totals.update(block)
        start = stop
    assert totals == cols
    return nblocks, j


rng = Random(7981)
counts, blocks, levels = Counter(), 0, set()
for z in (2048, 4096, 8192):
    a = z**300
    P = z**420
    for v in (3, 5, 7):
        b = v*a*z*z+rng.randrange(a)
        for j in (3, 4, 5, 6):
            for use_l in (False, True):
                cols = Counter({j: (a*b)//(4*j//3)})
                if use_l:
                    cols[a] += b//30
                    for _ in range(10):
                        cols[rng.randrange(33, a)] += rng.randrange(1, b//200)
                else:
                    cols[1100] += 2*P
                    cols[a] += 3
                    for _ in range(8):
                        cols[rng.randrange(33, 1100)] += rng.randrange(1, P)
                cols[1] += a*b-area(cols)
                assert min(cols.values()) >= 0
                s, height = test(a, b, z, cols, use_l)
                blocks += s
                levels.add(height)
                counts[use_l] += 1
print("Short and wide reserves:", counts[True], counts[False])
print("Blocks and balancing heights:", blocks, sorted(levels))
