"""Direct labelled monomial matrices for all positive profiles in the tested range."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod

PRIME = 1000003


def exponents(k, n):
    if n == 1:
        yield (k,)
        return
    for i in range(k + 1):
        for rest in exponents(k - i, n - 1):
            yield (i,) + rest


@lru_cache(None)
def take(alpha, r):
    # Substitute v + t*w. The t^r coefficient is the divided transfer.
    return [(tuple(a - i for a, i in zip(alpha, beta)), beta,
             prod(comb(a, i) for a, i in zip(alpha, beta)))
            for beta in exponents(r, len(alpha))
            if all(a >= i for a, i in zip(alpha, beta))]


def column(source, profile):
    result = {}
    for choice in product(*(take(x, profile[i])
                            for i, x in enumerate(source))):
        remainder, extracted, coeff = zip(*choice)
        receiver = tuple(map(sum, zip(*extracted)))
        result[remainder + (receiver,)] = prod(coeff) % PRIME
    return result


def defect(block, profile):
    pivots = {}
    for source in block:
        c = column(source, profile)
        while c:
            k = max(c)
            if k not in pivots:
                scale = pow(c[k], -1, PRIME)
                pivots[k] = {j: v * scale % PRIME for j, v in c.items()}
                break
            scale = c[k]
            for j, v in pivots[k].items():
                x = (c.get(j, 0) - scale * v) % PRIME
                if x:
                    c[j] = x
                else:
                    c.pop(j, None)
    return len(block) - len(pivots)


def check(n, profile):
    m, b = len(profile), sum(profile)-1
    groups = defaultdict(list)
    basis = list(exponents(b, n))
    for source in product(basis, repeat=m):
        wt = tuple(map(sum, zip(*source)))
        if tuple(sorted(wt, reverse=True)) == wt:
            groups[wt].append(source)
    total = corank = 0
    for wt, block in groups.items():
        orbit = factorial(n) // prod(factorial(wt.count(x)) for x in set(wt))
        total += orbit * len(block)
        corank += orbit * defect(block, profile)
    assert total == len(basis)**m
    lam = (b,) * m + (0,) * (n - m)
    pairs = [(i, j) for j in range(n) for i in range(j)]
    expected = (0 if m > n else
                prod(lam[i] - lam[j] + j - i for i, j in pairs)
                // prod(j - i for i, j in pairs))
    assert expected == corank, (n,profile,total,corank,expected)
    return len(groups), total, corank


def profiles(t, m, largest):
    if m == 0:
        if t == 0:
            yield ()
        return
    for i in range(min(t-m+1, largest), 0, -1):
        for tail in profiles(t-i, m-1, i):
            yield (i,) + tail


if __name__ == "__main__":
    assert __debug__
    print("mod", PRIME)
    print("letters donors degree profiles two-or-more-repeats blocks domain nullity")
    for n, m, high in ((2, 2, 9), (2, 3, 8), (2, 4, 7),
                       (3, 2, 7), (3, 3, 6), (4, 2, 5), (4, 3, 4)):
        for b in range(m, high + 1):
            pts = list(profiles(b+1, m, b))
            values = [check(n, r) for r in pts]
            assert len(set(values)) == 1
            print(n, m, b, len(pts), sum(r[1] > 1 for r in pts),
                  *values[0], flush=True)
