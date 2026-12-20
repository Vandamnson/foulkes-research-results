"""Proof by integer evaluation of the forest obstruction and its repair."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from math import prod, factorial
from probe import ordered_rows, partitions, apply, interval, rank

assert __debug__
a, b = 3, 5
w = (7, 4, 4)
S3 = list(permutations(range(a)))


def determinant():
    base = ((1, 0, 0),)*a
    data = Counter({base: 1})
    for _ in range(4):
        new = Counter()
        for rows, coeff in data.items():
            for pi in S3:
                odd = sum(pi[i] > pi[j] for i, j in combinations(range(a), 2)) % 2
                key = tuple(tuple(c + (j == pi[i]) for j, c in enumerate(row))
                            for i, row in enumerate(rows))
                new[key] += (-1)**odd*coeff
        data = new
    return {r: val for r, val in data.items()
            if r == tuple(sorted(r, reverse=True)) and val}


def canonical(mat):
    def normalized(order):
        return tuple(zip(*sorted(zip(*(mat[i] for i in order)), reverse=True)))
    return max(map(normalized, S3))


def matrices():
    for cols in combinations_with_replacement(ordered_rows(a, (a,)*a), b):
        if tuple(map(sum, zip(*cols))) != (b,)*a:
            continue
        M = tuple(zip(*reversed(cols)))
        if canonical(M) == M:
            yield M


def edges(mat):
    return sum(x > 0 for row in mat for x in row)


def test(mat, source, polynomial):
    cols = [apply(x, mat) for x in source]
    result = Counter()
    for x, col in zip(source, cols):
        for y, coeff in col.items():
            result[y] += polynomial.get(x, 0)*coeff
    return {y: t for y, t in result.items() if t}, cols


def main():
    u = determinant()
    X = list(partitions(b, w))
    assert set(u) <= set(X)
    p = interval(a, b)
    assert [m for m in matrices() if edges(m) == 7] == [canonical(p)]
    zero, columns = test(p, X, u)
    assert u and not zero
    assert rank(columns, 1000003) == len(X)-1
    print("nonzero source orbit coefficients", len(u))
    print("all image coefficients zero over Z, nullity one at", w)
    print("forest", p)
    tall = list(partitions(b, (b,)*a))
    print("universal weight dimensions", len(tall), len(list(partitions(a, (b,)*a))))
    full = rank([apply(x, p) for x in tall], 1000003)
    print("forest rank modulo 1000003", full)
    assert full == 39
    target = ((3, 0, 0),) + ((1, 1, 1),)*4
    witness = 0
    ranks = []
    combined = [Counter() for x in tall]
    for M in sorted(matrices(), key=edges):
        if edges(M) > 9:
            break
        permutations_of_M = {tuple(tuple(row[i] for i in order) for row in perm)
                             for order in permutations(range(5))
                             for perm in permutations(M)}
        period = len(permutations_of_M)
        leading = prod(factorial(x-1) for row in M for x in row if x)
        image, _ = test(M, X, u)
        if edges(M) <= 8:
            assert not image
        value = image.get(target, 0)
        block = [apply(x, M) for x in tall]
        rk = rank(block, 1000003)
        ranks.append(rk)
        if edges(M) == 9:
            witness += period*leading*value
            for c, v in zip(combined, block):
                c.update({y: period*leading*w for y, w in v.items()})
        print(edges(M), "/".join("".join(map(str, r)) for r in M),
              "orbit", period, "cycle factor", leading, "value", value, "rank", rk)
    assert witness == 480*3456
    assert ranks == [39, 32, 40, 40, 39, 39]
    print("two-cycle weighted sum on witness", witness)
    total = rank([x+y for x, y in zip([apply(v, p) for v in tall], combined)], 1000003)
    print("forest plus weighted two-cycle rank", total)
    assert total == 40


if __name__ == "__main__":
    main()
