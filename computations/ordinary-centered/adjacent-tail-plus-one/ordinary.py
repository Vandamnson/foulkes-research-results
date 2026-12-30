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


def examples(a):
    for s in range(3, a+2):
        q = a+s
        for raw in combinations_with_replacement(range(1, q+1), a-3):
            tail = (q,)+raw[::-1]+(1,)
            if sum(max(x-a, 0) for x in tail) != a+1:
                continue
            first = a*(a+1)-sum(tail)
            e = first-q
            if e >= a+s-2:
                yield s, (first,)+tail


if __name__ == "__main__":
    from collections import Counter
    print("class a s lambda source target")
    counts = Counter()
    for a in range(4, 8):
        for s, lam in examples(a):
            if lam[-2] >= 2:
                label = "theorem"
            elif lam[2] == 1:
                label = "extreme"
            else:
                label = "exploratory"
            v = multiplicity(a, a+1, lam)
            w = multiplicity(a+1, a, lam)
            assert v <= w
            print(label, a, s, lam, v, w)
            counts[label] += 1
            counts[label+"-positive"] += bool(v)
    print("Totals", sorted(counts.items()))
