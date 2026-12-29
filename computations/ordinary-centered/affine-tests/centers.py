"""Compare finite evaluations with matching, and verify the center reduction."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product


def extend(basis, row):
    row = {key: Fraction(value) for key, value in row.items() if value}
    while row:
        i = min(row)
        value = row[i]
        if i not in basis:
            basis[i] = {j: x/value for j, x in row.items()}
            return True
        for j, coeff in basis[i].items():
            v = row.get(j, 0)-coeff*value
            if v:
                row[j] = v
            else:
                row.pop(j, None)
    return False


def vectors(length, centers):
    # Three slots on span(1,x,x^2,y,y^2) in each column.
    # Ordinary quotient (x^length,y), centers (0,c).
    placements = set()
    for count in range(len(centers)+1):
        for used in combinations(centers, count):
            placements.update(permutations(tuple(used)+(0,)*(3-count)))
    rows = {}
    for placement in sorted(placements):
        labels = []
        for c in placement:
            labels.append([{0: 1, 3: c, 4: c*c}] if c else
                          [{i: 1} for i in range(length)])
        for a, b, d in product(*labels):
            row = {(i, j, k): a[i]*b[j]*d[k] for i, j, k in product(a, b, d)}
            extend(rows, row)
    return rows


def check_primes():
    cases = [(d, y) for d in (1, 2, 3) for p in (0, 1, 2)
             for y in combinations_with_replacement((1, 2), p)]
    spans = {case: vectors(*case) for case in cases}
    counts = Counter()
    for A, B in product(cases, repeat=2):
        # Kernel containment is reverse containment on dual row spans.
        observed = not any(extend(dict(spans[A]), row) for row in spans[B].values())
        predicted = B[0] <= A[0] and not (Counter(B[1])-Counter(A[1]))
        assert observed == predicted, (A, B)
        counts[observed] += 1
    print("ordered finite containment tests", sum(counts.values()), "passing", counts[True])


def restrict(z, p):
    z = list(z)
    chosen = []
    for _ in range(p+1):
        basis = {}
        remaining = []
        for v in z:
            if extend(basis, {0: 1, 1: v, 2: v**2}):
                chosen.append(v)
            else:
                remaining.append(v)
        z = remaining
    assert len(chosen) <= (p+1)*3
    return chosen


def passes(z, roots, y):
    return not (Counter(v for v in z if v not in roots)-Counter(y))


def check_bounds():
    count = smaller = 0
    for z in combinations_with_replacement(range(4), 11):
        for p in range(3):
            short = restrict(z, p)
            smaller += len(short) < len(z)
            for y in combinations_with_replacement(range(4), p):
                for roots in ((), (0,), (0, 1), (1, 3), (0, 2), range(4)):
                    assert passes(z, roots, y) == passes(short, roots, y)
                    count += 1
    print("center sublists shortened", smaller, "matching tests", count)


if __name__ == "__main__":
    check_primes()
    check_bounds()
