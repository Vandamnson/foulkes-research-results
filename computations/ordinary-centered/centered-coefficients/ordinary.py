"""Compare ordinary and complemented multiplicities by a Schur Newton recurrence."""
from functools import cache
from itertools import product


@cache
def remove(lam, step, t, exact):
    n = len(lam)
    v = tuple(x+n-1-i for i, x in enumerate(lam))
    lower = {}
    intervals = []
    for x in reversed(v):
        intervals.append(range(x, lower.get(x % step, -1), -step))
        lower[x % step] = x
    ans = []
    for y in product(*reversed(intervals)):
        r = (sum(v)-sum(y))//step
        if r < t or (exact and r != t):
            continue
        inv = sum(x < z for i, x in enumerate(y) for z in y[i+1:])
        mu = tuple(h for i, z in enumerate(sorted(y, reverse=True)) if (h := z-n+1+i))
        assert min(mu, default=0) >= 0
        ans.append((mu, (-1)**inv))
    return ans


@cache
def mult(n, t, lam, alt, exact):
    if not n:
        return int(not lam)
    if len(lam) > n or sum(lam) < n*t:
        return 0
    total = 0
    for i in range(1, n+1):
        sign = (-1)**((i-1)*alt)
        for mu, v in remove(lam, i, t, exact):
            total += sign*v*mult(n-i, t, mu, alt, exact)
    assert not total % n
    return total//n


def kernel(n, t, lam, alt):
    assert len(lam) < n
    ans = 0
    for strip in product((0, 1), repeat=len(lam)):
        mu = tuple(x-y for x, y in zip(lam, strip))
        if all(a >= b for a, b in zip(mu, mu[1:])):
            ans += (-1)**sum(strip)*mult(n, t, tuple(filter(bool, mu)), alt, False)
    return ans


def test(lam, direct=True):
    a = len(lam)
    b, rest = divmod(sum(lam), a)
    q = lam[1]
    g, h, H = b-a, q-b, q-a-1
    assert not rest and g > 0 and h > 0 and sorted(lam, reverse=True) == list(lam)
    e = lam[0]-q
    S = sum(max(0, x-a-1) for x in lam[1:])
    T = sum(x < a+1 for x in lam[1:])
    assert T > S and e >= a*g+max(H+S-T, 0)
    rho = tuple(q-x for x in reversed(lam[1:]) if x < q)
    m = kernel(a, h, rho, q % 2)
    v = kernel(a+1, H+1, (q,)+rho, q % 2)
    n = kernel(b, H+1, (q,)*g+rho, q % 2)
    assert n >= v >= m >= 0
    if direct:
        assert mult(a, b, lam, 0, True) == m
        assert mult(b, a, lam, 0, True) == n
    print(lam, "g S H T", g, S, H, T, "source intermediate target", m, v, n,
          "direct", direct, flush=True)
    remove.cache_clear()
    mult.cache_clear()


if __name__ == "__main__":
    test((16, 9, 5, 5, 5, 2))
    test((19, 8, 5, 2, 1))
    test((20, 8, 4, 2, 1))
    test((21, 9, 6, 6, 4, 2))
    test((30, 10, 5, 4, 3, 2))
