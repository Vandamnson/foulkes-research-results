"""Exact type-C Weyl extraction on all odd-adjacent supports of width at most 8."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb


@cache
def cubic_letters(rank):
    return tuple(tuple(t.count(i) for i in range(rank))
                 for t in combinations_with_replacement(range(rank), 3))


@cache
def cubic_weight(rank, degree, weight):
    """Newton recurrence for the weights of exterior^degree(Sym^3)."""
    if degree == 0:
        return int(not any(weight))
    numerator = 0
    for i in range(1, degree + 1):
        for letter in cubic_letters(rank):
            residual = tuple(a - i*b for a, b in zip(weight, letter))
            if min(residual) >= 0:
                numerator += (-1)**(i-1) * cubic_weight(
                    rank, degree-i, tuple(sorted(residual, reverse=True)))
    value, remainder = divmod(numerator, degree)
    assert remainder == 0 and value >= 0
    return value


def binomial(n, k):
    return comb(n, k) if 0 <= k <= n else 0


@cache
def two_column_weights(rank, k, j):
    """Dual Jacobi-Trudi for the shape (2^k,1^j)."""
    terms = []
    for exponent in product(range(3), repeat=rank):
        if sum(exponent) != 2*k+j:
            continue
        ones, twos = exponent.count(1), exponent.count(2)
        count = binomial(ones, k+j-twos) - binomial(ones, k+j+1-twos)
        if count:
            terms.append((exponent, count))
    return terms


@cache
def positive_weight(rank, weight):
    degree = sum(weight)
    if degree % 2:
        return 0
    result = 0
    for j in range(rank+1):
        k = degree//2 - 2*j
        if 0 <= k <= rank-j:
            for exponent, count in two_column_weights(rank, k, j):
                residual = tuple(v - w for v, w in zip(weight, exponent))
                if min(residual) >= 0:
                    result += count*cubic_weight(rank, j, tuple(sorted(residual, reverse=True)))
    return result


def signed_coordinates(rank, strict):
    return tuple(sorted((i if i in strict else -i for i in range(1, rank+1)), reverse=True))


def type_c_target(rank, strict):
    beta = signed_coordinates(rank, strict)
    coefficients = Counter()

    def visit(i, used, sign, weight):
        if i == rank:
            coefficients[tuple(sorted(weight, reverse=True))] += sign
            return
        for j in range(1, rank+1):
            if used & (1 << j):
                continue
            sorting_sign = (-1)**((used >> (j+1)).bit_count())
            for entry in (-j, j):
                if entry <= beta[i]:
                    visit(i+1, used | (1 << j), sign*sorting_sign*(-1 if entry > 0 else 1),
                          weight + [beta[i]-entry])

    visit(0, 0, 1, [])
    return sum(sign*positive_weight(rank, weight)
               for weight, sign in coefficients.items() if sign)


def direct_target(rank, strict):
    """Independent ordinary GL Weyl numerator applied directly to the exterior cube."""
    a = sum(strict)
    rho = tuple(x+i+1 for i, x in enumerate(signed_coordinates(rank, strict)))
    shape = (a+3,) + rho
    result = 0
    for perm in permutations(range(rank+1)):
        weight = tuple(x+perm[i]-i for i, x in enumerate(shape))
        if min(weight) >= 0:
            inversions = sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])
            result += (-1)**inversions * cubic_weight(rank+1, a+1, tuple(sorted(weight, reverse=True)))
    return result


if __name__ == "__main__":
    checked = 0
    for rank in range(2, 8):
        values = []
        for length in range(rank):
            for parts in combinations(range(1, rank), length):
                strict = parts + (rank,)
                a = sum(strict)
                if a % 2 or a <= rank:
                    continue
                value = type_c_target(rank, strict)
                assert value >= 1, (strict, value)
                if rank <= 4:
                    assert value == direct_target(rank, strict)
                values.append(value)
        if values:
            print(f"width {rank+1}, {len(values)} shapes, multiplicities {min(values)}..{max(values)}")
        checked += len(values)
    assert checked == 60
