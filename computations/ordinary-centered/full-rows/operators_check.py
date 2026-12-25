"""Signed tests of the three equations and the determinant after restriction."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "uniform-pairs"))
import operators as op
from operators import combine, der, times, site, joint, wedge


def protect(f, rows, t):
    R = site((t,)*(op.d-1), ())
    terms = [(times(R, f), 1)]
    for v in rows:
        correction = site((t,)*(op.d-1)+(op.w,), (v,))
        terms.append((times(correction, der(f, 'K', op.w, v)), -1))
    return combine(terms)


def top(f, rows, cols):
    from itertools import product
    entries = []
    for v in rows:
        for col in cols:
            def terms():
                for word in product([i for i, z in enumerate(col) if z], repeat=op.d):
                    c = 1
                    for i in word:
                        c *= col[i]
                    yield site(word, (v,)), c
            entries.append(combine(terms()))
    out = times(*entries, f)
    for v in rows:
        for x in range(op.d):
            out = der(out, 'K', x, v)
    return out


def restrict(poly, cutoff):
    # Evaluate empty entries at Fermat, keeping only larger residual supports.
    out = []
    for mon, coeff in poly.items():
        keep = []
        for gen in mon:
            _, pos, rows = gen
            support = len(set(pos)-{op.w})
            if not rows and op.w not in pos:
                if support != 1:
                    break
            elif support <= cutoff:
                break
            else:
                keep.append(gen)
        else:
            out.append(({tuple(keep): 1}, coeff))
    return combine(out)


def test_mixed():
    op.d = op.w = d = 3
    op.hit.cache_clear()
    rows = (0, 1)
    cols = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for raw in (site((0, 1, 2, d), rows),
                times(site((1, 2, d), (0,)), site((0, 1, 2), (1,)))):
        fixed = protect(raw, rows, 0)
        assert fixed and all(not der(fixed, 'K', d, v) for v in rows)
        assert any(der(fixed, 'K', 0, v) for v in rows)
        # One extended column. All other slots of its three sites are fixed.
        z = wedge(fixed)
        assert z and all(not der(z, 'A', x) for x in range(d))
        assert all(not der(z, 'K', d, v) for v in rows)
        out = top(z, rows, cols)
        joint(out, rows, True)
        assert restrict(out, 1) == combine([(raw, d**(d*len(rows)))])
        print("mixed term counts", len(raw), len(fixed), len(z), len(out),
              "all equations, restriction scalar", d**(d*len(rows)))


def test_determinant():
    op.d = op.w = d = 3
    op.hit.cache_clear()
    for a, b, c, e in [(1, 2, -2, 1), (-1, 3, 2, 1), (1, 1, 1, 1)]:
        cols = [(a, b, 0), (c, e, 0), (0, 0, 1)]
        scalar = d**d*(a*e-b*c)*(a*a+b*b)*(c*c+e*e)
        for rows in [(0,), (0, 1)]:
            raw = site((0, 1, 2), (0,))
            out = top(raw, rows, cols)
            joint(out, rows, True)
            assert restrict(out, 2) == combine([(raw, scalar**len(rows))])
            print("det", a*e-b*c, "row dimension", len(rows),
                  "scalar", scalar**len(rows))


if __name__ == "__main__":
    test_mixed()
    test_determinant()
