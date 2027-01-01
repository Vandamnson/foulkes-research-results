"""Small deterministic checks of the two nested projections.

The budget inputs use high-precision decimal logarithms. All subsequent
comparisons and polynomial calculations are exact. The small
exterior example isolates the projection identities separately from
the asymptotic numerical conditions, which have their own checks.
"""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod


def budgets():
    # Store (role, D) with multiplicities instead of allocating a sites.
    # The caps and aggregate total are those in Large.md sections 1-3.
    a = 10**120
    cases = 0
    for k, g, factor, delta_factor in product(
            (10**10, 10**11, 10**12), (1, 8, 101), (-210, -1, 0, 1, 2000),
            (0, 1, 7)):
        with localcontext() as ctx:
            ctx.prec = 70
            T = int((Decimal(k) * Decimal(a).ln()).sqrt())
        e = factor * (a if factor < 0 else T)
        q, b, K, B = a-e, a+g, a*k, a*k+a+1
        t, t1, h = T//100, k//40, g+2
        extra = delta_factor*K
        ordinary = Counter()
        for old in (-g, 0, 1, T-1, T, 5*T, 55*T-g-1,
                    55*T-g, 55*T, 1000*T-1):
            if old >= e:
                for assigned, color in ((0, 0), (min(2*T-1, old+g), 0),
                                        (min(T-1, old+g), 4000)):
                    d = old + g + color
                    assert 0 <= assigned <= min(2*T, d)
                    ordinary["I", d] += a//k
        size_i = sum(ordinary.values())
        size_j = sum(c for (_, d), c in ordinary.items() if d < 55*T)
        for d in (1000*T, 1001*T, 19*k//10-1, 19*k//10):
            if d >= e:
                ordinary["R", d] += a//k
        y = [a//3 - size_i] + [a-size_i]*(g-1)
        assert min(y) >= a//5
        needed = 2*(B-q)+extra - 2*e - sum(y)
        needed -= sum(d*c for (_, d), c in ordinary.items())
        bulk = a-2-sum(ordinary.values())
        d, rem = divmod(needed, bulk)
        assert 19*k <= 10*d and d+1 <= a
        ordinary["R", d] += bulk-rem
        ordinary["R", d+1] += rem
        m = (max(0, 114*T-e)+t-1)//t
        R = m*t
        d0 = (a-2-size_i-m)*t
        assert 2*m <= a-2-size_i and 114*T <= e+R <= a
        residuals = Counter([e+R-114*T]*2 + [z-114*T for z in y])
        aggregate_i = total_i = used = n = 0
        for (role, d), c in ordinary.items():
            assert 0 <= d-e <= q
            if role == "I":
                cap, reserve = min(d, 2*T), 50*T*(d >= 55*T)
                residual = d-cap-reserve
                assert d <= 1000*T+4000+g and residual >= 0
                total_i += c*residual
                aggregate_i += c*(residual//2)
            else:
                cap = 22*min(d, 2*k)//25
                if m:
                    assert d-e >= R+t
                high = (10*d >= 19*k)
                n += c*high
                residual = d-2*t-cap-114*T-high*t1
                residuals[residual] += c
            used += c*cap
        assert min(residuals) >= 0 and max(residuals) <= a
        assert sum(residuals.values()) == b-size_i
        reserves = 64*T*(b-size_i) + 50*T*(b-size_j)
        u = 2*(B-q)-2*d0-used-reserves-n*t1
        assert 100*u >= 18*K
        assert sum(r*c for r, c in residuals.items()) + total_i == extra+u
        ell = 3*b+(u-3*b) % 4
        j = (u-ell)//4
        max_ends = sum(c*min(j, r//2) for r, c in residuals.items())
        assert max_ends + min(j, aggregate_i) >= 2*j
        assert (used+ell-n*t1) % 2 == 0 and ell <= n*t1//20
        inner, outer = b-size_i, b-size_j
        assert 10*(inner*h + 2*d0) <= inner*(60*T-h)
        assert (inner*h + 2*d0 - inner*(60*T-h)) % 2 == 0
        assert 10*(4*T*inner) <= outer*50*T and (4*T*inner-outer*50*T) % 2 == 0
        cases += 1
    print("Weight-dependent caps, two reserves for probes and parity", cases)


def matchings():
    # All labels of I are treated as one vertex, with its units
    # distributed back among them. Include cases needing that vertex.
    tested = required = 0
    for b in range(5, 8):
        for r in combinations_with_replacement(range(b+1), b):
            r = r[::-1]
            for i in range(5):
                for delta in (0, 1, 4):
                    u = sum(r)-delta
                    ell = 3*b + (u-3*b) % 4
                    if u < ell+4:
                        continue
                    j = (u-ell)//4
                    groups = [tuple(range(i))] + [(p,) for p in range(i, b)]
                    ends = []
                    for group in groups:
                        labels = [v for v in group for _ in range(r[v]//2)]
                        ends.extend(labels[:j])
                    if len(ends) < 2*j:
                        continue
                    ends = ends[:2*j]
                    assert all(x != y and max(x, y) >= i
                               for x, y in zip(ends[:j], ends[j:]))
                    rem = [z-2*ends.count(p) for p, z in enumerate(r)]
                    assert min(rem) >= 0 and sum(rem) == ell+delta
                    required += sum(z//2 for z in r[i:]) < 2*j
                    tested += 1
    assert required > 0
    print("Residual graphs and those requiring edges at I", tested, required)


# The Artinian ring is Q[x,y]/(x^4,y^4), with x,y the chart
# variables at the two sites of I minus J. Dictionaries store
# coefficients indexed by their two exponents.
ONE = {(0, 0): 1}


def monomial(i, j, value=1):
    return {(i, j): value} if value and max(i, j) < 4 else {}


def add(*args):
    result = Counter()
    for arg in args:
        result.update(arg)
    return {k: v for k, v in result.items() if v}


def multiply(*args):
    result = ONE
    for poly in args:
        out = Counter()
        for (i, j), v in result.items():
            for (h, k), w in poly.items():
                if i+h < 4 and j+k < 4:
                    out[i+h, j+k] += v*w
        result = {k: v for k, v in out.items() if v}
    return result


def scaled(z, p):
    return multiply(monomial(0, 0, z), p)


def inverse(p):
    c = p[0, 0]
    power = ONE
    ratio = add(ONE, scaled(Fraction(-1, c), p))
    result = ONE
    for _ in range(6):
        power = multiply(power, ratio)
        result = add(result, power)
    assert not multiply(power, ratio)
    return scaled(Fraction(1, c), result)


X = [monomial(0, 0, v) for v in (2, 3, 0, 0, 5, 7, 11, 13)]
X[2], X[3] = monomial(1, 0), monomial(0, 1)


def bracket(i, j):
    return add(X[j], scaled(-1, X[i]))


def graph_unit():
    # Symmetric sum of squared edges between {2,3} and {4,5}.
    p = add(*(multiply(bracket(2, i), bracket(2, i),
                       bracket(3, j), bracket(3, j))
              for i, j in ((4, 5), (5, 4))))
    inv = inverse(p)
    assert multiply(p, inv) == ONE
    basis = [monomial(i, j) for i, j in product(range(3), repeat=2)]
    for v in basis:
        assert multiply(v, p, inv) == v
    assert not multiply(*([X[2]]*4)) and not multiply(*([X[3]]*4))
    print("Recovered monomials after Artinian unit cancellation", len(basis))
    return p


# Four exterior columns give formal capacities (0,1,2,2,2,2,2,2)
# when the width equals the cap. J={0,1}, I={0,1,2,3}. Taking
# only the largest two transverse degrees cannot distinguish 2,3
# from the four other labels. The binary detector is needed.
COLUMNS = ((0, 1, 2, 4, 5), (0, 1, 2, 6, 7),
           (0, 1, 3, 4, 6), (0, 3, 5, 7))
SLOPES = (2, 3, 17, 19, 5, 7, 11, 13)
Z = (3, 7, 11, 13, 17, 19, 23, 29)


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum((-1)**j * z * determinant(
               tuple(row[:j]+row[j+1:] for row in matrix[1:]))
               for j, z in enumerate(matrix[0]) if z)


@lru_cache(None)
def specialized(column, cutoff):
    # Both components of X_i are set to zero inside this determinant.
    matrix = [tuple(int(i >= cutoff) for i in column),
              tuple(SLOPES[i] if i >= cutoff else 0 for i in column)]
    matrix += [tuple(Z[i]**p for i in column)
               for p in range(2, len(column))]
    return determinant(tuple(matrix))


@lru_cache(None)
def expansion(column):
    # Laplace expansion along the two binary rows, tracking which
    # labels occur in the resulting transverse monomial.
    terms = []
    for j, k in combinations(range(len(column)), 2):
        i, h = column[j], column[k]
        rest = tuple(v for v in column if v != i and v != h)
        det_z = prod(Z[v]**2 for v in rest)
        det_z *= prod(Z[v]-Z[u] for u, v in combinations(rest, 2))
        sign = (-1)**(j+k-1)
        terms.append((int(0 in rest), int(1 in rest),
                      sum(v < 4 for v in rest),
                      sign*(SLOPES[h]-SLOPES[i])*det_z))
    return terms


def projected(columns, both=False):
    poly = {(0, 0, 0): 1}
    for p, column in enumerate(columns):
        out = Counter()
        for (x, y, z), coeff in poly.items():
            for i, j, r, n in expansion(column):
                a, b = x+i, y+j
                # There are only 3-p columns left. Terms incapable
                # of reaching individual degree 3 and total 7 at J
                # can be omitted.
                if min(a, b) < p or a+b < 7-2*(3-p):
                    continue
                if both and r != len(column)-2:
                    continue
                out[a, b, z+r] += coeff*n
        poly = out
    return sum(c for (x, y, z), c in poly.items()
               if x > 2 and y > 2 and x+y == 7 and (not both or z == 11))


def stages(unit):
    original_j, original_i = {0, 1}, {0, 1, 2, 3}
    count = [0, 0, 0, 0]
    recovered = {}
    expected = {}
    inv = inverse(unit)
    detector = multiply(*(multiply(*([X[i]]*4)) for i in range(4, 8)))
    for perm in permutations(range(8)):
        columns = [tuple(perm[i] for i in column) for column in COLUMNS]
        first = projected(columns)
        count[0] += 1
        if set(perm[:2]) != original_j:
            assert first == 0
            continue
        assert first == prod(specialized(col, 2) for col in columns)
        count[1] += 1
        test = multiply(*(multiply(*([X[i]]*4)) for i in perm[4:]))
        if set(perm[:4]) != original_i:
            assert not test
            continue
        assert test == detector
        second = projected(columns, both=True)
        value = prod(specialized(col, 4) for col in columns)
        assert second == value != 0
        count[2] += 1
        marker = prod(SLOPES[j]-SLOPES[i] for j in range(4, 7)
                      for i in range(4, 8) if i != perm[j])
        if perm[4:] != tuple(range(4, 8)):
            assert marker == 0
            continue
        assert marker
        count[3] += 1
        f = multiply(X[perm[1]], X[perm[2]], X[perm[2]], add(ONE, X[perm[3]]))
        recovered = add(recovered, scaled(second*marker, multiply(test, unit, f)))
        expected = add(expected, scaled(value, f))
    assert count == [40320, 1440, 96, 4] and expected
    marker0 = prod(SLOPES[j]-SLOPES[i] for j in range(4, 7)
                   for i in range(4, 8) if i != j)
    result = scaled(Fraction(1, marker0), multiply(recovered, inverse(detector), inv))
    assert result == expected
    print("Placements before testing, then after J, I and marker tests", *count)


if __name__ == "__main__":
    budgets()
    matchings()
    stages(graph_unit())
