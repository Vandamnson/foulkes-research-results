"""Full symmetric powers, the occupied term, and both positive decompositions."""
from collections import Counter
import sys
sys.path.insert(0, "../hook-recurrence")
sys.path.insert(0, "../polarized-quotient")
sys.path.insert(0, "../root-contraction")
from neighbor import G, U, plus, times, corner, genuine
from mixed import coefficient
from involution import direct, partial, coeff


def half(f):
    if not f:
        return ()
    v = []
    for t in f:
        v.append(t-(v[-1] if v else 0))
    assert not v[-1]
    return tuple(v[:-1])


def total(*args):
    v = ()
    for term in args:
        v = plus(v, term)
    return v


def split(X, m, d, large=False):
    Y = X+d
    a, b = X+m, Y+m
    L = X+Y
    A = times(G(X, Y), G(L, m-2))
    B = times(G(X, Y-2), G(L-2, m))
    if large:
        assert d >= m
        return (times(half(times(U(X-1), U(X+2*d))), A),
                times(G(2, m-3), B),
                times(U(d-m), U(m-1), G(X-1, Y-1), G(L-2, m)),
                times(U(m-1), G(X-1, m), G(a-2, Y)))
    if d == 3 and m == 2:
        return (times(U(3), A), times(U(3), half(times(U(X-1), U(Y+1))), A))
    P = times(corner(X-1, Y, 1), G(L-2, m))
    return (times(half(times(U(d-2), U(d+1))), A), B,
            times(half(times(U(d-1), U(X-2))), G(Y, m-1), G(b-2, X)),
            half(times(U(m-2), U(b-1), P)))


def check(a, d, m, counts, direct_check):
    b, X, Y, p = a+d, a-m, a+d-m, m+2
    single = times(U(m-1), corner(a, b, m))
    occupied = times(G(2, m-2), plus(times(G(a, Y-2), G(p, X)),
                                      times(G(b, X-2), G(p, Y)), -1))
    hook = times(U(m-1), corner(a, b, p))
    full = plus(occupied, hook)
    assert genuine(full) and genuine(single)
    counts["characters"] += 1
    if d % 2 and d >= 3:
        large = m % 2 == 0 and X % 2 == 1 and X < d and m <= d
        terms = split(X, m, d, large)
        v = total(*terms)
        assert all(genuine(t) for t in terms), (X, m, d)
        assert full == plus(single, v), (X, m, d)
        assert len(full) == len(single) and len(v) == len(full)-2
        assert v[0] == 1
        counts["odd gap decompositions"] += 1
        counts["genuine pieces"] += len(terms)
        counts["alternate expansion"] += large
        counts["exceptional expansion"] += (d == 3 and m == 2)
        counts["derivative range"] += (m % 2 == 0 and X % 2 and X < d < m)
    if direct_check:
        nu = (2, 2)+(1,)*(m-2)
        independently = plus(direct(b, a, nu), direct(a, b, nu), -1)
        assert independently == full
        counts["involution comparisons"] += 1
        counts["top pairs by involution"] += (a*b-p)//2-1
        if a <= 7 and b <= 10 and m <= 4:
            for B in range(2, (a*b-p)//2+1):
                t = coefficient(b, a, (B,)+nu)-coefficient(a, b, (B,)+nu)
                j = B-a+1-(m-1)*(m-2)//2
                assert t == (full[j]-(full[j-1] if j else 0) if j >= 0 else 0)
                counts["full Weyl comparisons"] += 1


def main():
    counts = Counter()
    for a in range(4, 14):
        for d in range(1, 10):
            for m in range(2, a-1):
                check(a, d, m, counts, a <= 11 and d <= 8)
            coeff.cache_clear()
            partial.cache_clear()
    for a, d, m in [(13, 7, 10), (17, 11, 14), (17, 9, 12), (18, 11, 6)]:
        check(a, d, m, counts, False)
    for k, v in sorted(counts.items()):
        print(k, v)
    for X, m, d in [(2, 2, 3), (3, 6, 7), (3, 8, 7), (5, 5, 7)]:
        use_large = (X % 2 == 1 and d >= m and m % 2 == 0)
        print("X m d", X, m, d, "dimensions", list(map(sum, split(X, m, d, use_large))))


if __name__ == "__main__":
    main()
