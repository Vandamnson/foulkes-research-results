"""Independent branching check of the binary string estimates."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from random import Random


def partitions(n, rows, ceiling):
    if n == 0:
        yield (0,)*rows
    elif rows and n <= rows*ceiling:
        for r in range(min(n, ceiling), 0, -1):
            for rest in partitions(n-r, rows-1, r):
                yield (r,)+rest


@lru_cache(None)
def character(t):
    """s_t(1,z,...,z^c) from one-variable branching, with c+1 parts."""
    if len(t) == 1:
        return (1,)
    c = len(t)-1
    ans = [0]*(c*sum(t)+1)
    for u in product(*(range(t[i+1], t[i]+1) for i in range(c))):
        pos = c*(sum(t)-sum(u))
        for j, v in enumerate(character(u)):
            ans[pos+j] += v
    return tuple(ans)


def multiply(x, y):
    a = [0]*(len(x)+len(y)-1)
    for i, u in enumerate(x):
        for j, v in enumerate(y):
            a[i+j] += u*v
    return a


def check(factors):
    poly = [1]
    upper, n, total = 0, 0, 0
    for t in factors:
        c, h = len(t)-1, sum(t)
        poly = multiply(poly, character(t))
        upper += c*h*(h+2*c)
        n += h
        total += h*c
    assert total == len(poly)-1 and poly == poly[::-1]
    # Compare 12 times the variance in the weight and string bases.
    dim = sum(poly)
    weights = 3*sum(v*(2*j-total)**2 for j, v in enumerate(poly))
    strings, size = 0, 0
    for j in range(total//2+1):
        mult = poly[j] - (poly[j-1] if j else 0)
        assert mult >= 0
        s = total-2*j
        strings += (s+1)*mult*s*(s+2)
        size += (s+1)*mult
    assert size == dim and strings == weights <= dim*upper
    a = max(n, max(len(t)-1 for t in factors))
    assert upper <= 3*a*total
    return Fraction(weights, dim*max(1, upper))


def main():
    rng = Random(16928)
    shapes = [t for cap in range(8) for n in range(1, 10)
              for t in partitions(n, cap+1, n)]
    best = max(check([t]) for t in shapes)
    print("individual Schur characters =", len(shapes))
    print("largest variance-to-bound ratio =", best)
    ct = 0
    for _ in range(420):
        t = rng.sample(shapes, rng.randint(2, 4))
        if len({len(u) for u in t}) == 1:
            continue
        check(t)
        ct += 1
    print("heterogeneous products =", ct)


if __name__ == "__main__":
    main()
