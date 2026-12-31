"""Check Embedding.md with ordinary weight counts, with no odd-letter input."""
from collections import Counter
from functools import lru_cache
from itertools import groupby, combinations_with_replacement, product
from math import comb, factorial, prod


def group_choices(x, repeats, i, limit):
    for u in combinations_with_replacement(range(min(x // i, limit) + 1), repeats):
        if sum(u) <= limit:
            count = factorial(repeats) // prod(factorial(t) for t in Counter(u).values())
            yield tuple(x - i*y for y in u if x != i*y), count, sum(u)


@lru_cache(None)
def reductions(w, i, limit):
    groups = [group_choices(x, len(list(g)), i, limit) for x, g in groupby(w)]
    terms = Counter()
    for entries in product(*groups):
        if sum(c for _, _, c in entries) <= limit:
            tail = tuple(sorted((t for u, _, _ in entries for t in u), reverse=True))
            terms[tail] += prod(k for _, k, _ in entries)
    return terms


@lru_cache(None)
def newton(m, c, w, exterior):
    # w omits the first coordinate, which is determined by the trace.
    if m*c < sum(w):
        return 0
    if m <= 1:
        return 1
    v = 0
    for i in range(1, m+1):
        v += (-1 if exterior and i % 2 == 0 else 1) * sum(
            mult * newton(m-i, c, u, exterior) for u, mult in reductions(w, i, c).items())
    assert v >= 0 and v % m == 0
    return v // m


def coefficient(m, c, shape, exterior=False):
    assert sum(shape) == m*c and all(x >= y >= 0 for x, y in zip(shape, shape[1:]))
    if len(shape) == 0:
        return int(m == 0)

    def weyl(i, left, w, sign):
        if i == 0:
            if shape[0]+left[0] < 0:
                return 0
            return sign * newton(m, c, tuple(sorted(w, reverse=True)), exterior)
        ret = 0
        for p, j in enumerate(left):
            v = shape[i] - i + j
            if v >= 0:
                ret += weyl(i-1, left[:p]+left[p+1:], w+((v,) if v else ()), sign*(-1)**(i-p))
        return ret

    value = weyl(len(shape)-1, tuple(range(len(shape))), (), 1)
    assert value >= 0
    return value

def test(n, k, j, g, labels):
    c1, c2 = comb(n+k, n+1), comb(n+k, n+2)
    a, v, e = 2*c1+j, 4*c2+c1, 2*c2
    b = a + g
    x = a*b-a-v-n*e-k*j

    for kap in labels:
        assert len(kap) <= n and max(kap, default=0) <= comb(n+k-1, n)
        tail = tuple(t+e+1 for t in kap+(0,)*(n-len(kap))) + (1,)*(a-n-2)
        h = coefficient(j, k, kap, True)
        s, t = [], []
        for i in range(2):
            lam = (x+1-i, v+1+i) + tail
            s.append(coefficient(a, b, lam))
            t.append(coefficient(b, a, lam))
        assert h == s[0] == t[0] == t[1]-s[1]
        print("n k j a b", n, k, j, a, b, "kappa", kap,
              "exterior", h, "S", s, "T", t, flush=True)
    reductions.cache_clear()
    newton.cache_clear()


if __name__ == "__main__":
    for g in (1, 3):
        test(1, 2, 0, g, [()])
        test(1, 2, 1, g, [(2,)])
    test(2, 2, 0, 1, [()])
    test(2, 2, 1, 1, [(2,), (1, 1)])
