"""Verify hook-tail gap formulas by independent multiset weights and Weyl alternation."""

from itertools import permutations, product
from math import comb


def formula_coefficients(a, b, j, cutoff):
    """Return coefficients through q^cutoff of the derived binary character."""
    if j >= a:
        return [0] * (cutoff + 1)
    shift = a + comb(j, 2)
    if shift > cutoff:
        return [0] * (cutoff + 1)
    degree = cutoff - shift
    values = [1] + [0] * degree
    denominator = [1, a, b, *range(1, a-j), *range(1, b-j), *range(1, j)]
    numerator = [b-a, *range(1, a+b-j)]
    for step in denominator:
        for n in range(step, degree + 1):
            values[n] += values[n-step]
    for step in numerator:
        for n in range(degree, step - 1, -1):
            values[n] -= values[n-step]
    return [0] * shift + values


def ordinary_multiplicities(outer_degree, inner_degree, shapes):
    dimension = len(shapes[0])
    caps = [max(shape[i] for shape in shapes) + dimension - 1 - i
            for i in range(1, dimension)]
    layers = [{} for _ in range(outer_degree + 1)]
    layers[0][(0,) * (dimension - 1)] = 1
    for increment in product(*(range(min(cap, inner_degree) + 1) for cap in caps)):
        if sum(increment) > inner_degree:
            continue
        for count in range(1, outer_degree + 1):
            for previous, multiplicity in layers[count - 1].items():
                weight = tuple(x + y for x, y in zip(previous, increment))
                if all(x <= cap for x, cap in zip(weight, caps)):
                    layers[count][weight] = layers[count].get(weight, 0) + multiplicity

    signed_shifts = []
    for perm in permutations(range(dimension)):
        sign = (-1) ** sum(x > y for k, x in enumerate(perm) for y in perm[k + 1:])
        signed_shifts.append((sign, tuple(x-i for i, x in enumerate(perm))))
    result = []
    for shape in shapes:
        value = 0
        for sign, shift in signed_shifts:
            weight = tuple(x + y for x, y in zip(shape, shift))
            if min(weight) >= 0:
                value += sign * layers[outer_degree].get(weight[1:], 0)
        result.append(value)
    return result


def check_ordinary(a, b, j, cutoff):
    cutoff = min(cutoff, (a*b-j-1)//2)
    indices = range(2, cutoff + 1)
    shapes = [(a*b-j-1-r, r, 2) + (1,) * (j-1) for r in indices]
    source = ordinary_multiplicities(a, b, shapes)
    target = ordinary_multiplicities(b, a, shapes)
    values = formula_coefficients(a, b, j, cutoff)
    for r, s, t in zip(indices, source, target):
        assert t - s == values[r] - values[r-1], (a, b, j, r, s, t)
    print(f'a={a} b={b} j={j}: {len(shapes)} direct multiplicities agree', flush=True)
    return len(shapes)


def full_slice(a, b, j):
    cutoff = (a*b-j-1)//2
    values = formula_coefficients(a, b, j, cutoff)
    gaps = [values[r] - values[r-1] for r in range(2, cutoff + 1)]
    assert min(gaps) >= 0
    return len(gaps), gaps.count(0), sum(g > 0 for g in gaps), max(gaps)


if __name__ == '__main__':
    pairs = [(3,4,1), (4,5,2), (5,7,3), (6,7,2),
             (6,9,3), (7,8,2), (10,15,2), (2,5,1),
             (3,5,2), (4,6,3), (3,5,3)]
    print(sum(check_ordinary(a, b, j, 25) for a, b, j in pairs),
          'independent ordinary multiplicity comparisons')
    print('At (10,15) each valid second row r is included.')
    print('j  shapes  equality  strict  largest gap')
    for j in range(1, 10):
        print(j, *full_slice(10, 15, j))
