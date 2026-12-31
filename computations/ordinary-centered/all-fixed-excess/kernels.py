"""Exact finite checks of the projected kernels and of the homogeneous cochains.

Only Python 3.10+ standard library modules are used. Columns are symmetric or
alternating products of site monomials, with optional exterior cochain letters.
The generator for a given group is (number, floor, cap, alternating).
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd


def partitions(n, r, bound=None):
    if not r:
        if n == 0:
            yield ()
        return
    if bound is None:
        bound = n
    for first in range(min(n, bound), (n - 1) // r, -1):
        for tail in partitions(n - first, r - 1, first):
            yield (first,) + tail


@lru_cache(None)
def sites(weight, minimum, maximum):
    return tuple(x for x in product(*(range(w + 1) for w in weight))
                 if minimum <= sum(x) <= maximum)


def grouped_basis(groups, weight, lower=None):
    if not groups:
        if not any(weight):
            yield ()
        return
    (n, floor, cap, odd), *rest = groups
    if not n:
        yield from grouped_basis(rest, weight)
        return
    after = ((n - 1, floor, cap, odd), *rest)
    lo = max(floor, sum(weight) - sum(b * c for b, _, c, _ in after))
    hi = min(cap, sum(weight) - sum(b * f for b, f, _, _ in after))
    for item in sites(weight, lo, hi):
        if lower is not None and (item < lower or (odd and item == lower)):
            continue
        rem = tuple(x - d for x, d in zip(weight, item))
        for tail in grouped_basis(after, rem, item):
            yield (item,) + tail


def vectors(groups, weight, i):
    for wedge in combinations(range(len(weight)), i):
        coeff = tuple(w - int(j in wedge) for j, w in enumerate(weight))
        if min(coeff) >= 0:
            for entries in grouped_basis(groups, coeff):
                yield entries, wedge


def canonical(entries, i, change, start, end, odd):
    current = list(entries)
    current[i] = change
    sign = 1
    while i > start and current[i - 1] > current[i]:
        current[i], current[i - 1] = current[i - 1], current[i]
        i -= 1
        if odd:
            sign *= -1
    while i + 1 < end and current[i + 1] < current[i]:
        current[i], current[i + 1] = current[i + 1], current[i]
        i += 1
        if odd:
            sign *= -1
    if odd and ((i > start and current[i - 1] == change)
                or (i + 1 < end and current[i + 1] == change)):
        sign = 0
    return tuple(current), sign


def column(groups, monomial, closed):
    """All simple raisings, plus the cochain differential when closed."""
    entries, wedge = monomial
    result = Counter()
    for pos, j in enumerate(wedge):
        if j and j - 1 not in wedge:
            changed = wedge[:pos] + (j - 1,) + wedge[pos + 1:]
            result[j, entries, changed] += 1
    start = 0
    for n, floor, cap, odd in groups:
        end = start + n
        for i in range(start, end):
            item = entries[i]
            for j, x in enumerate(item):
                if not x:
                    continue
                changed = list(item)
                changed[j] -= 1
                if closed and j not in wedge and sum(item) > floor:
                    new, sign = canonical(entries, i, tuple(changed), start, end, odd)
                    if sign:
                        new_wedge = tuple(sorted(wedge + (j,)))
                        sign *= (-1) ** new_wedge.index(j)
                        result[0, new, new_wedge] += sign * x
                if j:
                    changed[j - 1] += 1
                    new, sign = canonical(entries, i, tuple(changed), start, end, odd)
                    if sign:
                        result[j, new, wedge] += sign * x
        start = end
    return result


def exact_rank(rows):
    """Rational Gaussian elimination using integer rows and gcd reduction."""
    pivots = {}
    for row in sorted(rows, key=len):
        while row:
            pivot = min(row)
            if pivot not in pivots:
                pivots[pivot] = row
                break
            old = pivots[pivot]
            a, b = row[pivot], old[pivot]
            g = gcd(a, b)
            a //= g
            b //= g
            if b != 1:
                row = {j: b * z for j, z in row.items()}
            for j, z in old.items():
                diff = row.get(j, 0) - a * z
                if diff:
                    row[j] = diff
                else:
                    row.pop(j, None)
            if row and len(row) > 2:
                g = gcd(*row.values())
                if g > 1:
                    row = {j: z // g for j, z in row.items()}
    return len(pivots)


@lru_cache(None)
def dimension(groups, weight, i=0, closed=True, killed=0):
    if i < 0:
        return 0
    rows = {}
    count = 0
    for v in vectors(groups, weight, i):
        if killed and all(sum(x) >= killed for x in v[0]):
            continue
        for y, c in column(groups, v, closed).items():
            if c:
                rows.setdefault(y, {})[count] = c
        count += 1
    return count - exact_rank(rows.values())


def kernels(n, s, c, odd, eta):
    full = ((n, 0, c, odd),)
    projected = ((n, s, c, odd),)
    low = dimension(projected, eta)
    image = dimension(full, eta) - dimension(full, eta, killed=s)
    assert 0 <= image <= low
    return low, image


def cohomology(groups, eta, i):
    # Highest vectors are an exact multiplicity functor here.
    closed = dimension(groups, eta, i)
    previous = dimension(groups, eta, i - 1, closed=False)
    old_closed = dimension(groups, eta, i - 1)
    return closed - previous + old_closed


def inversions(arr):
    return sum(a > b for i, a in enumerate(arr) for b in arr[i + 1:])


@lru_cache(None)
def weight_size(groups, weight):
    return sum(1 for _ in grouped_basis(groups, weight))


def schur(groups, gamma):
    """Independently recover the coefficient by the Weyl alternant."""
    if min(gamma, default=0) < 0 or tuple(sorted(gamma, reverse=True)) != gamma:
        return 0
    total = 0
    for perm in permutations(range(len(gamma))):
        weight = tuple(x + perm[j] - j for j, x in enumerate(gamma))
        if min(weight) >= 0:
            total += (-1) ** inversions(perm) * weight_size(groups, weight)
    return total


def harmonic(n, s, c, odd, j, eta, i):
    d = (s - 1) * j + c * (n - j) - sum(eta) + i
    gamma = tuple(x - 1 for x in eta[:i]) + (d,) + eta[i:]
    full = ((j, s - 1, s - 1, not odd), (n - j, c, c, odd))
    return schur(full, gamma), d


def homogeneous_tests():
    # Compare actual cochain ranks with Lifting (4) on restriction of every
    # homogeneous representation. Some terms have a positive inserted part.
    counts = Counter()
    for rank, s, c, n, top in [
            (2, 2, 3, 3, 8), (2, 3, 4, 3, 10), (2, 3, 5, 4, 12),
            (3, 2, 3, 3, 8), (3, 3, 4, 3, 9)]:
        for odd, j in product((False, True), range(1, min(n, rank) + 1)):
            groups = ((j, 0, s - 1, not odd), (n - j, 0, c, odd))
            for i in range(j, min(rank, j + 1) + 1):
                for total in range(i, top + 1):
                    for eta in partitions(total, rank):
                        expect, d = harmonic(n, s, c, odd, j, eta, i)
                        actual = cohomology(groups, eta, i)
                        assert actual == expect, (groups, eta, i, d, expect, actual)
                        counts["all"] += 1
                        if actual:
                            counts["positive"] += 1
                            if d:
                                counts["d>0"] += 1
                                counts["i=j,d>0"] += int(i == j)
                                counts["i=j+1,d>0"] += int(i == j + 1)
    print("Homogeneous cochains", dict(sorted(counts.items())), flush=True)


def quotient_tests():
    counts = Counter()
    for rank, s, c, n in [
            (2, 1, 3, 3), (2, 2, 3, 3), (2, 2, 4, 3),
            (2, 3, 5, 3), (3, 1, 3, 3), (3, 2, 3, 3),
            (3, 2, 4, 3), (3, 3, 4, 3), (3, 2, 3, 4)]:
        for total, odd in product(range(n * s, n * c + 1), (False, True)):
            for eta in partitions(total, rank):
                L, J = kernels(n, s, c, odd, eta)
                parts = [harmonic(n, s, c, odd, j, eta, j)
                         for j in range(1, min(rank, n) + 1)]
                bound = sum(x for x, _ in parts)
                assert L - J <= bound, (rank, s, c, n, odd, eta, L, J, parts)
                counts["all"] += 1
                if L > J:
                    counts["positive"] += 1
                    if all(not x or d > 0 for x, d in parts):
                        counts["only d>0"] += 1
                    if all(not x or d == 0 for x, d in parts):
                        counts["only d=0"] += 1
                if bound and L - J < bound:
                    counts["strict"] += 1
    print("Quotient upper bound", dict(sorted(counts.items())), flush=True)


def extra_site_tests():
    counts = Counter()
    # The tuple is (k, s, d, C). cap = C-1. Test every exact length k
    # partition at size s*k+d in the specified cases and both parities.
    cases = [
        (1, 2, 5, 8), (2, 1, 3, 5), (2, 2, 5, 8),
        (2, 2, 6, 10), (2, 3, 7, 11), (2, 4, 9, 14),
        (3, 1, 3, 5), (3, 1, 4, 6), (3, 2, 5, 8),
        (3, 2, 6, 9), (3, 2, 7, 10), (4, 1, 3, 5)]
    exceptions = set()
    for k, s, d, C in cases:
        assert 2 * s + 1 <= d <= C - s - 1
        for eta in partitions(s * k + d, k):
            if eta[-1] == 0:
                continue
            for odd in (False, True):
                L, J = kernels(k + 1, s, C - 1, odd, eta)
                rho = tuple(x - 1 for x in eta)
                product_char = ((k, s - 1, s - 1, not odd), (1, d, d, False))
                lower = schur(product_char, rho)
                if k < max(s + 1, 3):
                    if J < lower:
                        exceptions.add((k, s, d, C, eta, odd, L, J, lower))
                    continue
                assert L == J >= lower, (k, s, d, C, eta, odd, L, J, lower)
                counts["all"] += 1
                counts["positive lower"] += int(lower > 0)
                counts["strict positive"] += int(J > lower > 0)
                counts["equality positive"] += int(J == lower > 0)
                counts["J < L"] += int(J < L)
    assert exceptions == {
        (1, 2, 5, 8, (7,), False, 0, 0, 1),
        (2, 2, 5, 8, (8, 1), True, 1, 0, 1),
        (2, 3, 7, 11, (10, 3), True, 1, 1, 2),
        (2, 4, 9, 14, (14, 3), True, 2, 1, 2),
        (2, 4, 9, 14, (12, 5), True, 1, 1, 2)}
    print("Smaller ranks, exceptions to factor one", len(exceptions), flush=True)
    print("One extra site", dict(sorted(counts.items())), flush=True)


if __name__ == "__main__":
    homogeneous_tests()
    quotient_tests()
    extra_site_tests()
