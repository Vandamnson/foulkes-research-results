"""Compare paired blocks with their sum of squares using explicit determinants."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod


def schedules(m):
    # Polarize a product of rank-two squared brackets over all slots.
    if m == 2:
        return [((0, 1),) * 2]
    return [((0, j),) * 2 + (tuple(k for k in (1, 2, 3) if k != j),) * 2
            for j in (1, 2, 3)]


def expand(m, labeled):
    # A column is x+u*z1+v*z2 with u^2=v^2=0. Encode marks as bits.
    total = Counter()
    width = m if labeled else 3
    for brackets in schedules(m):
        terms = {(0, 0, (0,) * width): 1}
        for i, j in brackets:
            updated = Counter()
            for h, a, b in permutations(range(3)):
                sign = (-1)**((h > a) + (h > b) + (a > b))
                u = ((1 << (2 * i + a - 1)) if a else 0)
                u |= ((1 << (2 * j + b - 1)) if b else 0)
                for k in (range(m) if labeled else [h]):
                    v = (1 << (2 * k + h - 1)) if labeled and h else 0
                    for (s, t, multi), c in terms.items():
                        if (s & u) or (t & v):
                            continue
                        q = list(multi)
                        q[k] += 1
                        updated[s | u, t | v, tuple(q)] += sign * c
            terms = {key: c for key, c in updated.items() if c}
        total.update(terms)
    return total


for m in (2, 4):
    full = (1 << (2 * m)) - 1
    first = expand(m, False)
    combined = expand(m, True)
    direct = Counter()
    for (s, t, b), coeff in combined.items():
        direct[b] += coeff * combined[full ^ t, full ^ s, b]
    count = 0
    for b in product(range(m + 1), repeat=m):
        if sum(b) != m:
            continue
        weighted = defaultdict(Fraction)
        for (mask, _, k), coeff in first.items():
            missing = full ^ mask
            gaps = [b[i] - ((missing >> (2 * i)) & 3).bit_count() for i in range(m)]
            if min(gaps) < 0:
                continue
            weighted[k] += Fraction(coeff * prod(map(factorial, k)), prod(map(factorial, gaps)))
        squares = sum(t**2 for t in weighted.values())
        assert squares == direct[b] > 0
        count += 1
    print("rank 2, order", 2 * m, "positive agreements", count,
          "minimum", min(direct.values()), "maximum", max(direct.values()))
