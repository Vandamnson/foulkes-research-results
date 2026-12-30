"""Direct weight counts and the Weyl denominator in four letters."""
from collections import Counter
from itertools import permutations

shape = (8, 8, 8, 6)
rank = len(shape)
delta = tuple(reversed(range(rank)))
limit = tuple(x+i for x, i in zip(shape, delta))


def compositions(size, r):
    if r == 1:
        yield size,
    else:
        for k in range(size+1):
            for rest in compositions(size-k, r-1):
                yield (k,)+rest


def multiplicity(n, c):
    # Multisets of n monomials of degree c. Increasing j allows repeats.
    table = [Counter() for _ in range(n+1)]
    table[0][(0,)*rank] = 1
    for w in compositions(c, rank):
        for j in range(1, n+1):
            out = table[j]
            for v, m in table[j-1].items():
                z = tuple(a+b for a, b in zip(v, w))
                if all(x <= y for x, y in zip(z, limit)):
                    out[z] += m
    contributions = [0, 0]
    for p in permutations(range(rank)):
        inversions = sum(p[i] > p[j] for j in range(rank) for i in range(j))
        w = tuple(x-delta[i] for x, i in zip(limit, p))
        contributions[inversions % 2] += table[n][w]
    pos, neg = contributions
    print(n, c, shape, pos, "-", neg, "=", pos-neg)
    return pos-neg


if __name__ == "__main__":
    assert multiplicity(5, 6) == multiplicity(6, 5) == 1
