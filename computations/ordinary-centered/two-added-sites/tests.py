"""Ranks of the one-site and two-site adjoints on the centered hyperplanes."""
from collections import Counter
from functools import cache
from itertools import permutations, combinations, product
from math import prod
from random import Random
from finite import strips

P = 1009
assert __debug__ and all(P % i for i in range(2, 32))


@cache
def bound_count(a, h, s, alt, rho):
    if not a:
        return int(not rho)
    if len(rho) > a or not a*h <= sum(rho) <= a*s:
        return 0
    value = sum((-1)**(alt*(m-1))*sign*bound_count(a-m, h, s, alt, nu)
                for m in range(1, a+1)
                for d, nu, sign in strips(rho, m) if h <= d <= s)
    assert value >= 0 and not value % a
    return value//a


def parity(order):
    return (-1)**sum(x > y for i, x in enumerate(order) for y in order[i+1:])


def partitions(x, length, cap):
    if x == 0:
        yield ()
    elif length:
        for i in range(min(x, cap), 0, -1):
            for p in partitions(x-i, length-1, i):
                yield (i,)+p


def columns(gam, j, c):
    heights = [sum(x >= i for x in gam) for i in range(1, gam[0]+1)]
    def rec(t, col_list, degrees):
        if t == len(heights):
            yield tuple(col_list), tuple(degrees)
            return
        for S in combinations(range(j), heights[t]):
            if t and heights[t] == heights[t-1] and S < col_list[-1]:
                continue
            if all(degrees[i] < c for i in S):
                new = [x+int(i in S) for i, x in enumerate(degrees)]
                yield from rec(t+1, col_list+[S], new)
    yield from rec(0, [], [0]*j)


def orbits(j, h, s, gam, alt):
    seen = set()
    for parts, deg in columns(gam, j, s):
        if min(deg) < h or max(deg) > s or parts in seen:
            continue
        terms = Counter()
        for order in permutations(range(j)):
            image = [tuple(order[i] for i in c) for c in parts]
            sign = parity(order)**alt*prod(map(parity, image))
            key = tuple(sorted((tuple(sorted(c)) for c in image), key=lambda c: (-len(c), c)))
            seen.add(key)
            terms[key] += sign
        if any(terms.values()):
            yield [(k, tuple(s-sum(i in c for c in k) for i in range(j)), a)
                   for k, a in terms.items() if a]


def rank(rows):
    piv = {}
    for row in rows:
        for i, x in enumerate(row):
            if x:
                if i not in piv:
                    piv[i] = [v*pow(x, -1, P) % P for v in row]
                    break
                row[:] = [(a-x*b) % P for a, b in zip(row, piv[i])]
    return len(piv)


@cache
def split(r):
    B = sum(r)
    A = B//2
    all_pairs = []
    for u in product(*(range(i+1) for i in r)):
        v = tuple(a-b for a, b in zip(r, u))
        if sum(u) == A and max(u) < A and max(v) < B-A:
            all_pairs.append((u, v))
    assert all_pairs
    return all_pairs


def sample(a, s, ell, rho, polys, rng, roots, diagonal):
    def row(n, total=0):
        b = [rng.randrange(P) for _ in range(n-1)]
        return b+[(total-sum(b)) % P]
    if diagonal:
        assert roots == 2
        t = row(a, -1)
        rows = [[1, 0]+t, [0, 1]+t]+[[0, 0]+row(a) for _ in rho]
    else:
        rows = [row(a+roots) for _ in range(len(rho)+roots)]

    @cache
    def minor(cols):
        if not cols:
            return 1
        return sum((-1)**(len(cols)-1+i)*rows[len(cols)-1][v]*minor(cols[:i]+cols[i+1:])
                   for i, v in enumerate(cols)) % P

    def power(vals, r):
        return prod(pow(x, n, P) for x, n in zip(vals, r)) % P

    ans = [0]*len(polys)
    for new in permutations(range(a+roots), roots):
        old = tuple(i for i in range(a+roots) if i not in new)
        factor = parity(new+old)**((a+s) % 2)*pow(minor(new), ell-rho[0], P)
        if not factor:
            continue
        if roots == 1:
            vals = [rows[0][i] for i in old]
        else:
            left = [minor((i, new[1])) for i in old]
            right = [minor((new[0], i)) for i in old]

        @cache
        def pref(r):
            if roots == 1:
                return power(vals, r)
            return sum(power(left, u)*power(right, v) for u, v in split(r)) % P

        @cache
        def det(c):
            return minor(new+tuple(old[i] for i in c))

        for j, terms in enumerate(polys):
            v = sum(w*pref(r)*prod(map(det, k)) for k, r, w in terms)
            ans[j] = (ans[j]+factor*v) % P
            if diagonal and set(new) != {0, 1}:
                assert not (factor*v) % P

    if diagonal:
        @cache
        def ordinary(c):
            if not c:
                return 1
            return sum((-1)**(len(c)-1+i)*rows[len(c)+1][v+2]*ordinary(c[:i]+c[i+1:])
                       for i, v in enumerate(c)) % P
        for j, terms in enumerate(polys):
            direct = sum(2*len(split(r))*w*power(t, r)*prod(map(ordinary, k))
                         for k, r, w in terms)
            assert ans[j] == direct % P
    return ans


def compare(a, s, h, L):
    B, ell = a-L, s+L
    rng = Random(999321+a*10000+s*1000+h*100+L)
    alt = (a+s) % 2
    positive = dims = maxrank = 0
    roots = 1 if L > s or (L >= 3 and 2*L-3 >= s) else 2
    if roots == 2:
        assert B >= 4 and s-h <= B-2
    for rho in partitions(a*s-B, a-2, ell):
        expected = bound_count(a, h, s, alt, rho)
        if not expected:
            continue
        basis = list(orbits(a, h, s, rho, alt))
        for diag in ([False, True] if roots == 2 else [False]):
            rows = (sample(a, s, ell, rho, basis, rng, roots, diag) for _ in range(expected+3))
            got = rank(rows)
            assert got == expected, (a, s, h, L, rho, got, expected, diag)
        positive += 1
        dims += expected
        maxrank = max(maxrank, expected)
    print(a, s, h, L, roots, positive, dims, maxrank, flush=True)


if __name__ == "__main__":
    print("a s h L roots labels-positive ranks-sum max-rank")
    for args in ((4, 2, 0, 0), (4, 2, 0, 3), (5, 2, 0, 0), (5, 2, 0, 1),
                 (5, 2, 0, 3), (5, 2, 0, 4), (5, 3, 1, 1), (5, 3, 0, 3),
                 (6, 2, 0, 1), (6, 2, 0, 2), (6, 2, 0, 4), (6, 3, 0, 0), (6, 3, 1, 1)):
        compare(*args)
