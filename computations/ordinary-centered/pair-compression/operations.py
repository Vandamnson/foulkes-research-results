"""Signed core contractions with s=d-2, and the four-letter projection."""
from math import factorial
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"uniform-pairs"))
import operators as op


def setup(d):
    # The site constructor in operators uses op.d-1 for the empty degree.
    # All core loops below use the actual number d of core letters.
    op.d = d-1
    op.w = d
    op.hit.cache_clear()


def pack(d, L, f, cols):
    entries = []
    for col in cols:
        def terms():
            for w in product([j for j, a in enumerate(col) if a], repeat=d-2+L):
                c = 1
                for j in w:
                    c *= col[j]
                yield op.site(w, tuple(range(L))), c
        entries.append(op.combine(terms()))
    p = op.times(*entries, f)
    for v in range(L):
        for j in range(d):
            p = op.der(p, 'K', j, v)
    for v in range(L):
        for j in range(d+1):
            assert not op.der(p, 'K', j, v)
    return p


def first(p):
    out = []
    for m, c in p.items():
        rest = []
        for g in m:
            odd, x, y = g
            if y:
                if len(set(x)) == 1:
                    break
                rest.append(g)
            elif len(set(x)) > 1:
                break
        else:
            out.append(({tuple(rest): 1}, c))
    return op.combine(out)


def scalar(d, L, changed):
    setup(d)
    s = d-2
    f = op.site((0,)*(s+1)+(1,), (0, 1))
    cols = [tuple(int(i == j) for i in range(d)) for j in range(d)]
    factor = 1
    if changed:
        cols[0] = (1, 2)+(0,)*(d-2)
        cols[1] = (1, -1)+(0,)*(d-2)
        # For these columns, row-support deletion would also retain mixed sites.
        # Delete the whole two-letter block after evaluating the empty powers.
        f = op.site((0,)*s+(1, 2), (0, 1))
        factor = (-3)**L*(1+2**s)*(1+(-1)**s)
    p = pack(d, L, f, cols)
    sign = (-1)**((d*(d-1)//2)*(L*(L-1)//2))
    c0 = sign*factor*(factorial(s+L)//factorial(s))**d
    ev = first(p)
    if changed:
        ev = {m: c for m, c in ev.items() if all(len(set(x)) > 2 for o, x, y in m)}
    assert ev == op.combine([(f, c0)])
    print("d L block", d, L, int(changed), "terms", len(p), "scalar", c0)


def projection():
    d = 4
    setup(d)
    # 3R^2 times the slice variable for each core letter, one row letter.
    R = op.site((0, 0), ())
    z = op.site((0, 0, 0), (0,))
    for i in range(d):
        t = op.combine([(op.times(R, op.site((0, 0, i), (0,))), 3),
                        (op.times(op.site((0, i), ()), z), -2)])
        for j in range(d):
            assert op.der(t, 'K', j, 0) == op.combine([(op.times(R, R), 3*int(j == i))])
            assert not op.der(t, 'K', j, 1)
    # Start a product of all d projections on one exterior-fourth generator.
    p = f = op.site((0, 0, 1, 1, 2, 3), (0, 1, 2, 3))
    for i in range(d):
        t = op.combine([(op.times(R, op.site((0, 0, i), (0,))), 3),
                        (op.times(op.site((0, i), ()), z), -2)])
        p = op.combine([(op.times(R, R, p), 3),
                        (op.times(t, op.der(p, 'K', i, 0)), -1)])
        assert all(not op.der(p, 'K', j, 0) for j in range(i+1))
    keep = {m: c for m, c in p.items() if not any(g[0] for g in m)}
    assert keep == op.combine([(op.times(*([R]*8), f), 3**4)])
    print("degree-two empty entries, four slice derivatives, one row projection", len(p))


if __name__ == "__main__":
    for d in (5, 6, 7):
        for L in (2, 3, 4):
            scalar(d, L, False)
    scalar(6, 2, True)
    projection()
