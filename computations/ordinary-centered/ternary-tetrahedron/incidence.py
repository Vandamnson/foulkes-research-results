"""Expand the four determinants over the integers and restrict to cubic tensors."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, prod

triples = list(combinations(range(4), 3))
perms = list(permutations(range(3)))


def parity(row):
    return (-1)**sum(row[i] > row[j] for i, j in combinations(range(3), 2))


def expansion():
    coefficients = Counter()
    diagonal = Counter()
    for rows in product(perms, repeat=4):
        exponent = [[0]*3 for _ in range(4)]
        sign = 1
        for row, face in zip(rows, triples, strict=True):
            sign *= parity(row)
            for i, j in zip(face, row, strict=True):
                exponent[i][j] += 1
        if all(row == [1, 1, 1] for row in exponent):
            diagonal[sign] += 1
        coefficients[tuple(map(tuple, exponent))] += sign
    assert diagonal == Counter({1: 24})
    print('expansion terms', len(perms)**4)
    print('all exponents one, positive and negative', diagonal[1], diagonal[-1])
    return {key: v for key, v in coefficients.items() if v}


def multinomial(alpha):
    return factorial(sum(alpha)) // prod(factorial(n) for n in alpha)


def restriction(coefficients):
    answer = Counter()
    for key, v in coefficients.items():
        if not all(row[0] == 1 for row in key):
            continue
        powers = tuple(sum(row[2] == j for row in key) for j in range(3))
        answer[powers] += Fraction(v, prod(multinomial(alpha) for alpha in key))
    answer = {k: v for k, v in answer.items() if v}
    assert answer == {(2, 0, 2): Fraction(16, 54),
                      (1, 2, 1): Fraction(-8, 54),
                      (0, 4, 0): Fraction(1, 54)}
    print('diagonal restriction to y(Ax^2 + Bxz + Cz^2)')
    for powers, c in sorted(answer.items()):
        print(' ', powers, str(c))


if __name__ == '__main__':
    expansion_table = expansion()
    print('distinct nonzero monomials', len(expansion_table))
    for p in permutations(range(4)):
        assert {tuple(key[i] for i in p): v for key, v in expansion_table.items()} == expansion_table
    print('all 24 permutations of the arguments verified')
    restriction(expansion_table)
