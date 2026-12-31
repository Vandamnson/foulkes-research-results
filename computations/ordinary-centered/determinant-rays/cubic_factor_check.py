"""Exact finite checks for the cubic formula in Asymptotic.md.

The finite tests check arithmetic and vanishing.
"""
from collections import Counter
from itertools import permutations
from math import comb
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"weight-faces"))
from direct import schur


def character(shape, at):
    """Jacobi-Trudi at eigenvalues 111, 1ww², or 11(-1)."""
    def h(j):
        if j < 0:
            return 0
        if at == 'identity':
            return comb(j+2, 2)
        if at == 'cycle':
            return int(j % 3 == 0)
        assert at == 'transposition'
        return j // 2 + 1
    result = 0
    for perm in permutations(range(3)):
        mul = (-1)**sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))
        for i in range(3):
            mul *= h(shape[i] - i + perm[i])
        result += mul
    return result


def factor(shape, p):
    num = (character(shape, 'identity') + 8 * character(shape, 'cycle')
           + 9 * (-1)**p * character(shape, 'transposition'))
    assert num >= 0 and num % 18 == 0
    return num // 18


def partitions(t):
    for k in range(t // 3 + 1):
        for j in range(k, (t-k) // 2 + 1):
            yield t - k - j, j, k


def check():
    counts = Counter()
    for b in range(3, 7):
        for shape in partitions(3*b):
            counts['shapes'] += 1
            for p in (0, 1):
                d = factor(shape, p)
                S = schur(3, 3, b+p).get(tuple(i+p for i in shape), 0)
                assert d >= S
                counts['parities'] += 1
                counts['zero factors'] += d == 0
                for c in range(p, 12, 2):
                    lam = tuple(i+c for i in shape)
                    assert factor(lam, 0) == d
                    assert schur(3, 3, b+c).get(lam, 0) == S
                    T = schur(3, b+c, 3).get(lam, 0)
                    if d == 0:
                        assert T == 0
                        counts['forced vanishings'] += 1
                    if d > 0 and T == 0:
                        counts['positive factor but zero target'] += 1
                    counts['shifts'] += 1
    print('Exact checks for ternary cubics', dict(sorted(counts.items())))


if __name__ == '__main__':
    check()
