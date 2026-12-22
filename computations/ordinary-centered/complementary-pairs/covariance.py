"""Exact two-letter marginals on chains with both kinds of strip."""
from functools import cache
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"paired-alphabets"))
from strips import horizontal, parts, transpose
assert __debug__


@cache
def down(p, odd):
    if odd:
        return tuple(transpose(u) for u in horizontal(transpose(p)))
    return tuple(horizontal(p))


@cache
def mass(p, letters):
    if not letters:
        return int(not p)
    odd, val = letters[-1]
    return sum(val**(sum(p)-sum(z))*mass(z, letters[:-1]) for z in down(p, odd))


def moments(p, letters, i, j):
    # Bring the two selected letters to the last two positions.
    other = tuple(a for k, a in enumerate(letters) if k not in (i, j))
    (a, x), (b, y) = letters[i], letters[j]
    total = left = right = both = 0
    for z in down(p, a):
        u = sum(p)-sum(z)
        for w in down(z, b):
            v = sum(z)-sum(w)
            value = x**u*y**v*mass(w, other)
            total += value
            left += u*value
            right += v*value
            both += u*v*value
    assert total == mass(p, letters)
    assert total*both <= left*right
    return total*both < left*right


if __name__ == "__main__":
    for shape in ["00000", "01010", "11011", "11111"]:
        values = (3, 2, 7, 4, 3)
        letters = tuple((int(k), v) for k, v in zip(shape, values))
        count = strict = 0
        for n in range(10):
            for p in parts(n):
                if mass(p, letters):
                    for i, j in combinations(range(len(letters)), 2):
                        strict += moments(p, letters, i, j)
                        count += 1
        print("odd positions", shape, "tests", count, "strict", strict)
    # Infinite principal specialization. Bound the mass of exactly k
    # copies by ignoring the deleted level in the remaining alphabet.
    from strips import strips
    count = 0
    for q in (Q(1, 3), Q(8, 9), Q(24, 25)):
        for n in range(10):
            for p in parts(n):
                H = strips(p, q, False)
                assert sum(q**(-k)*v for k, v in enumerate(H)) == q**(-n)
                # Put level zero last. The other levels have weights q*A.
                probs = [v*q**(n-k) for k, v in enumerate(H)]
                assert sum(probs) == 1
                for k, val in enumerate(probs):
                    assert val <= H[k]
                    count += 1
    print("geometric alphabet coefficients", count)
