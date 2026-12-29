"""Compare the combined-slot lift with explicit auxiliary power substitutions."""

from itertools import product


def multiply(f, g):
    out = [0]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            out[i+j] += x*y
    return out


def powers(f, exp):
    out = [1]
    for _ in range(exp):
        out = multiply(out, f)
    return out


def lift(f, entries):
    # f[j] multiplies x^(d-j)y^j. The dual basis evaluates on the
    # normalized symmetric tensor coordinates indexed by j.
    assert len(f) == len(entries)
    return sum(c*x for c, x in zip(f, entries))


def overlaps():
    comparisons = failed_shortcuts = 0
    for a, b, c in product(range(-1, 2), repeat=3):
        # A pivot on Sym^2 decomposed into three powers.
        forms = ((a-b, 1, 0), (c-b, 0, 1), (b, 1, 1))
        for m, d in product(range(1, 5), range(1, 6)):
            h = powers([c, -2*b, a], m)
            g = [(-1)**i*(d+i+1) for i in range(d+1)]
            q = [3*i*i-5*i+2 for i in range(2*m+d+1)]
            expected = lift(multiply(h, g), q)
            if expected != lift(h, q[:len(h)])*lift(g, q[:len(g)]):
                failed_shortcuts += 1
            actual = 0
            for choice in product(forms, repeat=m):
                # First specialize the m polarized slots to distinct
                # auxiliary powers, then multiply on the shared column.
                specialized = g
                for scalar, s, t in choice:
                    specialized = multiply(specialized, [-t, s])
                    specialized = multiply(specialized, [-t*scalar, s*scalar])
                actual += lift(specialized, q)
            assert actual == expected
            comparisons += 1
    assert failed_shortcuts > 0
    print("combined lifts verified", comparisons)
    print("disagreements with multiplying two truncated-list evaluations", failed_shortcuts)


def derivative_test():
    # Z = (z) + sum_i (x_i^2, y_i^3). Work in coordinates centered at z=0.
    # An unchanged monomial is nonzero modulo Z^a precisely when the
    # sum of z's exponent and the floor quotients is less than a.
    for a in range(1, 5):
        seen = largest = 0
        for exponents in product(range(7), repeat=6):
            floors = sum(v//b for v, b in zip(exponents, (2, 3)*3))
            if floors >= a:
                continue
            # To have nonzero reduction mod Z, lower each exponent below
            # its own cutoff. Differentiate z completely.
            lower = sum(max(0, v-b+1) for v, b in zip(exponents, (2, 3)*3))
            for z in range(a-floors):
                seen += 1
                largest = max(largest, z+lower)
        assert largest <= 3*(a-1)
        print("power", a, "monomial survivors tested", seen,
              "largest minimum derivative order", largest)


if __name__ == "__main__":
    overlaps()
    derivative_test()
