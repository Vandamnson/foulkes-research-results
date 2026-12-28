"""Independent Weyl characters versus occupied terms and the signed tail."""
import sys
from functools import cache
from collections import Counter
sys.path.insert(0, "../root-contraction")
sys.path.insert(0, "../binary-tableaux")
sys.path.insert(0, "../polarized-quotient")
from involution import direct, partial, coeff
from cluster import add, G, mul, wedge, hw
from full import clean
from mixed import coefficient
from increments import changes
from generation import shuffles, eligible


def string(d):
    assert d >= 0
    return (1,)*d


@cache
def K(n, c, nu):
    return clean(direct(n, c, nu)) if n >= len(nu)+2 else ()


@cache
def rows(nu, n):
    terms = list(shuffles(nu))
    assert len(terms) <= 1
    out = []
    for t, h, rho in terms:
        beta = -sum(nu)-2*(h-t)
        for M, e in changes(rho, n):
            out.append((t+1, beta, M, e))
    return tuple(out)


def numerator(s, c, nu):
    f = ()
    for r, beta, M, e in rows(nu, s):
        j = s-M
        if r <= j <= c:
            w = mul(wedge(c-1, j), string(M*c+beta-j+1))
            f = add(f, w, (-1)**(j-r)*e)
    return clean(f)


@cache
def occupied(s, c, nu):
    # Reconstruct from the Euler characteristic, also at s larger than area.
    f = ()
    for j in range(s-len(nu)-1):
        f = add(f, mul(wedge(c, j), K(s-j, c, nu)), (-1)**j)
    return clean(add(f, numerator(s, c, nu), -1))


def pieces(n, c, nu):
    for s in range(len(nu)+2, min(n, sum(nu))+1):
        yield s, mul(occupied(s, c, nu), G(c, n-s))
    f = ()
    for s in range(n+1):
        f = add(f, mul(numerator(s, c, nu), G(c, n-s)))
    yield 0, clean(f)


def tests():
    counts = Counter()
    extras = [(4,)+(1,)*4, (4, 2, 1, 1, 1), (5, 2)+(1,)*5]
    for c in range(4, 12):
        for nu in ([(3,)*v+(2,)*w+(1,)*f for v in range(1, 5)
                    for w in range(4) for f in range(4) if 1 <= w+f <= 4]+extras):
            if c < nu[0]+1 or len(nu) > 7:
                continue
            for n in range(len(nu)+2, 15):
                srow = occupied(n, c, nu)
                assert min(hw(srow).values(), default=0) >= 0
                if n > sum(nu):
                    assert not srow, (n, c, nu)
                    counts["above the area"] += 1
                v = ()
                for s, g in pieces(n, c, nu):
                    assert min(hw(g).values(), default=0) >= 0
                    if not s and g:
                        counts["nonzero corrections"] += 1
                    v = add(v, g)
                assert clean(v) == K(n, c, nu), (n, c, nu)
                counts["characters"] += 1
                if c <= 6 and n <= 7 and len(nu) <= 3:
                    w = n*c-sum(nu)
                    values = hw(v)
                    for B in range(nu[0], w//2+1):
                        k = coefficient(n, c, (B,)+nu)
                        assert k == values.get(w-2*B, 0)
                        counts["full Weyl comparisons"] += 1
        partial.cache_clear()
        coeff.cache_clear()
    for key, v in sorted(counts.items()):
        print(key, v)
    assert all(eligible(nu) for nu in extras)
    for nu in extras:
        print("tail", nu, "row data through 14", rows(nu, 14))


if __name__ == "__main__":
    tests()
