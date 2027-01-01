"""Exact small Weyl products, interlacings and one-site averages."""
from itertools import combinations, product
from math import comb
from fractions import Fraction as Q
from functools import cache


@cache
def dim(a):
    top = bot = 1
    for i, x in enumerate(a):
        for j in range(i):
            top *= a[j]-x+i-j
            bot *= i-j
    assert top % bot == 0
    return top//bot


def weights(n):
    for ch in combinations(range(n+6), n):
        w = tuple(reversed([x-i-3 for i, x in enumerate(ch)]))
        if w.count(0) >= 2:
            yield w


def test_weyl():
    wcount = branches = 0
    for n in range(3, 10):
        for w in weights(n):
            wcount += 1
            i = w.index(0)+w.count(0)//2
            v = w[:i]+w[i+1:]
            nonzero = sum(x != 0 for x in w)
            size = sum(map(abs, w))
            # Discard decreasing factors and replace distances by slack/2.
            bound = Q(1)
            for x in w:
                if x:
                    bound *= 1+Q(2*abs(x), n-nonzero)
            assert Q(dim(w), dim(v)) <= bound
            check = 0
            for u in product(*(range(b, a+1) for a, b in zip(w, w[1:]))):
                e = size-sum(map(abs, u))
                assert e >= 0
                assert dim(v) <= (n-1)**e * dim(u)
                assert sum(abs(x-y) for x, y in zip(u, v)) == e
                branches += 1
                check += dim(u)
            assert check == dim(w)
    print("highest weights / branches", wcount, branches)


def test_average():
    trials = 0
    for n in range(2, 21):
        for m in range(1, 32):
            # Uniform composition in the symmetric-power representation.
            for k in range(0, m+1):
                value = sum(comb(l, k)*comb(n-2+m-l, m-l)
                            for l in range(k, m+1))
                assert value*comb(n+k-1, k) == comb(m, k)*comb(n+m-1, m)
                trials += 1
    print("symmetric-power binomial averages", trials)


if __name__ == "__main__":
    test_weyl()
    test_average()
