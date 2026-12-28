"""Test the character decompositions and all second rows in Theorem 3."""
from collections import Counter
from clusters import G, add, mul, clean, hw, direct, layers, mark, total


def U(j):
    return (1,)*(j+1)


def times(*vs):
    out = (1,)
    for v in vs:
        out = mul(out, v)
    return out


def check(m, d):
    a, b = m+3, m+3+d
    reduced = times(G(a-1, 2), G(a, d+1))
    reduced = add(reduced, times(U(1), U(a-1), G(a, d)), -1)
    reduced = add(reduced, G(a, d-1))
    reduced = add(reduced, mul(U(b), G(a-1, d+2)), -1)
    reduced = clean(add(reduced, mul(U(d+1), G(a-1, d+1))))
    f = times(U(m-1), reduced)
    # (16), cleared.
    assert times(f, U(1), U(a-1)) == times(
        U(d-1), U(m-1), U(b+1), U(b), G(m, d+2))
    left = clean(add(mul(U(b), G(m, d+2)), mul(U(2), G(m+1, d+1)), -1))
    assert left == add(mul(U(m-3), G(m+1, d)), mul(U(2*b-m-1), G(m-1, d+2)))
    first = times(U(m-3), G(2, d-1), G(m+1, d+1))
    middle = times(U(2*b-m-1), add(G(2, d), (1,), -1), G(m-1, d+3))
    last = times(U(2), U(m+1), G(m+3, d-1))
    assert min(hw(middle).values()) > 0
    assert f == add(add(first, middle), last)
    H = a*b-m-1-2*(a+m*(m-1)//2)
    assert len(f) == H+1 and f[0] == 1
    assert set(hw(f)) == set(range(H, -1, -2)) and min(hw(f).values()) > 0
    if m == 2 and d == 1:
        missing = {i: v for i, v in hw(reduced).items() if v < 0}
        assert missing
        print("m=2 d=1 before the mark factor, negative coefficients", missing)
    return f


def main():
    counts = Counter()
    for m in range(2, 29):
        for d in range(1, 32):
            f = check(m, d)
            counts["pairs"] += 1
            counts["strict rows"] += len(hw(f))
            if m <= 7 and d <= 7:
                a, b = m+3, m+3+d
                nu = (2,)+(1,)*(m-1)
                assert clean(add(direct(b, a, nu), direct(a, b, nu), -1)) == f
                for n, c in [(a, b), (b, a)]:
                    assert clean(direct(n, c, nu)) == total(n, c, m, 1)
                    assert [k for k, v in enumerate(layers(n, c, m+1))
                            if v and mark(k, m, 1)] == [a-1, a]
                counts["both orientations by involution and by clusters"] += 1
    for s, v in sorted(counts.items()):
        print(s, v)


if __name__ == "__main__":
    main()
