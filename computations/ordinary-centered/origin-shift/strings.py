"""Compare Pascal minors with factored determinants at all legal string indices."""
from math import comb, factorial, prod

assert __debug__


def determinant(a):
    b = [row.copy() for row in a]
    d = 1
    for i in range(len(b)-1):
        pivot = b[i][i]
        assert pivot
        for j in range(i+1, len(b)):
            for l in range(i+1, len(b)):
                x = pivot*b[j][l]-b[j][i]*b[i][l]
                assert x % d == 0
                b[j][l] = x//d
        d = pivot
    return b[-1][-1]


def test(c):
    count = minors = short = 0
    seen = set()
    for T in range(1, c+1):
        h = 2*T-c-1
        for D in range(T, c+1):
            for m in range(1, D+1):
                L = D+m
                for B in range(m, D+1):
                    if D+B+m+c >= 3*T:
                        continue
                    assert L-h <= T-B and h >= m and L-h < T
                    count += 1
                    for j in range(m+1):
                        end = min(c, L-j)
                        n = end-T+1
                        assert end >= D and 1 <= n <= T-h
                        if (h, T, j, n) in seen:
                            continue
                        seen.add((h, T, j, n))
                        a = [[comb(t-j, s-j) for t in range(T, T+n)]
                             for s in range(h, h+n)]
                        d = determinant(a)
                        denominator = prod(factorial(h-j+l)//factorial(h-j)
                                           for l in range(n))
                        factors = prod(comb(t-j, h-j) for t in range(T, T+n))
                        vandermonde = prod(factorial(l) for l in range(n))
                        assert d > 0 and d*denominator == factors*vandermonde
                        minors += 1
                        short += n < T-h
    print("cap", c, "profiles", count, "distinct parameter lists", minors,
          "with fewer columns than rows", short)
    return count, minors


if __name__ == "__main__":
    cases = [test(c) for c in range(3, 37)]
    print("total profiles and minors", tuple(map(sum, zip(*cases))))
