"""Check the collision sum against full Weyl extraction and transverse involution."""
import sys
from functools import cache
from collections import Counter
sys.path.insert(0, "../root-contraction")
sys.path.insert(0, "../polarized-quotient")
from involution import direct, partial, coeff
from full import clean
from cluster import parts, G, wedge, add, mul, hw
from mixed import coefficient


@cache
def mark(k, m, j):
    # Exterior Jacobi-Trudi for (2^j,1^(m-j)).
    if not m:
        return (1,)
    if m > k-2:
        return ()
    ans = mul(wedge(k-3, m), wedge(k-3, j))
    if j > 0:
        ans = add(ans, mul(wedge(k-3, m+1), wedge(k-3, j-1)), -1)
    return clean(ans)


@cache
def layers(n, c, p):
    v = [()] * (n+1)
    for rho in parts(n):
        f = (1,)
        for d, count in Counter(rho).items():
            degree = d*(c+2)+p-2*sum(min(i, d) for i in rho)
            f = mul(f, G(degree, count))
        v[len(rho)] = add(v[len(rho)], f)
    return v


def total(n, c, m, j):
    ans = ()
    for k, f in enumerate(layers(n, c, m+j)):
        ans = add(ans, mul(mark(k, m, j), f))
    return clean(ans)


def run():
    counts = Counter()
    for n in range(1, 15):
        for c in range(1, 11):
            for m in range(max(n-2, 0)+1):
                for j in range(m+1):
                    nu = (2,)*j+(1,)*(m-j)
                    f = total(n, c, m, j)
                    val = clean(direct(n, c, nu)) if m else G(c, n)
                    assert f == val, (n, c, nu, f, val)
                    counts["characters"] += 1
                    counts["below old bound"] += (n > c+2)
                    counts["nonzero below old bound"] += (n > c+2 and bool(f))
                    if f:
                        assert min(hw(f).values()) > 0
                    for k, ch in enumerate(layers(n, c, m+j)):
                        if k > c+1 and m and ch and mark(k, m, j):
                            counts["nonzero lengths above c+1"] += 1
                    if n <= 9 and c <= 7 and m <= 4:
                        w = n*c-sum(nu)
                        predicted = hw(f)
                        for B in range(0, w//2+1):
                            if B < (nu[0] if nu else 0):
                                continue
                            t = coefficient(n, c, (B,)+nu if B else ())
                            assert predicted.get(w-2*B, 0) == t, (n, c, B, nu)
                            counts["Weyl comparisons"] += 1
                            counts["Weyl below old bound"] += n > c+2
            partial.cache_clear()
            coeff.cache_clear()
    assert hw(total(8, 2, 2, 2)) == {8: 1, 4: 1, 0: 1}
    for s, v in sorted(counts.items()):
        print(s, v)
    # Formula (1) is only an upper bound above width two.
    upper = G(4, 3)  # k = 3, S_(3) U_0 = 1
    actual = clean(direct(3, 5, (3,)))
    assert sum(upper) == 35 and actual == (1,)
    print("width three at n=3, c=5, upper and actual dimensions", sum(upper), sum(actual))


if __name__ == "__main__":
    run()
