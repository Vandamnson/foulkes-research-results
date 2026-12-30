"""Compare ranks after centering the first row and site projection with marker Weyl counts."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations
from math import prod
from random import Random
from mixed import columns, parity, partitions

P = 1009


@cache
def powers(total, length):
    if length == 1:
        return ((total,),)
    return tuple((r,)+v for r in range(total+1) for v in powers(total-r, length-1))


@cache
def weights(j, h, s, alt):
    choices = combinations if alt else combinations_with_replacement
    alphabet = [v for d in range(h, s) for v in powers(d, j)]
    return Counter(tuple(map(sum, zip(*items))) for items in choices(alphabet, j))


def count(j, h, s, gam, alt):
    target = gam+(0,)*(j-len(gam))
    W = weights(j, h, s, alt)
    return sum(parity(p)*W[tuple(x+p[i]-i for i, x in enumerate(target))]
               for p in permutations(range(j)))


def orbits(j, h, s, gam, alt):
    seen = set()
    for parts, deg in columns(gam, j, s-1):
        if min(deg) < h or max(deg) >= s or parts in seen:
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


def evaluate(j, ell, alt, basis, rng):
    x = [0]
    while 0 in x:
        rest = [rng.randrange(1, P) for _ in range(j)]
        x = [(-sum(rest)) % P]+rest
    y = [[0]+[rng.randrange(P) for _ in range(j)] for _ in range(j)]
    ans = [0]*len(basis)
    for m in range(j+1):
        order = [i for i in range(j+1) if i != m]
        power = (-1)**(m*alt)*pow(x[m], ell, P)
        ynew = [[(r[i]-r[m]*x[i]*pow(x[m], -1, P)) % P for i in order] for r in y]

        @cache
        def det(c):
            if not c:
                return 1
            return sum((-1)**(i+len(c)-1)*ynew[len(c)-1][col]*det(c[:i]+c[i+1:])
                       for i, col in enumerate(c)) % P

        @cache
        def prefactor(r):
            return prod(pow(x[i], d, P) for i, d in zip(order, r)) % P

        for i, f in enumerate(basis):
            v = sum(w*prod(map(det, c))*prefactor(r) for c, r, w in f)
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


def compare(j, h, s):
    rng = Random(71531+j*100+h*10+s)
    tests = positive = total = biggest = 0
    for degree in range(j*h, j*(s-1)+1):
        R = j*s-degree
        for gam in partitions(degree, j, degree):
            for eps in (0, 1):
                ell = max(s+2, gam[0]+1)+eps
                alt = (ell+R) % 2
                expected = count(j, h, s, gam, alt)
                assert expected >= 0
                tests += 1
                if expected:
                    polys = list(orbits(j, h, s, gam, alt))
                    rows = (evaluate(j, ell, alt, polys, rng) for _ in range(expected+4))
                    got = rank(rows)
                    assert got == expected, (j, h, s, ell, gam, got, expected)
                    positive += 1
                    total += got
                    biggest = max(biggest, got)
    print(j, h, s, tests, positive, total, biggest, flush=True)


if __name__ == "__main__":
    assert all(P % i for i in range(2, 32))
    print("j h s labels-and-parities positive ranks-sum max-rank")
    for tup in [(1, 1, 5), (2, 1, 7), (3, 1, 4), (3, 2, 6), (4, 1, 3), (4, 1, 4)]:
        compare(*tup)
