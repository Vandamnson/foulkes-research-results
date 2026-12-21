"""Sparse column tests of (22)-(25). Large integers avoid floating powers."""
from collections import Counter

# epsilon = 1/4, r = r0 = 3, zeta = 1/1200, z = a**zeta.
# P is a test value for the algebraic split only, not the onset in (17).
K, P = 2**30, 50000


def area(h):
    return sum(i*x for i, x in h.items())


def row(h, i):
    return sum(x for l, x in h.items() if l >= i)


def reserve(h, L):
    kept, rest = Counter(), h.copy()
    for i in sorted(h, reverse=True):
        w = min(L, h[i])
        if w:
            kept[i] = w
            rest[i] -= w
            L -= w
    assert L == 0
    return kept, +rest


def example(z, case, j):
    a, L = z**1200, z**1201
    b = a*(3*z*z if case == "large" else 10*K)+a//7+5
    t = {"large": a, "many": P+3, "few": 6}[case]
    cols = Counter({t: L-3, 3: b*z**660+5, 2: b*z**900+9})
    cols[a] += 3
    main, rest = divmod(a*b-area(cols), j)
    cols[j] += main
    cols[1] += rest
    assert min(cols.values()) >= 0 and area(cols) == a*b
    return a, b, +cols, t


def test(z, case, expected):
    a, b, x, t = example(z, case, expected)
    L = a*z
    assert a < b < a*a and row(x, 3) >= b*z**8
    assert row(x, 2)*row(x, 3) >= b*b*z**1500
    keep, h = reserve(x, L)
    assert min(keep) == t and max(h) <= t
    E = area(keep)
    large = E >= a*z**3
    assert large == (case == "large")
    assert not large or b > 2*a*z*z
    m0 = a*z*z if large else K*a
    j = max(h, key=h.get)
    assert j == expected and 1024*h[j] >= a*b
    v = j*((K*a+j-1)//j)
    N, totals, levels = 0, Counter(), (b-m0)//v+1
    prev = Counter()
    for l in range(1, levels+1):
        last = l == levels
        new = b if last else N+v
        n = new-N
        part = Counter()
        for i, w in h.items():
            if i == j:
                continue
            cur = w if last else j*((new*w)//(b*j))
            part[i] = cur-prev[i]
            assert part[i] >= 0 and abs(b*part[i]-n*w) <= j*b
            prev[i] = cur
        val = n*a-area(part)-int(last)*E
        assert val % j == 0
        part[j] = val//j
        assert abs(b*val-j*n*h[j]) <= abs(n-int(last)*b)*E+j*b*(a*(a+1)//2)
        assert 2*b*part[j] >= n*h[j]
        if last:
            assert m0 <= n < m0+v
            part.update(keep)
            assert all(part[i] == x[i] for i in x if i > t)
            assert row(part, t) >= L
            if large:
                assert 4*(n-a)*E >= (n*n-1)*z
            elif t >= P:
                assert row(part, P)**2 >= n*n*z
            else:
                assert E < a*z**3 and K > 48*P
        else:
            assert K*a <= n <= (K+1)*a
        assert area(part) == a*n
        for i in range(1, 4):
            assert 6*b*row(part, i) >= 3*n*(row(x, i)-L)-6*b*j*a >= 2*n*row(x, i)
        assert row(part, 2)*row(part, 3) >= n*n*z**1350
        totals.update(part)
        N = new
    assert totals == x and N == b
    return levels


if __name__ == "__main__":
    counts = Counter()
    for case in ("large", "few", "many"):
        for j in (1, 2, 3, 4):
            z = 2**(16 if case == "large" else 66)
            counts[case] += test(z, case, j)
    print("Balancing heights in each class: 1 2 3 4")
    print("Blocks with large reserve, small reserve and few rows, small reserve and many rows:",
          counts["large"], counts["few"], counts["many"])
