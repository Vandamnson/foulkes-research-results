"""Check determinant divisibility after a pure row cutoff along a rank-drop line."""
from fractions import Fraction as Q
from packed import op, packed, expected, site, times, combine
from operators_check import protect, wedge, joint, restrict


def cut(z, cap):
    # Keep every residual core monomial, but stop at the stated pure row degree.
    # Evaluate empty entries at Fermat.
    out = []
    for mon, c in z.items():
        keep = []
        for gen in mon:
            _, pos, rows = gen
            if rows:
                if len(rows) > cap:
                    break
                keep.append(gen)
            elif len(set(pos)) > 1:
                break
        else:
            out.append(({tuple(keep): 1}, c))
    return combine(out)


def interpolation(values):
    # Newton basis on 0,1,...,n, converting the vector polynomial to powers.
    out, basis = [{} for _ in values], [Q(1)]
    for j in range(len(values)):
        for k, c in enumerate(basis):
            out[k] = combine([(out[k], 1), (values[0], c)])
        nxt = [Q(0)]*(len(basis)+1)
        for k, c in enumerate(basis):
            nxt[k+1] += c/(j+1)
            nxt[k] -= j*c/(j+1)
        basis = nxt
        values = [combine([(u, 1), (v, -1)]) for u, v in zip(values[1:], values)]
    return out


def check(d, L):
    op.d = op.w = d
    op.hit.cache_clear()
    f = times(*(site((0,)*(d-1)+(d-1,), (i,)) for i in range(d)))
    def evaluate(z):
        cols = [tuple(int(i == j) for i in range(d)) for j in range(d-1)]
        cols.append((1,)+(0,)*(d-2)+(z,))
        return cut(packed(f, L, cols), 1)
    degree = d-1+L
    v = interpolation([evaluate(t) for t in range(degree+1)])
    assert combine([(u, (-2)**k) for k, u in enumerate(v)]) == evaluate(-2)
    assert any(v)
    low = min(i for i, x in enumerate(v) if x)
    assert low >= L-d
    # A full-hit term has degree at least L at zero.
    print("d L", d, L, "predicted lower order", L-d, "exact order", low,
          "numbers of monomials", *(len(x) for x in v))
    return low < L


def deficit():
    op.d = op.w = d = 3
    op.hit.cache_clear()
    cols = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    f = site((0, 1, 2, d), (0, 1))
    h = wedge(protect(f, (0, 1), 1))
    z = packed(h, 2, cols)
    joint(z, (0, 1), True)
    assert restrict(z, 1) == combine([(f, expected(2, cols))])
    print("one deficit, all equations, terms", len(z), "scalar", expected(2, cols))


if __name__ == "__main__":
    assert all([check(d, L) for d, L in [(2, 3), (2, 6), (3, 4), (3, 6), (4, 5)]])
    deficit()
