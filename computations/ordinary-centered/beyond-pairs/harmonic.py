"""Specialize p and test the directional projection, including repeated row names."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "uniform-pairs"))
import operators as op


def ev(f):
    # Empty coordinate at x_0^(d-1) equals one. All others vanish.
    out = []
    for mon, val in f.items():
        if any(any(pos) for odd, pos, rows in mon if not rows):
            continue
        out.append(({tuple(t for t in mon if t[2]): 1}, val))
    return op.combine(out)


def test(d, polys, k):
    op.d = op.w = d
    op.hit.cache_clear()
    f = op.times(*(op.site(pos, rows) for pos, rows in polys))
    T = {}
    for j in range(k):
        for i in range(d):
            # d times T_i. The directional derivative has a second term
            # exactly when i is the selected direction.
            T[i, j] = op.combine([(op.site((0,)*(d-1)+(i,), (j,)), d if i else 1)])
    for ix, x in T.items():
        for key in T:
            assert ev(op.der(x, 'K', *key)) == ({(): d} if ix == key else {})

    def proj(keys):
        a = f
        for key in keys:
            b = ev(op.der(a, 'K', *key))
            a = op.combine([(a, d), (op.times(T[key], b), -1)])
        return a

    a = proj(T)
    assert a == proj(reversed(T))
    for key in T:
        assert not ev(op.der(a, 'K', *key))
    const = {m: v for m, v in a.items() if all(not x[0] for x in m)}
    assert const == op.combine([(f, d**(k*d))])
    print("d k sites", d, k, len(polys), "projected terms", len(a))


for d in (3, 4):
    test(d, [((1,)*(d+3), (0, 1, 2, 3))], 4)
    test(d, [((1,)*(d+1), (0, 1)), ((2,)*(d+1), (0, 2))], 3)
    test(d, [((1,)*(d+1), (0, 1)), ((1,)*(d+1), (0, 1))], 2)
    test(d, [((1,)*(d+5), (0, 1, 2, 3, 4, 5))], 6)
