"""Direct two-sided ordinary plethysm and multi-input character check."""
from collections import Counter
from functools import cache
from itertools import permutations


def vectors(n, r):
    if r == 1:
        yield (n,)
        return
    for i in range(n + 1):
        for tail in vectors(n-i, r-1):
            yield (i, *tail)


@cache
def weyl(r):
    return [(tuple(j-i for i, j in enumerate(p)),
             (-1)**sum(j > k for a, k in enumerate(p) for j in p[:a]))
            for p in permutations(range(r))]


def schur(weight, shape):
    return sum(sign*weight(tuple(x+y for x, y in zip(shape, shift)))
               for shift, sign in weyl(len(shape)))


def ordinary(n, e, r):
    # No carries are possible. The last exponent is fixed by total degree.
    base = n * e + 1

    def pack(p):
        return sum(v * base**j for j, v in enumerate(p[:-1]))

    f = [Counter() for _ in range(n + 1)]
    f[0][0] = 1
    for p in vectors(e, r):
        k = pack(p)
        for l in range(1, n+1):
            for w, c in f[l-1].items():
                f[l][w+k] += c

    def weight(p):
        if min(p) < 0:
            return 0
        assert sum(p) == n * e
        return f[n][pack(p)]

    return lambda lam: schur(weight, lam)


def product(b):
    r = b - 2
    f = [Counter() for _ in range(b + 1)]
    f[0][(0,)*r, 0] = 1
    for i in range(1, b+1):
        for p in vectors(i, r):
            for j in ([-1] if i == 1 else range(-1, i+1)):
                for n in range(i, b+1):
                    for (w, u), c in f[n-i].items():
                        f[n][tuple(x+y for x, y in zip(w, p)), u+j] += c

    def weight(p):
        d = sum(p)
        return f[d][p, 0] - f[d][p, d-b-1]

    return lambda alpha: schur(weight, alpha)


for b in (4, 6):
    a = b - 1
    source = ordinary(a, b, a)
    target = ordinary(b, a, a)
    predicted = product(b)
    total = 0
    p = [1] + [0]*b
    for i in range(2, a+1):
        for d in range(i, b+1):
            p[d] += p[d-i]
    for d in range(b+1):
        for alpha in vectors(d, b-2):
            if tuple(sorted(alpha, reverse=True)) != alpha:
                continue
            lam = tuple(b+x for x in alpha) + (b-d,)
            s, t = source(lam), target(lam)
            assert s <= t == predicted(alpha)
            if alpha[0] == d:
                assert s == p[d]
            total += 1
    print('width', b, 'upper partitions checked by direct ordinary extraction', total)
