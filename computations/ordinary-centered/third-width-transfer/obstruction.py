"""Check the full correction and the comparisons at even gaps."""
from collections import Counter
from functools import cache
from character import (rows, pieces, hw, add, clean, mul, G, K, string,
                       eligible, coeff, partial)


@cache
def C(H, W, r):
    # Use two hooks. Section 5 also gives the corresponding factorial quotient.
    f = mul(G(W, H-r), G(r, W-r-1))
    g = mul(G(H, W-r), G(r, H-r-1))
    v = clean(add(f, g, -1))
    assert min(v) >= 0 and v[0] == 1
    assert len(v)-1 == H*W-2*H-r*(r-1)
    return v


def correction(a, b, nu, counts):
    ans = ()
    for r, beta, M, e in rows(nu, b):
        for H in range(max(a-M+1, r), min(a, b-M)+1):
            W = a+b-M+1-H
            E = a*b+beta+1-H*W
            assert E >= 1 and H < W
            u = C(H, W, r)
            v = mul(string(E), u)
            assert min(hw(v).values()) > 0, (a, b, nu, M, H, W, E)
            if min(hw(u).values()) < 0:
                counts["bare hook failures corrected by the string"] += 1
            if (W-H) % 2 == 0:
                assert min(hw(u).values()) > 0
                counts["even inner gap terms"] += 1
            elif H <= E <= W:
                counts["string in the closed interval"] += 1
                A = mul(G(H, W-r), G(r-1, H-r))
                B = mul(G(W, H-r), G(r-1, W-r))
                assert v == add(mul(string(E-H), A), mul(string(W-E), B))
            elif E >= len(u)-1:
                counts["string at least the hook degree"] += 1
            else:
                counts["other odd inner gap terms"] += 1
            ans = add(ans, v, e)
    return clean(ans)


def compare(a, b, nu, counts, verbose=False):
    x = dict(pieces(b, a, nu))
    y = dict(pieces(a, b, nu))
    f = ()
    for s in sorted(x):
        g = clean(add(x[s], y.get(s, ()), -1))
        assert min(hw(g).values(), default=0) >= 0, (a, b, nu, s)
        if not s:
            assert g == correction(a, b, nu, counts)
        if verbose and g:
            print("occupied" if s else "correction", s or "", "source",
                  sum(y.get(s, ())), "target", sum(x[s]), "largest weight", len(g)-1)
        counts["occupied terms" if s else "corrections"] += 1
        f = add(f, g)
    assert clean(f) == clean(add(K(b, a, nu), K(a, b, nu), -1))
    counts["strict ordinary coefficients"] += len(hw(f))
    counts["legal ordinary coefficients"] += (a*b-sum(nu))//2-nu[0]+1
    counts["tails and pairs of orders"] += 1


def tests():
    counts = Counter()
    family = [(3,)*v+(2,)*w+(1,)*f for v in range(1, 6) for w in range(5)
              for f in range(5) if 2 <= w+f <= 5 and v+w+f <= 7]
    family.extend([(4,)+(1,)*4, (4, 2, 1, 1, 1), (5, 2)+(1,)*5])
    for a in range(5, 12):
        for b in range(a+2, a+7, 2):
            for nu in family:
                if len(nu)+2 > a:
                    continue
                assert eligible(nu)
                compare(a, b, nu, counts)
        partial.cache_clear()
        coeff.cache_clear()
    bad = C(6, 9, 5)
    assert hw(bad)[0] == -1 and min(hw(mul(string(12), bad)).values()) > 0
    print("C(6,9,5), trivial multiplicity", hw(bad)[0], "product with [12] genuine")
    for key, v in sorted(counts.items()):
        print(key, v)
    for a, b, nu in [(9, 13, (3, 2, 2)), (10, 12, (3, 3, 1, 1)),
                     (11, 15, (4, 1, 1, 1, 1))]:
        print("example", a, b, nu)
        compare(a, b, nu, Counter(), True)


if __name__ == "__main__":
    tests()
