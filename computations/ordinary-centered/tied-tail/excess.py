"""Direct Newton and exterior Euler factors at the exceptional small excesses."""
from functools import cache
from itertools import permutations, product

@cache
def wt(n, t, w):
    if any((a < 0 for a in w)) or sum(w) < n * t:
        return 0
    if n == 0:
        return int(not any(w))
    total = 0
    for i in range(1, n + 1):
        bound = (sum(w) - t * n) // i + t
        for v in product(*(range(min(a // i, bound) + 1) for a in w)):
            if t <= sum(v) <= bound:
                total += wt(n - i, t, tuple(sorted([a - i * b for a, b in zip(w, v)], reverse=True)))
    assert total % n == 0
    return total // n

def schur(n, t, lam):
    r = len(lam)
    total = 0
    assert r < n
    for p in permutations(range(r)):
        for v in product((0, 1), repeat=r):
            sign = (-1) ** (sum((p[i] > p[j] for i in range(r) for j in range(i + 1, r))) + sum(v))
            w = tuple(sorted([a + p[i] - i - v[i] for i, a in enumerate(lam)], reverse=True))
            total += sign * wt(n, t, w)
    return total
for b in (7, 9, 11, 13):
    for rho in ((b,), (b, 1), (b, 2), (b, 1, 1)):
        pair = (schur(b - 1, 1, rho), schur(b, 2, (b + 1,) + rho))
        assert pair[1] >= pair[0] >= 0
        if b in (7, 9) and rho == (b, 2):
            assert pair == (2, b + 1)
        print('b', b, 'rho', rho, 'source and target', *pair)
