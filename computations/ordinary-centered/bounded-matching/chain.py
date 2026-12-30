"""A single wrong probe and a mixed input to the chain in Section 7."""
from itertools import permutations, product
from collections import Counter


def commutator(p, q, i, j):
    # [E_ij,P] on two positions, P the clean diagonal projection.
    result = Counter()
    for w in range(2):
        pair = [p, q]
        if pair[w] == j:
            pair[w] = i
            result[tuple(pair)] += int(p == q)-int(pair[0] == pair[1])
    return [s for s, coeff in result.items() if coeff]


for g in range(3, 13):
    checks = 0
    for a, b, c in permutations(range(g), 3):
        for i, j in product(range(g), repeat=2):
            if i == j:
                continue
            for x, y in commutator(a, b, i, j):
                assert x == y and x in (a, b)
                assert y != c
            checks += 1
        for place in range(3):
            for old in range(g):
                triple = [a, b, c]
                triple[place] = old
                assert len(set(triple)) > 1
    print("gap", g, "ordered chain shear tests", checks)


# The same-label pair with exactly two probe hits in dimension three.
for i, j in permutations(range(3), 2):
    for p, q in product(range(3), repeat=2):
        excess = [3*int(t == i or t == j)-2+int(t == p)+int(t == q)
                  for t in range(3)]
        if min(excess) >= 0:
            assert p == q == 3-i-j
print("two-hit input weights passed")
