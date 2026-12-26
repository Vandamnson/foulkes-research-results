"""Derivative minors for A_Z, with pure powers and the mixed evaluations."""
from fractions import Fraction
from itertools import combinations


def shifted(f, k, e):
    s = f+e-1
    assert s >= 8
    def mixed(i):
        return (i+f//2) % f
    def exp(a, b, p, q):
        return tuple(p*(j == a)+q*(j == b) for j in range(f))
    specials = {exp(i, mixed(i), s-2, 2) for i in range(f)}
    pure = {exp(i, i, s, 0): i for i in range(f)}
    # Each 1j column gives the jth variable up to the missing
    # first component. Each supplementary column restores one.
    for i in range(f):
        for a in (0, 2):
            m = list(exp(i, mixed(i), s-1-a, a))
            for l in range(f):
                m[l] += 1
                mon = tuple(m)
                m[l] -= 1
                if a == 0:
                    assert mon not in specials
                    assert (mon in pure) == (l == i)
                    if l == i:
                        for j in range(1, k):
                            assert 0 < Fraction(pure[mon]+1, f)**j <= 1
                else:
                    assert mon not in pure
                    assert (mon in specials) == (l == i)
        # B_U on [x_i^s x_m ; y_j z_1] uses only the m derivative
        # at the Fermat evaluation. A_Z there gives mixed terms.
        j = (i+1) % f
        m = list(exp(i, j, s, 1))
        for l in (i, j):
            m[l] -= 1
            assert (tuple(m) in pure) == (l == j)
            m[l] += 1
        assert sum(x > 0 for x in m) == 2


def fixed(f, s):
    # Rows of the derivative map for the first two forms.
    rows = []
    for i in range(f):
        a = [0]*f
        a[i] = s-1
        rows.append({tuple(a)})
    for i in range(f):
        a, b = [0]*f, [0]*f
        a[i], a[(i+1)%f] = s-3, 2
        b[(i-1)%f], b[i] = s-2, 1
        rows.append({tuple(a), tuple(b)})
    assert all(x.isdisjoint(y) for x, y in combinations(rows, 2))


if __name__ == "__main__":
    for f in range(4, 46):
        for e in (0, 1):
            if f+e >= 5:
                fixed(f, f+e-1)
    print("fixed mixed derivative tests", 83)
    for f in (20, 29, 37, 42, 55, 68, 75):
        for e in (0, 1):
            shifted(f, 7, e)
        print("f A rank before and after", f, 6*f, 7*f)
