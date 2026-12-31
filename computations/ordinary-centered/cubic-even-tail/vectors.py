"""Exact evaluations of the new highest vectors in Proof.md. Requires SymPy.

All determinants are taken from the indicated cubic, including the nonsymmetric
border in (5). The expanded expression (6) is not used to evaluate (5).
"""
from functools import cache
from itertools import permutations
from math import comb, factorial as fac, prod

from sympy import Matrix, Poly, diff, expand, hessian, symbols


def variables(name, d):
    return symbols(f"{name}0:{d}")


x, y, w, z = (variables(name, 2) for name in "xywz")


def at(poly, coords, point):
    return poly.subs({v: point[i] if i < len(point) else 0
                      for i, v in enumerate(coords)})


def pencil(f, coords, point):
    return at(hessian(f, coords) / 6, coords, point)


def border(f, coords, point):
    return at(Matrix([diff(f, t) / 3 for t in coords]), coords, point)


def bordered(f, coords, w, z, x):
    m = pencil(f, coords, x)
    b, c = border(f, coords, z), border(f, coords, w)
    return expand(-m.row_join(b).col_join(c.T.row_join(Matrix([[0]]))).det(method='laplace'))


def binary_form(coords, linear):
    s, t, *rest = coords
    assert len(rest) == len(linear)
    return s**3 + t**3 + 3 * sum(v**2 * l for v, l in zip(rest, linear))


@cache
def binary_assignment(d, exponent2):
    """D = x_1^(d-exponent2) x_2^exponent2, with both powers positive."""
    assert 0 < exponent2 < d
    coords = variables("c", d)
    linear = [coords[0]] * (d - 1 - exponent2) + [coords[1]] * (exponent2 - 1)
    return coords, binary_form(coords, linear)


def covariants(f, coords, arg):
    F = at(f, coords, arg)
    B = expand(hessian(F, arg).det() / 36)
    u, v = arg
    J = expand((diff(F, u) * diff(B, v) - diff(F, v) * diff(B, u)) / 3)
    return F, B, J


def omega(poly, a, b, power=1):
    for _ in range(power):
        poly = expand(diff(poly, a[0], b[1]) - diff(poly, a[1], b[0]))
    return poly


def evaluate(poly):
    for arg in (x, y, w, z):
        poly = at(poly, arg, (1, 0))
    assert poly.is_Integer, poly
    return int(poly)


def radial(coords):
    return coords[0]**3 + 3 * coords[0] * sum(v**2 for v in coords[1:])


def test_single(h, r, j):
    """Compute a vector directly and compare with its closed value."""
    d = h + 1
    if j == 1 and r == 0:
        coords = variables("c", d)
        result = pencil(radial(coords), coords, (1,)).det()
        expected = 1
    elif j == 1 and r % 2 == 0:
        t = r // 2
        p = d - r
        coords, f = binary_assignment(d, t)
        D = pencil(f, coords, x).det()
        _, B, _ = covariants(f, coords, y)
        result = evaluate(omega(D * B**t, x, y, 2*t))
        expected = (-1)**t * fac(2*t) * fac(p+t) * fac(t) // fac(p)
    elif j == 1:
        t = (r-1) // 2
        p = h - r
        coords, f = binary_assignment(d, t+2)
        D = pencil(f, coords, x).det()
        F, B, _ = covariants(f, coords, y)
        result = evaluate(omega(D * F * B**t, x, y, 2*t+2))
        expected = (-1)**(t+2) * fac(2*t+2) * fac(p+t) * fac(t+3) // fac(p)
    elif r % 2 == 1:
        t = (r-3) // 2
        p, ell = h-r-2, t+3
        coords, f = binary_assignment(d, ell)
        D = pencil(f, coords, x).det()
        F, B, _ = covariants(f, coords, y)
        result = evaluate(omega(D * F**2 * B**t, x, y, 2*ell))
        expected = 2 * (-1)**ell * fac(2*ell) * fac(p+ell) * fac(ell) // fac(p)
    else:
        t = (r-2) // 2
        p = h-r-2
        coords, f = binary_assignment(d, t+4)
        Q = bordered(f, coords, w, w, x)
        _, B, _ = covariants(f, coords, y)
        result = evaluate(omega(omega(Q * B**t, w, x, 4), x, y, 2*t))
        expected = fac(4) * (-1)**t * fac(t+4) * fac(2*t) * fac(p+t) // fac(p)
    assert result == expected != 0, (h, r, j, result, expected)
    return int(result)


def second_derivatives(poly, args, degrees):
    """Return a lookup for two derivatives in each argument, evaluated at e_1.

    A derivative at e_1 only sees the monomial having exactly the chosen
    transverse powers, with all residual degree on the first coordinate.
    """
    variables = tuple(v for arg in args for v in arg)
    terms = Poly(poly, *variables).as_dict()
    assert len(args) == len(degrees)

    @cache
    def value(first, second):
        powers = []
        factor = 1
        for arg, degree, a, b in zip(args, degrees, first, second):
            exps = [degree-2] + [0] * (len(arg)-1)
            exps[a] += 1
            exps[b] += 1
            powers.extend(exps)
            factor *= prod(fac(e) for e in exps) // fac(degree-2)
        return int(terms.get(tuple(powers), 0)) * factor

    return value


@cache
def signed_permutations(n):
    return tuple((p, (-1)**sum(a > b for i, a in enumerate(p) for b in p[i+1:]))
                 for p in permutations(range(n)))


def test_pair(h, k):
    d, n = h+1, k+1
    coords = variables("c", d)
    f = radial(coords)
    W, Z, X, Y = (variables(name, n) for name in "wzxy")
    R = bordered(f, coords, W, Z, X)
    first = second_derivatives(R, (W, Z, X), (2, 2, h))
    others = second_derivatives(at(f, coords, Y), (Y,), (3,))
    # Expand both determinants in (5) before using any symmetries.
    perms = signed_permutations(n)
    total = 0
    for a, sa in perms:
        for b, sb in perms:
            term = sa * sb
            for t in range(3, n):
                term *= others((a[t],), (b[t],))
                if not term:
                    break
            if term:
                total += term * first(a[:3], b[:3])
    expected = 6**(k-2) * fac(k-2) * comb(k, 2) * 8 * (h+1) * (h+2)
    assert total == expected, (h, k, total, expected)
    return total


def test_exceptions():
    coords, f = binary_assignment(3, 2)
    D1, D2 = (pencil(f, coords, u).det() for u in (x, y))
    F, _, _ = covariants(f, coords, z)
    first = evaluate(omega(omega(omega(D1 * D2 * F, y, z), x, z), x, y, 2))
    coords = variables("c", 4)
    f = binary_form(coords, (coords[1], coords[0] + coords[1]))
    D1, D2 = (pencil(f, coords, u).det() for u in (x, y))
    _, _, J = covariants(f, coords, z)
    second = evaluate(omega(omega(omega(D1 * D2 * J, y, z), x, z, 2), x, y, 2))
    assert (first, second) == (-48, 144)
    return first, second


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so that the assertions are checked.")
    print("Section 3. Values in order of increasing r (j=0: 2..h-2, j=1: 0..h).")
    for j in (0, 1):
        for h in range(4 if not j else 2, 11):
            rows = range(2, h-1) if not j else range(h+1)
            print("j =", j, "h =", h, [test_single(h, r, j) for r in rows])
    print("Section 4. Values in order of increasing k = 2..min(h, 5).")
    for h in range(2, 7):
        print("h =", h, [test_pair(h, k) for k in range(2, min(h, 5)+1)])
    print("Section 5.", test_exceptions())
    print("PASS")


if __name__ == "__main__":
    main()
