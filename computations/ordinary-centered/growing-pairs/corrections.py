"""Exact signed tests of the two correction orders and their reserved errors."""
from itertools import permutations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"uniform-pairs"))
from operators import site, der, times, combine, parity, hit
import operators as op


def setup(d):
    # Shared site constructor expects empty degree op.d-1.
    op.d, op.w = d-1, d
    hit.cache_clear()


def determinant(mat):
    return combine((times(*(row[k] for row, k in zip(mat, pi))), parity(pi))
                   for pi in permutations(range(len(mat))))


def numerators(columns, pivots):
    mat = list(zip(*columns))
    return [determinant(list(zip(*(columns[:i]+[pivots]+columns[i+1:]))))
            for i in range(3)], determinant(mat)


def later(d, f, h=0):
    r = site((h,)*d, (0, 1))
    v = site((h,)*(d+1), (3, 0, 1))
    parts = [(times(f, r, r), d+1)]
    for i in range(d+1):
        p = site((h,)*d+(i,), (3, 0, 1))
        q = site((h,)*(d-1)+(i,), (0, 1))
        coeff = combine([(times(r, p), d+1), (times(q, v), -d)])
        for j in range(d+1):
            assert der(coeff, 'K', j, 3) == combine([(times(r, r), (d+1)*(i == j))])
        parts.append((times(coeff, der(f, 'K', i, 3)), -1))
    a = combine(parts)
    assert a and all(not der(a, 'K', i, 3) for i in range(d+1))
    pivot = [site((l,)*d, (3, i)) for l, i in ((h, 1), (h, 0), ((h+1)%d, 0))]
    mat = [[der(x, 'D', i, 3) for x in pivot] for i in range(3)]
    cols, det = numerators(mat, pivot)
    b = combine([(times(det, a), 1)]+[
        (times(x, der(a, 'D', i, 3)), -1) for i, x in enumerate(cols)])
    assert b and all(not der(b, 'D', i, 3) for i in range(3))
    reserved = times(*(site((l,)*(d-1), (i,)) for l in (h, (h+1)%d) for i in range(3)))
    errors = [der(b, 'K', i, 3) for i in range(d+1)]
    assert all(not times(reserved, e) for e in errors)
    assert all(not der(times(reserved, b), 'K', i, 3) for i in range(d+1))
    return len(b), sum(map(len, errors))


def alternating(d, f):
    # One local column, applied to a polynomial multilinear in one deficit name.
    return combine((times(f if pi[d] == d else der(f, 'A', pi[d]),
                        *(site((i,)*(d-1)+(pi[i],), (0, 1)) for i in range(d))),
                    parity(pi)) for pi in permutations(range(d+1)))


def deficit(d, f):
    a = alternating(d, f)
    assert a and all(not der(a, 'A', i) for i in range(d))
    pivot = [site((l,)*d+(d,), (0, 1, 2)) for l in range(3)]
    mat = [[der(x, 'K', d, j) for x in pivot] for j in range(3)]
    cols, det = numerators(mat, pivot)
    b = combine([(times(det, a), 1)]+[
        (times(x, der(a, 'K', d, i)), -1) for i, x in enumerate(cols)])
    assert b and all(not der(b, 'K', d, i) for i in range(3))
    errors = [der(b, 'A', i) for i in range(d)]
    for i, e in enumerate(errors):
        reserved = times(*(site((l,)*d+(i,), (0, 1, 2)) for l in range(3)))
        assert not times(reserved, e)
    return len(b), sum(map(len, errors))


if __name__ == "__main__":
    for d in (3, 4, 5, 7):
        setup(d)
        runs = []
        for h, j, row in product((0, d-1), (0, 1), ((), (2,), (0, 2))):
            pos = tuple(i%d for i in range(d-1+len(row)-j))+(d,)*j
            f = times(site(pos, row+(3,)), site((1,)*(d-1), (0,)))
            runs.append(later(d, f, h))
        assert sum(e for _, e in runs)
        print("d", d, "later inputs", len(runs), "terms and errors before reservation",
              *(sum(col) for col in zip(*runs)))
    for d in (3, 4):
        setup(d)
        sites = [site(tuple(i%d for i in range(d-3+len(rows)))+(d,), rows)
                 for rows in ((2,), (0, 2))]
        runs = [deficit(d, f) for f in sites]
        assert sum(e for _, e in runs)
        print("d", d, "deficit inputs", len(runs), "terms and errors before reservation",
              *(sum(col) for col in zip(*runs)))
