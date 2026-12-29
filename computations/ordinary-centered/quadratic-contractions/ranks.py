"""Finite monomial tests for the minimum and nonsingular contraction lemma."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product


@cache
def compositions(n, k):
    if k == 1:
        return ((n,),)
    return tuple((v,)+tail for v in range(n+1) for tail in compositions(n-v, k-1))


@cache
def symmetric_det(m, edges):
    """Coefficient dictionary for the determinant with independent entries."""
    polynomial = Counter()
    for p in permutations(range(m)):
        term = tuple(sorted((min(i, j), max(i, j)) for i, j in enumerate(p)))
        if not all(e in edges for e in term):
            continue
        sign = (-1)**sum(p[i] > p[j] for i, j in combinations(range(m), 2))
        polynomial[term] += sign
    return any(polynomial.values())


def test_lists(m, n):
    checked = 0
    patterns = set()
    no_diagonal = 0
    # A variable is a row and a list entry is a column.
    # The exponent of each variable sums to n across n normalized forms.
    for rows in product(compositions(n, n), repeat=m):
        edges = frozenset((i, j) for i in range(m) for j in range(i, m)
                          if (max(rows[i]) >= 2 if i == j else
                              any(x*y for x, y in zip(rows[i], rows[j]))))
        if edges not in patterns:
            assert symmetric_det(m, edges)
            patterns.add(edges)
        no_diagonal += all(i != j for i, j in edges)
        checked += 1
    return checked, len(patterns), no_diagonal


if __name__ == '__main__':
    print('dimension  entries  lists  supports  lists without diagonal terms')
    for m, max_n in ((2, 5), (3, 4), (4, 3), (5, 3), (6, 2)):
        for n in range(1, max_n+1):
            print(m, n, *test_lists(m, n))
    # In dimension one, exponent exactly one has no quadratic contraction.
    assert not symmetric_det(1, frozenset())
    print('one-dimensional exception confirmed')
