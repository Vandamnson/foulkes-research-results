"""Compare the occupied sites and the single hook to full characters."""
import sys
from collections import Counter
from functools import cache
sys.path.insert(0, "../collision-interpolation")
from clusters import total, clean, G, wedge, hw, add, mul, coefficient


def string(i):
    return (1,)*i


@cache
def K(n, c, m, l):
    return total(n, c, m, l) if n >= m+2 else ()


@cache
def occupied(s, c, m, l):
    if s < m+2:
        return ()
    assert s <= m+l
    f = ()
    for j in range(s-m-1):
        f = add(f, mul(wedge(c, j), K(s-j, c, m, l)), (-1)**j)
    return clean(f)


@cache
def hook(n, c, p):
    if n <= p or c < p:
        return ()
    return mul(G(n, c-p), G(p, n-p-1))


def parts(n, c, m, l):
    p = m+l
    for s in range(m+2, min(n, p)+1):
        yield s, mul(occupied(s, c, m, l), G(c, n-s))
    yield 0, mul(string(m-l+1), hook(n, c, p))


def check():
    counts = Counter()
    for m in range(1, 10):
        for l in range(1, m+1):
            nu = (2,)*l+(1,)*(m-l)
            p = m+l
            for c in range(1, 12):
                for n in range(1, 16):
                    f = ()
                    for s, v in parts(n, c, m, l):
                        assert min(hw(v).values(), default=0) >= 0
                        f = add(f, v)
                    assert clean(f) == K(n, c, m, l), (n, c, m, l)
                    counts["characters"] += 1
                    if f:
                        counts["nonzero with p >= n" if p >= n else "nonzero with p < n"] += 1
                    if m <= 4 and n <= 8 and c <= 7:
                        values = hw(f)
                        for B in range(2, (n*c-p)//2+1):
                            assert values.get(n*c-p-2*B, 0) == coefficient(n, c, (B,)+nu)
                            counts["full Weyl comparisons"] += 1
    for s, v in sorted(counts.items()):
        print(s, v)


if __name__ == "__main__":
    check()
