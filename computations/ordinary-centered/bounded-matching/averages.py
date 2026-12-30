"""The neighbor symmetrizations in Section 6.3, over the integers."""
from collections import Counter
from math import comb
from itertools import combinations
from budgets import prime_order


def rows(g):
    # Each orbit contains comb(2g,g+t)^2 basis symbols. Normalize orbit
    # sums by their sizes. Coefficients then count subsets in a single row.
    return [[comb(h, t)*comb(2*g-h, g-t) for t in range(g+1)]
            for h in range(g+1)]


def eliminate(A):
    n = len(A)
    unit = []
    for h in range(n):
        row = A[h].copy()
        assert row[h] > 0 and all(x == 0 for x in row[h+1:])
        for i, prev in enumerate(unit):
            row = [prev[i]*x-row[i]*y for x, y in zip(row, prev)]
            if row[i] == 0:
                # A previous elimination may give a common scaling.
                # Use exact integer arithmetic, and only remove common gcd.
                from math import gcd
                d = gcd(*row)
                row = [x//d for x in row]
        assert row[h] > 0 and all(x == 0 for x in row[:h])
        unit.append(row)
    assert unit[-1] == [0]*(n-1)+[1]


for g in range(3, 10):
    A = rows(g)
    I = set(range(2*g))
    for h in range(g+1):
        E = set(range(g))
        D = list(range(g, g+h))+list(range(2*g, 4*g-h))
        orbit = Counter(len((E | set(J)) & I)-g for J in combinations(D, g))
        assert [orbit[t] for t in range(g+1)] == A[h]
    eliminate(A)
    print("g", g, "direct subset counts and elimination passed")

for g in range(3, 51):
    A = rows(g)
    assert all(sum(row) == comb(2*g, g) for row in A)
    eliminate(A)
for g in range(3, 2001):
    p = prime_order(3*g)+1
    assert comb(2*g, g) % p != 0
print("eliminations through gap 50, nonzero prime reductions through gap 2000")
