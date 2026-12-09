"""Compare three independent formulas for the gap at (ab-r-2,r,2)."""
from collections import Counter
from itertools import combinations, permutations


def weights(inner, outer):
    tables = [Counter() for _ in range(outer + 1)]
    tables[0][0, 0] = 1
    for z in range(3):
        for y in range(inner - z + 1):
            for degree in range(1, outer + 1):
                for (i, j), count in tables[degree - 1].items():
                    if j + z <= 2:
                        tables[degree][i+y, j+z] += count
    return tables[-1]


def multiplicity(table, r):
    total = 0
    for p in permutations(range(3)):
        inversions = sum(p[i] > p[j] for i, j in combinations(range(3), 2))
        total += (-1)**inversions * table[r + p[1] - 1, p[2]]
    return total


def fake_degree(shape, limit):
    """Stanley's q-hook formula, truncated at the last coefficient needed."""
    coeff = [1] + [0] * limit
    for row, length in enumerate(shape):
        for column in range(length):
            hook = length - column + sum(n > column for n in shape[row+1:])
            for i in range(hook, limit+1):
                coeff[i] += coeff[i-hook]
    for factor in range(1, sum(shape)+1):
        for i in range(limit, factor-1, -1):
            coeff[i] -= coeff[i-factor]
    shift = sum(row * length for row, length in enumerate(shape))
    return [0] * shift + coeff


def edge_counts(a, b):
    # Allow 0,...,b-a-1 ones. Every other allowed part is unrestricted.
    coeff = [int(i < b-a) for i in range(b-1)]
    for part in range(2, a+1):
        if part != a-1:
            for i in range(part, len(coeff)):
                coeff[i] += coeff[i-part]
    return coeff


if __name__ == '__main__':
    full = edge = 0
    for a in range(2, 16):
        for b in range(a+1, 17):
            source, target = weights(b, a), weights(a, b)
            last = (a*b-2)//2
            f = fake_degree((b-2, a-1, 1), last+1)
            positive = edge_counts(a, b)
            for r in range(2, last+1):
                gap = multiplicity(target, r) - multiplicity(source, r)
                assert gap == f[r+1] - f[r], (a,b,r)
                full += 1
                if a >= 3 and r <= a+b-2:
                    assert gap == (positive[r-a] if r >= a else 0), (a,b,r)
                    edge += 1
    print(full, "direct GL3 gaps agree with the major-index formula.")
    print(edge, "direct gaps also agree with the nonnegative partition count.")
