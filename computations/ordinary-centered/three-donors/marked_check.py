"""Direct labelled monomial matrices for the marked transfer, independent of GT."""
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


def column(source, marked):
    result = {}
    for choice in product(*(take(x, marked if i == 0 else 1)
                            for i, x in enumerate(source))):
        remainder, extracted, coeff = zip(*choice)
        receiver = tuple(map(sum, zip(*extracted)))
        result[remainder + (receiver,)] = prod(coeff) % PRIME
    return result


def defect(block, marked):
    pivots = {}
    for source in block:
        c = column(source, marked)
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


def check(n, m, b):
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
        corank += orbit * defect(block, b - m + 2)
    assert total == len(basis)**m
    lam = (b,) * m + (0,) * (n - m)
    pairs = [(i, j) for j in range(n) for i in range(j)]
    expected = (0 if m > n else
                prod(lam[i] - lam[j] + j - i for i, j in pairs)
                // prod(j - i for i, j in pairs))
    print(n, m, b, len(groups), total, corank, expected)
    assert expected == corank


if __name__ == "__main__":
    print("mod", PRIME)
    print("dimension donors degree sorted-weights domain nullity rectangle")
    for n in (2, 3):
        for m in range(2, 6 if n == 2 else 4):
            for b in range(m, 6):
                check(n, m, b)
    check(4, 2, 3)
    check(4, 3, 3)
    check(3, 4, 4)
