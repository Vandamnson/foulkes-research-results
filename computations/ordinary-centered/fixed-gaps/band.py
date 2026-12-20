"""Check the band calculation and signed column witnesses in Sections 11-13."""
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from pathlib import Path
from functools import cache
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "mixed-center"))
from mixed import mixed

assert __debug__


def sources():
    count = odd = positive = 0
    parts = [(2,)*i + (1,)*j for i in range(4) for j in range(4-i)]
    for x, y in product(parts, repeat=2):
        if not x or sum(x) != sum(y):
            continue
        for a in range(len(x)+len(y), 9):
            s = mixed(a, 0, 1, x, y)
            assert s == int(min(x+y) == 2), (a, x, y, s)
            count += 1
            positive += s
            if a >= 7:
                assert mixed(a, 0, -1, x, y) == 0
                odd += 1
    print("mixed sources, even b", count, "positive", positive, "odd b", odd)


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def signed_pairs():
    # The X determinants must have used all 2m paired slots. Enumerate
    # all their orders, without assuming the Y or X determinant tests.
    trials = survive = 0
    for m in range(1, 5):
        for s in range(m+1):
            hits = 0
            for perm in permutations(range(2*m)):
                trials += 1
                i, j = perm[:m], perm[m:]
                y1, y2 = tuple(x//2 for x in i), tuple(x//2 for x in j)
                x1, x2 = y1[:s]+y2[s:], y2[:s]+y1[s:]
                ok = all(len(set(p)) == m for p in (y1, y2, x1, x2))
                assert ok == (len(set(y1)) == len(set(y2)) == m and set(y1[:s]) == set(y2[:s]))
                if ok:
                    factor = prod((-1)**(t%2) for t in perm)
                    assert factor * prod(sign(p) for p in (y1, y2, x1, x2)) == (-1)**m
                    hits += 1
            assert hits == 2**m * factorial(m) * factorial(s) * factorial(m-s)
            survive += hits
    print("orders tested", trials, "nonzero sign factors", survive)


@cache
def det3(c):
    (a,b,d),(e,f,g),(h,i,j) = c
    return a*(f*j-g*i) - b*(e*j-g*h) + d*(e*i-f*h)


def aronhold(sites):
    return prod(det3(t) for t in combinations(sites, 3))


def complementary(i, j, free):
    # q=3. Six determinants, distinct complementary subset pairs.
    slots = tuple(zip(i, j)) + tuple(zip(free[::2], free[1::2]))
    assert len(slots) == 3
    bits = ((0,1,2), (0,1,3), (0,1,4))
    return prod(det3(tuple(pair[int(k not in use)] for pair, use in zip(slots, bits)))
                for k in range(6))


def evaluate(m):
    # Sum the reduced expression, still allowing every independent order
    # within the two blocks, and all choices of the additional free sites.
    # The four marked sites carry the symmetric product of their four minors.
    assert m in (1, 2, 3, 5)
    q = 3
    s = min(m, q)
    extra = 2 * (q - (m - s if m > s else s))
    n = 4 + extra
    b = 2*m + n
    basis = ((1,0,0), (0,1,0), (0,0,1))
    z = (basis + basis)[:m]
    free = tuple((1, t, t*t) for t in range(1, n+1))
    total = 0
    for first in combinations(range(m), s):
        f = tuple(z[t] for t in first)
        g = tuple(z[t] for t in range(m) if t not in first)
        C = 1
        if g:
            C = sum(complementary(i, j, ()) for i in permutations(f) for j in permutations(f))
            assert C >= 0
            if not C:
                continue
        block = g or f
        for choice in combinations(range(n), 4):
            marked = aronhold(tuple(free[k] for k in choice))
            other = tuple(free[k] for k in range(n) if k not in choice)
            value = sum(complementary(i, j, rest) for i in permutations(block)
                        for j in permutations(block) for rest in permutations(other))
            total += C * marked * value
    # Orders of marked sites and choices of which paired member went to I.
    total *= factorial(4) * (-2)**m
    assert total != 0
    print("q=3, m, a, b =", m, b-q, b, "signed sum", total)


def thresholds():
    tested = 0
    for q in range(1, 50, 2):
        for a in range(1, 200, 2):
            if q != 1 and a < 4*q:
                continue
            b = a + q
            for m in range(1, a//2 + 1):
                if m <= q:
                    left = b - 2*q
                elif m % 2 == 0 or m >= 2*q:
                    left = b - 2*m
                else:
                    left = b - 4*q
                assert left >= q and not left % 2
                tested += 1
    print("marked site budgets", tested)


if __name__ == "__main__":
    sources()
    signed_pairs()
    for size in (1, 2, 3, 5):
        evaluate(size)
    thresholds()
