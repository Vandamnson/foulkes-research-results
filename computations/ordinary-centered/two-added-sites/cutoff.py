"""Test the mean-degree cutoff via all orders below n in equation (4)."""
from tests import P, bound_count, partitions, rank, orbits
from functools import cache
from random import Random
from math import prod, comb


def jet(j, n, gam, alt, basis, rng):
    # Random dependence x at a point on the lower mean-zero locus.
    x = [0]
    while 0 in x:
        old = [rng.randrange(1, P) for _ in range(j)]
        x = [(-sum(old)) % P]+old
    z = []
    for _ in gam:
        r = [rng.randrange(P) for _ in range(j-1)]
        y = -sum(a*b for a, b in zip(r, old))*pow(x[-1], -1, P) % P
        z.append([0]+r+[y])
    v = [rng.randrange(P) for _ in old]
    v.insert(0, (-sum(v)) % P)
    rows = [[0]*len(basis) for _ in range(n)]
    for m in range(j+1):
        order = [i for i in range(j+1) if i != m]

        @cache
        def det(cols):
            if not cols:
                return 1
            r = z[len(cols)-1]
            return sum((-1)**(i+len(cols)-1)*(r[order[c]]-r[m])
                       * det(cols[:i]+cols[i+1:]) for i, c in enumerate(cols)) % P
        vec = [sum(w*prod(map(det, k)) for k, r, w in terms) % P for terms in basis]
        for d, row in enumerate(rows):
            coeff = (-1)**(m*alt)*comb(n, d)*pow(x[m], n-d, P)*pow(v[m], d, P)
            for i, val in enumerate(vec):
                row[i] = (row[i]+coeff*val) % P
    return rows


def check(j, h, s):
    rng = Random(77087+j*100+h*10+s)
    ranks = positive = controls = 0
    for deg in range(max(s, j*h), (s-1)*j+1):
        for gam in partitions(deg, j-1, deg):
            n = gam[0]
            if n < s:
                continue
            R = j*s-deg
            q = n+s+R
            alt = q % 2
            expected = bound_count(j, h, s-1, alt, gam)
            if not expected:
                continue
            basis = list(orbits(j, h, s-1, gam, alt))
            rows = (r for _ in range(expected+3) for r in jet(j, n, gam, alt, basis, rng))
            got = rank(rows)
            if j == s == n == 2:
                assert got == 0 and expected == 1
                controls += 1
            else:
                assert got == expected, (j, s, gam, got, expected)
                ranks += got
                positive += 1
    print(j, h, s, positive, ranks, controls, flush=True)


if __name__ == "__main__":
    print("j h s positive-labels rank-sum exceptional-zero")
    for args in ((2, 0, 2), (3, 0, 2), (4, 0, 2), (5, 0, 2),
                 (3, 0, 4), (3, 2, 6), (4, 0, 3), (4, 1, 4), (5, 1, 3)):
        check(*args)
