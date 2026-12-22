"""Compare (7) and (34) with full weight-orbit counts and Kostka inversion."""
from collections import Counter
from functools import cache
from itertools import product, permutations
from math import factorial, comb, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import orbits, decompose, partitions
assert __debug__


def alternant(n):
    for p in permutations(range(n)):
        sign = (-1)**sum(y > x for i, x in enumerate(p) for y in p[:i])
        yield tuple(x-i for i, x in enumerate(p)), sign


def transpose(x):
    return tuple(sum(v >= i for v in x) for i in range(1, max(x, default=0)+1))


def series(n, f, c, r, s, transposed):
    # u -> q*u makes all powers nonnegative. A deliberately generous base
    # allows both extraction and exact Newton division by the site count.
    d = r+s
    cap = n+f+d
    types = (cap+1)**d*(f+c+d*cap+1)
    bound = (comb(types+n, n)*2**(r*s+1)*(cap+2)**(2*d)
             *factorial(r)*factorial(s))
    bits = bound.bit_length()+3
    q = 1 << bits

    @cache
    def factors(h, i, j):
        length = f-c+1-i+j
        if length <= 0:
            return 0
        parity = c+(i+j if transposed else 0)
        return (-1)**((h-1)*parity)*q**(i*h)*((q**(h*length)-1)//(q**h-1))

    @cache
    def site(k, w):
        if not k:
            return int(not any(w))
        out = 0
        for h in range(1, k+1):
            ranges = [range(min(1, x//h)+1 if transposed else x//h+1) for x in w]
            for v in product(*ranges):
                out += (factors(h, sum(v[:r]), sum(v[r:]))
                        *site(k-h, tuple(x-h*y for x, y in zip(w, v))))
        result, rem = divmod(out, k)
        assert rem == 0
        return result

    pairs = list(product(range(r), range(r, d)))

    @cache
    def with_cross(k, w):
        if not k:
            return site(n, w)
        out = with_cross(k-1, w)
        if k <= d:
            i = k-1
            for j in range(1, (w[i] if transposed else min(w[i], 2))+1):
                coeff = ((-1)**j*((q**(j+1)-1)//(q-1))
                         if transposed else (0, -1-q, q)[j])
                out += coeff*with_cross(k-1, w[:i]+(w[i]-j,)+w[i+1:])
        else:
            i, j = pairs[k-d-1]
            if w[i] and w[j]:
                out -= q*with_cross(k-1, tuple(x-int(l in (i, j)) for l, x in enumerate(w)))
        return out

    @cache
    def polynomial(u, y):
        assert len(u) == r and len(y) == s
        out = 0
        for (a, sa), (b, sb) in product(alternant(r), alternant(s)):
            w = tuple(x+j for x, j in zip(u+y, a+b))
            if min(w, default=0) >= 0:
                assert max(w, default=0) <= cap
                out += sa*sb*with_cross(d+len(pairs), w)
        return (1-q)*out

    def value(u, y, B):
        shift = bits*(B-c+sum(u))
        v = polynomial(u, y)
        x = ((v+((1 << (shift-1)) if shift else 0)) >> shift) % q
        return x-q if 2*x >= q else x

    return value


def run(n, f, d):
    direct = decompose(list(partitions(n*f, n)), lambda w: orbits(w, f, f)[n])
    stats = Counter()
    for c in range(d+1):
        trans = series(n, f, c, d-c, c, True)
        ordinary = {}
        for shape, actual in direct.items():
            if len(shape) < 2 or shape[1] < c or max(shape[2:], default=0) > d:
                continue
            B = shape[1]
            nu = shape[2:]+(0,)*(n-len(shape))
            plus = tuple(x-c for x in nu if x > c)
            minus = tuple(c-x for x in nu[::-1] if x < c)
            ut, yt = transpose(plus), transpose(minus)
            u = ut+(0,)*(d-c-len(ut))
            y = yt+(0,)*(c-len(yt))
            got = trans(u, y, B)
            assert got == actual, (n, f, c, shape, got, actual)
            stats["subset"] += 1
            stats["full width"] += max(nu, default=0) == d
            stats["positive"] += actual > 0
            stats["mixed"] += bool(plus and minus)
            if len(plus)+len(minus) <= 3 and sum(plus)+sum(minus) <= 7:
                key = len(plus), len(minus)
                if key not in ordinary:
                    ordinary[key] = series(n, f, c, *key, False)
                check = ordinary[key](plus, minus, B)
                assert check == got, (n, f, c, shape, check, got)
                stats["ordinary"] += 1
                stats["ordinary mixed"] += bool(plus and minus)
    print(n, f, d, dict(stats))
    return stats


if __name__ == "__main__":
    total = Counter()
    for dims in ((3, 6, 6), (4, 5, 5), (5, 4, 4), (5, 5, 5), (6, 4, 4)):
        total.update(run(*dims))
    print("total", dict(total))
