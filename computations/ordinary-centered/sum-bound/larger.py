"""Direct orbit tests of Larger.md and recovery after slot polarization."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from math import comb

from characters import normal, orbits, partitions


def parameters(a, b, e, n):
    s = (a+1)//2
    f = a+n*s+n*(n-1)//2
    B = b+1-f
    u = (B+a-1)//a
    assert s+n <= a and s*n >= 2*e+3*(e//(s-1))
    assert B >= e and B-e >= 2*u
    return s, f, u


def two_rows(n, m, d, p, lo=1):
    def raw(x, y):
        if min(x, y) < 0:
            return 0
        return sum(orbits(normal((x, y)), lo, m)[:n+1])

    def wt(x, y):
        if lo == 2:
            return raw(x, y)
        return raw(x, y)-raw(x-1, y)-raw(x, y-1)+raw(x-1, y-1)

    return wt(d-p, p)-wt(d-p+1, p-1)


@cache
def character(a, e, p, all_marks):
    # Product (5) or (6), with one marked variable. Direct geometric
    # series multiplication, using the degree of each marked generator.
    q = Counter({(0, 0): 1})
    for m in range(1, min(e+1, a)):
        labels = [0] if m == 1 else [0, 1]
        if all_marks:
            labels += list(range(2, m+2))
        for j in labels:
            for i in range(m, e+1):
                for w in range(j, p+1):
                    q[i, w] += q[i-m, w-j]
    return q[e, p]


def compare(a, b, e, n, marks):
    parameters(a, b, e, n)
    d = b+1+e
    assert a*b >= 2*d
    print('a b d', a, b, d)
    for p in marks:
        source = two_rows(a, b, d, p)
        target = two_rows(b, a, d, p)
        sites = two_rows(a, d, d, p)
        free = two_rows(d, a, d, p, 2)
        C = free-target
        D = sites-source
        upper = character(a, e, p, True)
        lower = character(a, e, p, False)
        assert C == upper and D >= lower
        assert free-sites >= upper-lower
        assert target >= source >= 0
        print('  label', (a*b-d, d-p, p), 'S T C D lower', source, target, C, D, lower)


def slots(a, b, E, n):
    s, f, u = parameters(a, b, E, n)
    added = (a,)+tuple(range(s, s+n))
    total = repeated = 0
    least = None
    for e in range(E+1):
        images = set()
        for pi in partitions(e, e, a-1):
            sizes = tuple(v+1 for v in pi)
            L = len(sizes)
            left = b+1-L-f-2*u
            whole, rest = divmod(left, a-2)
            final = (a,)*whole+((rest+2,) if rest else ())
            final += (2,)*(u-len(final))
            assert len(final) == u and min(final) >= 2 and max(final) <= a
            key = tuple(sorted(sizes+added+final))
            assert key not in images and sum(key) == b+1+e
            images.add(key)
            free = [j for j in range(s, s+n) if j not in sizes]
            m = sizes.count(a)
            assert len(free) >= 2*m
            budget = sum(free[2*m:])-sum(sizes)
            assert budget >= 0
            least = budget if least is None else min(least, budget)
            total += 1
            repeated += int(m > 1)
    print('profiles a b E N', a, b, E, n, 'count', total, 'repeated', repeated, 'min spare', least)


def split(a, j):
    left, right = (2, 0) if j == 2 else ((j+1)//2, j//2)
    assert max(left, right) <= (a+1)//2
    assert j < 2 or left >= 2
    return left, right


def recover(a, copies):
    # Check the two-color polarization step after the zero-coordinate
    # test and removal of pure factors. Identify each pair of assigned slots.
    # Equal-sized original slots are in the symmetric tensor power.
    colors = [(u, j-u) for j in range(a+1) for u in range(j+1)]
    choices = {}
    for c in colors:
        l, r = split(a, sum(c))
        # Expand the polarized monomial by choosing the l entries in the
        # first position. On identifying the pair the coefficients sum to 1.
        z = Counter()
        for u in range(l+1):
            v = l-u
            if u <= c[0] and v <= c[1]:
                z[((u, v), (c[0]-u, c[1]-v))] = comb(c[0], u)*comb(c[1], v)
        assert sum(z.values()) == comb(l+r, l)
        assert all(tuple(x+y for x, y in zip(i, j)) == c for i, j in z)
        choices[c] = next(iter(z))
    seen = set()
    for monomial in combinations_with_replacement(colors, copies):
        code = tuple(choices[col] for col in monomial)
        assert code not in seen
        seen.add(code)
    print('two-color inputs at size', a, 'copies', copies, 'count', len(seen))


if __name__ == '__main__':
    compare(11, 66, 12, 5, [2, 4, 8, 11, 12])
    slots(11, 66, 12, 5)
    slots(18, 175, 34, 9)
    recover(11, 1)
    recover(18, 2)
    parameters(64, 1024, 230, 16)
