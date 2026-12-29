"""Section 9. Multi-receiver cofactor selection on Vandermonde columns."""
from itertools import combinations, permutations, product
from math import prod


def sign(xs):
    return (-1)**sum(x > y for i, x in enumerate(xs) for y in xs[i+1:])


def determinant(columns):
    # Fraction-free elimination with columns evaluated at distinct integers.
    n = len(columns)
    a = [[(x+1)**i for x in columns] for i in range(n)]
    s = 1
    previous = 1
    for k in range(n-1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            s = -s
        for i in range(k+1, n):
            for j in range(k+1, n):
                num = a[i][j]*a[k][k] - a[i][k]*a[k][j]
                assert num % previous == 0
                a[i][j] = num // previous
        previous = a[k][k]
    return s*a[-1][-1]


def test(g, p, d, h):
    # Use a common special basis of p columns, d new columns per pair,
    # and both repeated and distinct targets across colors.
    basis = tuple(range(p))
    internal = tuple(range(p, p+4))
    choices = list(combinations(internal, h))
    target = tuple(choices[(i//2) % len(choices)] for i in range(g))
    outside = p+4
    a = outside+g*h*d+1
    ordinary = tuple(range(a))
    direct = []
    desired = 1
    for i in range(g):
        rows = []
        for j in target[i]:
            omitted = basis+tuple(range(outside, outside+d))
            outside += d
            other = tuple(x for x in ordinary if x not in omitted and x != j)
            reference = tuple(sorted(other+(j,)))
            orientation = sign(omitted+reference) * sign((j,)+other)
            row = {x: orientation*determinant((x,)+other) for x in internal}
            old = sign(omitted+reference)*prod(y-x for x, y in combinations(reference, 2))
            assert old != 0 and row[j] == old
            desired *= old
            rows.append(row)
        # Coefficient of the product of the independent cofactor variables.
        direct.append({mask: sum(prod(row[x] for row, x in zip(rows, perm))
                                 for perm in permutations(mask))
                       for mask in choices})
    values = [(mask, prod(direct[i][mask[i]] for i in range(g)))
              for mask in product(choices, repeat=g)]
    assert [(mask, value) for mask, value in values if value] == [(target, desired)]
    return len(values)


if __name__ == "__main__":
    print("gap instances candidate_patterns")
    for g in range(1, 5):
        sizes = [test(g, p, d, h) for p, d, h in product(range(3), range(3), range(3))
                 if p+d > 0]
        print(g, len(sizes), sum(sizes))
