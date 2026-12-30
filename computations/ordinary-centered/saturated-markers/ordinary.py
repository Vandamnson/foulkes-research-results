"""Uncomplemented plethysm comparisons by Newton recursion and horizontal strips."""
from functools import cache
from itertools import combinations_with_replacement, product

assert __debug__


@cache
def strips(lam, step):
    """Triples (size, previous label, coefficient) for h_size(X^step)."""
    n = len(lam)
    beads = [part + n - i for i, part in enumerate(lam, 1)]
    choices = []
    for i, bead in enumerate(beads):
        stop = next((b for b in beads[i+1:] if (bead-b) % step == 0), -1)
        choices.append(range(bead, stop, -step))
    result = []
    for raw in product(*choices):
        ordered = sorted(raw, reverse=True)
        mu = tuple(x + i - n for i, x in enumerate(ordered, 1) if x + i > n)
        size, rem = divmod(sum(lam) - sum(mu), step)
        assert rem == 0 and len(set(raw)) == n
        crossings = sum(x < y for i, x in enumerate(raw) for y in raw[i+1:])
        result.append((size, mu, (-1)**crossings))
    return tuple(result)


@cache
def multiplicity(n, d, lam):
    """Coefficient of s_lam in h_n[h_d]."""
    assert sum(lam) == n*d
    if len(lam) > n:
        return 0
    if n < 2 or len(lam) == 1:
        return 1
    total = 0
    for m in range(1, n+1):
        for size, mu, sign in strips(lam, m):
            if size == d and len(mu) <= n-m:
                total += sign*multiplicity(n-m, d, mu)
    q, r = divmod(total, n)
    assert not r and q >= 0
    return q


def labels(a, s):
    q = a+s
    for x in combinations_with_replacement(range(1, q+1), a-4):
        tail = (q,)+x[::-1]+(1,1)
        if tail[1] == 1 or sum(max(i-a, 0) for i in tail) != a+1:
            continue
        e = a*(a+1)-sum(tail)-q
        if e >= a+s-2:
            yield (e+q,)+tail


print("a s t e N lambda source target")
count = pos = 0
for a in range(5, 9):
    for s in range(3, a+2):
        for lam in labels(a, s):
            e = lam[0]-lam[1]
            w = e-a+2
            N = a-w
            t = lam.count(1)
            if a == 8 and (N, s) != (4, 4):
                continue
            x = multiplicity(a, a+1, lam)
            y = multiplicity(a+1, a, lam)
            print(a, s, t, e, N, lam, x, y)
            assert x <= y
            count += 1
            pos += x > 0
print("tested", count, "positive source", pos)
