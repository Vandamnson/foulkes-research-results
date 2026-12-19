"""Check the degree allocation and the two-slot and overlapping-profile tests."""
from collections import Counter
from itertools import product
from math import comb, factorial

from characters import partitions


def split(a, r):
    q, t = divmod(r, a)
    if t == 1:
        return (a,)*(q-1)+(a-1, 2)
    return (a,)*q+((t,) if t else ())


def allocation(limit):
    counts = Counter()
    for a in range(3, limit+1):
        for e in range(a):
            for b in range(2*a+1, 5*a+1):
                profiles = {}
                for pi in partitions(e, e):
                    if not pi:
                        continue
                    sizes = tuple(m+1 for m in pi)
                    r = b+1-len(pi)
                    extra = split(a, r)
                    key = tuple(sorted(sizes+extra, reverse=True))
                    assert sum(key) == b+1+e
                    assert min(key) >= 2 and max(key) == a and a in extra
                    assert len(key) == len(pi)+(r+a-1)//a
                    if key in profiles:
                        assert {profiles[key], sizes} == {(a,), (a-1, 2)}
                        assert e == a-1 and b % a == 1
                        counts['overlap'] += 1
                    profiles[key] = sizes
                    counts['profiles'] += 1
                    if sizes == (a,):
                        assert key[:2] == (a, a) and key[2] >= a-2
                        counts['single'] += 1
                    if sum(sizes) <= a:
                        continue
                    assert a not in sizes
                    if len(extra) == 2 and extra.count(a) == 1:
                        assert len(pi) < a and max(sizes) < extra[1] < a
                        counts['one extra smaller slot'] += 1
                    elif extra.count(a) >= 2:
                        assert sum(sizes) <= 2*a
                        counts['two largest slots'] += 1
                    elif a-1 not in sizes:
                        assert extra == (a, a-1, 2) and sum(sizes) <= 2*a-1
                        counts['a and a-1'] += 1
                    else:
                        assert extra == (a, a-1, 2) and sizes == (a-1, 2)
                        assert b == 2*a+2 and sum(sizes) == a+1
                        counts['one redirected entry'] += 1
    print('a through', limit, 'and 2a < b <= 5a')
    for key in sorted(counts):
        print(key, counts[key])


def pair(a, t, j):
    # Expand the j alternating edges of the star. Enumerate every assignment
    # of the leaves and individual x inputs to the two slots, without
    # requiring the leaves to lie opposite the center in advance.
    individual = a+t-2*j
    row = Counter()
    for center_on_left in (0, 1):
        for left_size in range(j, a+1):
            if a+t-left_size > a:
                continue
            for marked in range(j+1):
                # center has j-marked y letters, marked leaves have y.
                edge = (-1)**(j-marked)*comb(j, marked)
                for left_y in range(marked+1):
                    for left_x in range(j-marked+1):
                        singles = left_size-j*center_on_left-left_y-left_x
                        if not 0 <= singles <= individual:
                            continue
                        ways = comb(marked, left_y)*comb(j-marked, left_x)
                        ways *= comb(individual, singles)
                        l = center_on_left+left_y+left_x+singles
                        h = 1+j+individual-l
                        m = (j-marked)*center_on_left+left_y
                        row[left_size, m] += edge*ways*factorial(l-1)*factorial(h-1)
    factor = factorial(individual)*(factorial(t-1)//factorial(t-j)
                                  + (-1)**j*(factorial(a-1)//factorial(a-j)))
    assert bool(factor) == (a != t or j % 2 == 0)
    for i in range(j+1):
        assert row[a, i] == factor*(-1)**i*comb(j, i)
    assert all(r in (a, t) or r*r+(a+t-r)**2 < a*a+t*t for r, _ in row)


def pairs(limit):
    n = 0
    for a in range(3, limit+1):
        for t in range(2, a+1):
            for j in range(2, t+1):
                pair(a, t, j)
                n += 1
    print('direct star expansions through a =', limit, 'count', n)


def difference_product(sizes, edges):
    # Polynomial in two marked letters after symmetrizing equal slots.
    # The exponent vector at a slot determines its x exponent by subtraction.
    zero = ((0, 0),)*len(sizes)
    terms = {zero: 1}
    for i, j, color in edges:
        new = Counter()
        for word, val in terms.items():
            for site, sign in [(i, 1), (j, -1)]:
                v = list(word)
                z = list(v[site])
                z[color] += 1
                v[site] = tuple(z)
                assert sum(v[site]) <= sizes[site]
                new[tuple(v)] += sign*val
        terms = new
    out = Counter()
    for w, val in terms.items():
        out[tuple(sorted(zip(sizes, w)))] += val
    return {k: v for k, v in out.items() if v}


def marked(sizes, counts):
    return [(i, j) for i, deg in enumerate(counts)
            for j, n in enumerate([sizes[i]-deg, deg]) for _ in range(n)]


def special(limit):
    tests = 0
    for a in range(3, limit+1):
        # Check (10) and its vanishing when all largest slots are unmarked.
        for b in range(2*a+1, 5*a+1):
            sizes = (a,)+split(a, b)
            c = sizes.index(a-1) if b % a == 1 else 2
            row = difference_product(sizes, [(0, 1, 0)]*2+[(c, 0, 0)]*(a-2))
            assert row and not any(all(d < a or not sum(w) for d, w in m) for m in row)
            assert sum(val for m, val in row.items()
                       if sum(bool(sum(w)) for _, w in m) == 1 and (a, (a, 0)) in m)
            tests += 1

        # The marked polynomial from the exceptional original pair is
        # recovered after the projection. Test the monomials including
        # both colors. For a=3, pass to unordered pairs at the outset.
        sizes = (a-1, 2, a, a-1, 2)
        seen = set()
        for counts in product(range(a), range(3)):
            if a == 3 and counts[0] > counts[1]:
                continue
            entries = marked(sizes[:2], counts)
            edges = [(i, 4 if n == 0 else 2, color)
                     for n, (i, color) in enumerate(entries)]
            row = difference_product(sizes, edges)
            kept = {m: v for m, v in row.items()
                    if all(d < a or not sum(w) for d, w in m)
                    and sum(bool(sum(w)) for _, w in m) == 2}
            expect = tuple(sorted((d, (d-counts[i], counts[i]) if i < 2 else (0, 0))
                                  for i, d in enumerate(sizes)))
            assert kept == {expect: 1} and expect not in seen
            seen.add(expect)
            tests += 1
    print('explicit symmetrized polynomial checks through a =', limit, 'count', tests)


if __name__ == '__main__':
    allocation(19)
    pairs(13)
    special(15)
