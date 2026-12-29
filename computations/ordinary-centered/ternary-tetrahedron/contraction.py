"""Exact examples checking the binary derivative obstruction and norm weights."""
from itertools import product, combinations, combinations_with_replacement
from math import comb


def discriminant(q):
    a, b, c = q
    return b*b - 4*a*c


def full_quadratic_span_singular(quadratics):
    return (all(discriminant(q) == 0 for q in quadratics)
            and all(discriminant(tuple(x+y for x, y in zip(p, q))) == 0
                    for p, q in combinations(quadratics, 2)))


def pure_by_first_partials(f):
    # Test the two rows of the first catalecticant including the end cases.
    n = len(f)-1
    row_x = [(n-i)*f[i] for i in range(n)]
    row_z = [(i+1)*f[i+1] for i in range(n)]
    return all(row_x[i]*row_z[j] == row_z[i]*row_x[j]
               for i, j in combinations(range(n), 2))


def quadratics(f):
    # Ordinary mixed derivatives, divided by the factorials of the two derivative orders.
    n = len(f)-1
    result = []
    for j in range(n-1):
        # choose j z derivatives and n-2-j x derivatives
        result.append(tuple(f[j+k]*comb(n-j-k, n-2-j)*comb(j+k, j)
                            for k in range(3)))
    return result


def test_forms():
    totals = [0, 0, 0]
    for n in range(2, 9):
        forms = list(product(range(-1, 2), repeat=n+1))
        forms.extend(tuple(comb(n, k)*a**(n-k)*b**k for k in range(n+1))
                     for a, b in product(range(-2, 3), repeat=2))
        for f in forms:
            qs = quadratics(f)
            singular = full_quadratic_span_singular(qs)
            assert singular == pure_by_first_partials(f)
            totals[0] += 1
            totals[1] += singular
            totals[2] += not singular and all(discriminant(q) == 0 for q in qs)
    assert totals[2] > 0
    print('forms checked, singular spans, mixed tests needed', *totals)


def test_profiles():
    # A minimum whose contractions all lie on x^2 would allow these
    # exponents (x,z).  Both average exponents must equal one.
    allowed = [(i, 0) for i in range(9)] + [(0, 1)]
    total = 0
    for n in range(1, 10):
        for profile in combinations_with_replacement(allowed, n):
            total += 1
            assert tuple(map(sum, zip(*profile))) != (n, n)
    print('equal-weight support lists checked', total)


def test_marked_powers():
    # Verify the binomial scaling on pure powers. The extra factor y
    # is unchanged by every x and z derivative used here.
    tests = 0
    for n in range(2, 19):
        for a, b in product(range(-2, 3), repeat=2):
            f = tuple(comb(n, k)*a**(n-k)*b**k for k in range(n+1))
            for j, q in enumerate(quadratics(f)):
                expected = (a*a, 2*a*b, b*b)
                scale = comb(n, 2) * comb(n-2, j) * a**(n-2-j) * b**j
                assert q == tuple(scale * x for x in expected)
                tests += 1
    print('marked power scalings checked', tests)


if __name__ == '__main__':
    test_forms()
    test_profiles()
    test_marked_powers()
