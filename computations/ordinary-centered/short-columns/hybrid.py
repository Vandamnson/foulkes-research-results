"""Small signed tests of the combined correction and row projection."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base / "full-rows"))
from operators_check import op, site, times, combine, der, joint, wedge
from operators_check import protect, top, restrict


def solve(f, direction, mixed):
    # Use dimension three with the split fixed after the first row letter.
    rows = (0, 1)
    d = op.d
    assert not der(f, 'D', 0, 1) and restrict(f, 2) == f
    z = protect(f, rows, 0) if mixed else f
    for v in rows:
        assert not der(z, 'K', op.w, v)
    # This correction includes d as an extra scalar. Its deficit term is zero.
    z = op.correct(z, 1, direction)
    for v in rows:
        assert not der(z, 'K', op.w, v)
    assert all(not der(z, 'K', i, 1) for i in range(d))
    if mixed:
        z = wedge(z)
    assert all(not der(z, 'A', i) and not der(z, 'K', i, 1) for i in range(d))
    cols = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    z = top(z, (0,), cols)
    joint(z, rows, True)
    assert restrict(z, 2) == combine([(f, d**(d+1))])
    # In degree 3 at weight (2,1), E^2 vanishes and EF acts by 3 on Ez.
    raised = der(z, 'D', 0, 1)
    projected = combine([(z, 3), (der(raised, 'D', 1, 0), -1)])
    assert not der(projected, 'D', 0, 1)
    joint(projected, rows, True)
    assert restrict(projected, 2) == combine([(f, 3*d**(d+1))])
    print("deficit", int(mixed), "direction", direction, "terms before", len(z),
          "raised", len(raised), "after", len(projected), "scalar", 3*d**(d+1))
    return bool(raised)


def repeated():
    # Two later positions have the same final row. Split them and average.
    a = site((0, 1, 2), (0,))
    f = times(a, site((0, 1, 2, 0), (0, 1)), site((0, 1, 2, 2), (0, 1)))
    r = der(f, 'D', 2, 1)
    assert der(r, 'D', 1, 2) == combine([(f, 2)])
    r = op.correct(op.correct(r, 1, 0), 2, 1)
    r = der(r, 'D', 1, 2)
    cols = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    r = top(r, (0,), cols)
    joint(r, (0, 1), True)
    # Integral multiple of the highest projection in weight (3,2).
    e = der(r, 'D', 0, 1)
    fe = der(e, 'D', 1, 0)
    e2 = der(e, 'D', 0, 1)
    f2e2 = der(der(e2, 'D', 1, 0), 'D', 1, 0)
    z = combine([(r, 24), (fe, -8), (f2e2, 1)])
    assert not der(z, 'D', 0, 1)
    joint(z, (0, 1), True)
    assert restrict(z, 2) == combine([(f, 24*2*3**5)])
    print("two later positions, terms", len(r), len(e), len(e2), len(z),
          "scalar", 24*2*3**5)


if __name__ == "__main__":
    op.d = op.w = 3
    op.hit.cache_clear()
    changed = 0
    for mixed in (False, True):
        for direction in range(3):
            f = times(site((0, 1, 2), (0,)),
                      site((0, 1, 2, op.w if mixed else 1), (0, 1)))
            changed += solve(f, direction, mixed)
    assert changed
    print("nontrivial projections", changed)
    repeated()
