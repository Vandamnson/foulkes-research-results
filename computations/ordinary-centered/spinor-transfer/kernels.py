"""Free twists, quotients, hooks, and a common tensor factor."""
from collections import Counter
from functools import cache
import sys

sys.path.insert(0, "../third-width-transfer")
from character import hw, mul, G, add, clean, string
from obstruction import C


def positive(f):
    return min(hw(f).values(), default=0) >= 0


def shift(i):
    assert i > 0
    return (1,)+(0,)*(i-1)+(1,)


@cache
def spin(h):
    return mul(shift(h), spin(h-1)) if h else (1,)


def factor(D):
    return spin(D//2) if D % 2 else (1,)


@cache
def common(H, lo):
    assert 0 <= lo <= H
    width = H*(H+1)//2 - lo*(lo+1)//2
    u = string(max(1, width))
    J = mul(spin(H), u)
    assert positive(J)
    for h in range(H, lo-1, -1):
        assert positive(u)
        assert mul(spin(h), u) == J
        if h:
            u = mul(u, shift(h))
    return J


def free(s, x, d, t):
    y = x+d
    return clean(add(mul(G(s+x, y), G(s, x+t)),
                     mul(G(s+y, x), G(s, y+t)), -1))


def quotient(s, x, d, t):
    # N is the binary Veronese ring, regraded with generator in degree s-t.
    y = x+d

    def N(i):
        return string(s*i+1) if i >= 0 else ()

    return clean(add(mul(G(s+x, y), N(x+t)), mul(G(s+y, x), N(y+t)), -1))


def main():
    counts = Counter()
    for H in range(16):
        f = spin(H)
        assert positive(f) and sum(f) == 2**H
        for j in range(1, H+1):
            g = clean(add(G(j, 2*H+1-j), G(j-1, 2*H+2-j), -1))
            assert positive(mul(f, g))
            counts["spinor primitive parts"] += 1
        for h in range(H+1):
            common(H, h)
            counts["common factors"] += 1
    for s in range(1, 11):
        for x in range(8):
            for d in range(1, 9):
                S = factor(2*x+d)
                a, b = s+x, s+x+d
                assert free(s, x, d, -1) == tuple(-v for v in C(a, b, s))
                if s > 1:
                    assert free(s, x, d, 1) == add(C(a, b, s), C(a, b, s-1))
                    counts["two hook identities"] += 1
                for t in range(min(-x, -1), 6):
                    g = free(s, x, d, t)
                    if t == 0:
                        assert not g
                    if t < 0:
                        g = tuple(-v for v in g)
                    assert positive(mul(g, S)), (s, x, d, t)
                    counts["free twists"] += 1
                    if not positive(g):
                        counts["free twists with a negative bare coefficient"] += 1
                    if t >= -1:
                        v = quotient(s, x, d, t)
                        if t < 0:
                            v = add(v, g)
                        assert positive(mul(v, S))
                        counts["Veronese quotient bounds"] += 1
    print("spin restrictions h through 6")
    for h in range(7):
        print(h, hw(spin(h)))
    bad = C(4, 7, 3)
    assert hw(bad)[0] == -1
    print("C(4,7,3) bare", hw(bad), "after spin", hw(mul(bad, spin(2))))
    for k, v in sorted(counts.items()):
        print(k, v)


if __name__ == "__main__":
    main()
