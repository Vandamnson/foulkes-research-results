"""Compare (11) with full weight enumeration and Kostka inversion."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import decompose, orbits, partitions
assert __debug__


def vertical(tau):
    for bits in product((0, 1), repeat=len(tau)):
        a = tuple(x-y for x, y in zip(tau, bits))
        if all(s >= t for s, t in zip(a, a[1:])):
            yield tuple(t for t in a if t), sum(bits)


def times(a, b):
    out = Counter()
    for (i, j), x in a.items():
        for (s, t), y in b.items():
            out[i+s, j+t] += x*y
    return {k: v for k, v in out.items() if v}


def add(a, b, sign=1):
    out = Counter(a)
    for k, v in b.items():
        out[k] += sign*v
    return {k: v for k, v in out.items() if v}


one = {(0, 0): 1}


@cache
def schur(shape, alphabet):
    # Semistandard fillings by iterated interlacing, for two variables or q.
    if not shape:
        return one
    if len(alphabet) < len(shape):
        return {}
    out = {}
    for row in product(*(range(t, s+1) for s, t in zip(shape, shape[1:]+(0,)))):
        d = sum(shape)-sum(row)
        a, b = alphabet[-1]
        parent = tuple(x for x in row if x)
        out = add(out, times({(a*d, b*d): 1}, schur(parent, alphabet[:-1])))
    return out


@cache
def group(i, j, shape, length):
    # Write (power of q, number of missing sites).
    transverse = schur(shape, tuple(product(range(i+1), range(j+1))))
    poly = {(shape, 0, 0): 1}
    for power in {(1, 0): (0, -1), (0, 1): (0, 1), (1, 1): (0,)}.get((i, j), ()):
        out = Counter()
        for (tau, u, k), coeff in poly.items():
            for sigma, v in vertical(tau):
                out[sigma, u+power*v, k+v] += coeff*(-1)**v
        poly = out
    scalar = {}
    alphabet = tuple((s, 0) for s in range(length))
    for (sigma, exponent, k), coeff in poly.items():
        scalar = add(scalar, times({(exponent, k): coeff}, schur(sigma, alphabet)))
    return transverse, scalar


@cache
def lists(u, y, limit=0):
    if not (u or y):
        return ((),)
    out = []
    for i in range(u+1):
        for j in range(y+1):
            key = 100*i+j
            if key <= limit:
                continue
            h = 1
            while i*h <= u and j*h <= y:
                for shape in partitions(h, h):
                    for rest in lists(u-i*h, y-j*h, key):
                        out.append(((i, j, shape),)+rest)
                h += 1
    return tuple(out)


def binary(poly, a, b):
    # The two lower weights after GL2 Weyl extraction in each alphabet.
    i = a[1] if len(a) == 2 else 0
    j = b[1] if len(b) == 2 else 0
    return sum((-1)**(u+v)*poly.get((i-u, j-v), 0)
               for u, v in product((0, 1), repeat=2))


@cache
def grouped(n, f, c, plus, minus):
    total = {}
    seen = mixed = 0
    for record in lists(sum(plus), sum(minus)):
        k = n-sum(sum(sh) for i, j, sh in record)
        assert k >= 0
        a = b = one
        for i, j, sh in record:
            x, y = group(i, j, sh, f-c+1-i+j)
            a = times(a, x)
            b = times(b, y)
        mult = binary(a, plus, minus)
        assert mult >= 0
        if not mult:
            continue
        seen += 1
        mixed += any(i == j == 1 for i, j, sh in record)
        empty = tuple((s, 0) for s in range(f-c+1))
        for (power, holes), coeff in b.items():
            count = k+holes
            g = schur((count,) if count else (), empty)
            total = add(total, times({(power, 0): mult*coeff}, g))
    return times(total, {(0, 0): 1, (1, 0): -1}), seen, mixed


def test(n, f, c):
    actual = decompose(list(partitions(n*f, n)), lambda w: orbits(w, f, f)[n])
    checked = pos = mixed = many = terms = 0
    for shape, value in actual.items():
        if len(shape) < 2 or shape[1] < c:
            continue
        tail = shape[2:]+(0,)*(n-len(shape))
        plus = tuple(x-c for x in tail if x > c)
        minus = tuple(c-x for x in tail[::-1] if x < c)
        if max(len(plus), len(minus)) > 2 or sum(plus+minus) > n:
            continue
        p, seen, crossing = grouped(n, f, c, plus, minus)
        got = p.get((shape[1]-c, 0), 0)
        assert value == got, (n, f, c, shape, got, value)
        checked += 1
        pos += value > 0
        mixed += crossing > 0
        many += seen > 1
        terms += seen
    print("n f c", n, f, c, "checks", checked, "positive", pos, "using 11", mixed,
          "multiple lists", many, "lists with repetitions", terms)


if __name__ == "__main__":
    for pair in [(4, 5), (5, 4), (5, 5), (5, 6), (6, 5)]:
        test(*pair, 2)
    test(6, 5, 4)
