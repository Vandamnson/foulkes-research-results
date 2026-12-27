"""Extract the two distinguishing moment coefficients without sampling sites."""
from collections import defaultdict
from pathlib import Path
from fractions import Fraction as Q
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'growing-order'))
from formal import choices, expand, columns

assert __debug__


def table(col, t=0):
    terms = defaultdict(int)
    for *key, val in choices(col, t):
        terms[tuple(key)] += val
    return terms


def mom(x, b, h):
    return tuple(x), b, h


def coeff(poly, factors, shift=0):
    return poly.get((shift, tuple(sorted(factors))), 0)


def forced(i, j, k):
    return [mom([i, j], 0, 0), mom([k], 0, 2)]


def check(a):
    f, _ = expand(table([((0, 1), (0,), 1)]), 1, a)
    xy = mom([0, 1], 0, 0)
    beta = mom([], 1, 0)
    assert coeff(f, [xy, beta]) == Q(2, a)
    assert coeff(f, [mom([0, 1], 1, 0)]) == -Q(2*(a-1), a)
    f, _ = expand(table([], 1), 1, a)
    assert coeff(f, []) == Q(2*(a-1), a)
    c = -Q(a+1, 3*(a-1))
    # Compare all the cubic columns on three distinct letter labels.
    # The label in the last slot of each row has w-degree two.
    rows = []
    for col in columns(3, 0):
        f, _ = expand(table(col), 3, a)
        vals = [coeff(f, forced(*[l for l in range(3) if l != k], k)) for k in range(3)]
        if len(col) == 2:
            single = next(x[0] for x, b, w in col if len(x) == 1)
            assert vals == [0 if i == single else c for i in range(3)]
            rows.append(vals)
        else:
            assert len(set(vals)) == 1
    assert len(rows) == 3
    return c


if __name__ == '__main__':
    # Even arguments test the rational formula continued from odd widths.
    for a in range(5, 16):
        print('a', a, 'first coefficient', Q(2, a), 'mixed cubic coefficient', check(a))
