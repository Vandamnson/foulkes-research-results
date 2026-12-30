"""Compare ranks after centering and site projection with marker Weyl counts."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations
from math import prod
from random import Random
from adjoint import columns, parity, partitions

P = 1009


@cache
def powers(total, length):
    if length == 1:
        return ((total,),)
    return tuple((r,)+v for r in range(total+1) for v in powers(total-r, length-1))


@cache
def weights(j, c, alt):
    choices = combinations if alt else combinations_with_replacement
    return Counter(tuple(map(sum, zip(*items))) for items in choices(powers(c, j), j))


def count(j, c, gam, alt):
    target = gam+(0,)*(j-len(gam))
    W = weights(j, c, alt)
    return sum(parity(p)*W[tuple(x+p[i]-i for i, x in enumerate(target))]
               for p in permutations(range(j)))


def orbit_basis(j, c, gam, alt):
    # Work before dividing by the determinant factor and skip full columns in f0.
    seen = set()
    for sets, deg in columns(gam, j, c):
        if deg != (c,)*j:
            continue
        parts = tuple(s for s in sets if len(s) < j)
        if parts in seen:
            continue
        terms = Counter()
        for order in permutations(range(j)):
            image = [tuple(order[i] for i in s) for s in parts]
            sign = parity(order)**alt*prod(map(parity, image))
            key = tuple(sorted((tuple(sorted(s)) for s in image), key=lambda s: (-len(s), s)))
            seen.add(key)
            terms[key] += sign
        if any(terms.values()):
            yield {k: a for k, a in terms.items() if a}


def evaluate(j, k, d, alt, basis, rng):
    def sample():
        row = [rng.randrange(1, P) for _ in range(j)]
        return [(-sum(row)) % P] + row
    x = sample()
    while 0 in x:
        x = sample()
    y = [sample() for _ in range(j-1)]
    ans = [0]*len(basis)
    for h in range(j+1):
        order = [i for i in range(j+1) if i != h]
        power = (-1)**(h*alt)*pow(x[h], k+d, P)
        ynew = [[(r[i]-r[h]*x[i]*pow(x[h], -1, P)) % P for i in order] for r in y]

        @cache
        def det(s):
            if not s:
                return 1
            return sum((-1)**(i+len(s)-1)*ynew[len(s)-1][col]*det(s[:i]+s[i+1:])
                       for i, col in enumerate(s)) % P

        for i, f in enumerate(basis):
            v = sum(w*prod(map(det, c)) for c, w in f.items())
            ans[i] = (ans[i]+power*v) % P
    return ans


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


def compare(j, c):
    rng = Random(70131+j*100+c)
    tests = positive = total = biggest = 0
    for gam in partitions(j*c, j, j*c):
        t = gam[-1] if len(gam) == j else 0
        for N in (2, 3):
            k = N+gam[0]-c
            b = j+k+1
            q = b+c
            expected = count(j, c, gam, q % 2)
            assert expected >= 0
            tests += 1
            if expected:
                alt = (q+t) % 2
                polys = list(orbit_basis(j, c, gam, alt))
                rows = (evaluate(j, k, c-t, alt, polys, rng) for _ in range(expected+3))
                got = rank(rows)
                assert got == expected, (j, c, k, gam, got, expected)
                positive += 1
                total += got
                biggest = max(biggest, got)
    print(j, c, tests, positive, total, biggest, flush=True)


if __name__ == "__main__":
    assert all(P % i for i in range(2, 32))
    print("j c labels-and-parities positive ranks-sum max-rank")
    for j, c in [(2, 5), (3, 4), (3, 7), (4, 3), (4, 4), (5, 2), (5, 3), (6, 1)]:
        compare(j, c)
