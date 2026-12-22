"""Exact arithmetic for deleting two consecutive scalar levels by interpolation."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import prod
from collections import Counter
assert __debug__


def parts(n, m):
    if n == 0:
        yield ()
    for k in range(min(m, n), 0, -1):
        for tail in parts(n-k, k):
            yield (k,)+tail


def strips(shape):
    for shifts in product((0, 1), repeat=len(shape)):
        reduced = tuple(r-s for r, s in zip(shape, shifts))
        if all(i >= j for i, j in zip(reduced, reduced[1:])):
            yield tuple(r for r in reduced if r), sum(shifts)


def divided(nodes, values):
    for d in range(1, len(nodes)):
        values = [(y-x)/(nodes[i+d]-nodes[i])
                  for i, (x, y) in enumerate(zip(values, values[1:]))]
    return values[0]


def check(q, F, k, limit, width):
    def g(v):
        return prod((1-q**(F-1+i))/(1-q**i) for i in range(1, v+1))

    @cache
    def schur(shape, length):
        if len(shape) > length:
            return 0
        ans = q**sum(i*r for i, r in enumerate(shape))
        for i, row in enumerate(shape):
            for j in range(row):
                hook = row-j+sum(r > j for r in shape[i+1:])
                ans *= (1-q**(length+j-i))/(1-q**hook)
        return ans

    @cache
    def fill(shape, alphabet):
        # Branch by the horizontal strip on the last letter.
        if not shape:
            return 1
        if len(shape) > len(alphabet):
            return 0
        options = [range(low, high+1) for low, high in zip(shape[1:]+(0,), shape)]
        return sum(alphabet[-1]**(sum(shape)-sum(x))
                   *fill(tuple(r for r in x if r), alphabet[:-1])
                   for x in product(*options))

    count = Counter()
    for size in range(limit+1):
        for shape in parts(size, width):
            # Univariate expansion of s_shape[A_{F+1} - w - qw].
            poly = [Q(0)]*(size+1)
            for a, i in strips(shape):
                for b, j in strips(a):
                    poly[i+j] += (-1)**(i+j)*q**j*schur(b, F+1)
            lhs = sum(b*g(k+i) for i, b in enumerate(poly))
            nodes = [q**i for i in range(size+1)]
            vals = [sum(b*w**i for i, b in enumerate(poly)) for w in nodes]
            assert vals[0] == q**(2*size)*schur(shape, F-1)
            rhs = Q(0)
            for d in range(size+1):
                v = divided(nodes[:d+1], vals[:d+1])
                weight = q**(d*(k+d))*prod((1-q**(F-i))/(1-q**(k+i))
                                             for i in range(1, d+1))
                rhs += v*weight
                if d+2 <= F+1:
                    alphabet = tuple(q**j for j in range(F+1))
                    assert vals[d] == fill(shape, alphabet[:d]+alphabet[d+2:])
                    # Split the two moving nodes, by a product divided difference.
                    split = 0
                    for i in range(d+1):
                        xs = alphabet[:i+1]
                        ys = alphabet[i+1:d+2]
                        w = [divided(ys, [fill(shape, tuple(z for z in alphabet
                                                          if z != x and z != y))
                                          for y in ys]) for x in xs]
                        split += q**(d-i)*divided(xs, w)
                    assert v == split
                    count["two node differences"] += 1
                if d <= size:
                    xs = tuple(nodes[:d+1])
                    single = divided(xs, [fill(shape, xs[:i]+xs[i+1:])
                                          for i in range(d+1)])
                    expected = ((-1)**d*schur(tuple(j-1 for j in shape if j > 1), d+1)
                                if len(shape) == d else 0)
                    assert single == expected
                    count["single differences"] += 1
            assert g(k)*rhs == lhs
            count["moments"] += 1
            count["nonzero corrections"] += lhs != g(k)*vals[0]
    print("q F k max_size max_width", q, F, k, limit, width, dict(count), flush=True)


if __name__ == "__main__":
    for case in [(Q(1, 2), 7, 9, 6, 4), (Q(4, 5), 9, 7, 8, 2),
                 (Q(12, 13), 10, 14, 7, 3), (Q(-2, 3), 8, 6, 7, 2)]:
        check(*case)
