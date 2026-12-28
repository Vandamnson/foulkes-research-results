"""Exact tail bound for narrow rectangles. See Proof.md, Section 5."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, lcm


def times_linear(poly, a, b):
    out = [F(0)] * (len(poly) + 1)
    for i, v in enumerate(poly):
        out[i] += a * v
        out[i + 1] += b * v
    return out


def value(poly, x):
    ans = F(0)
    for a in reversed(poly):
        ans = ans * x + a
    return ans


def polynomial_part(n):
    # At q=1 write H(q) = (1-q)^(2-n) / prod_h [h]_q.
    d = n - 3
    den = [1] + [0] * d
    for h in range(1, n + 1):
        den = [sum((-1)**j * comb(h, j + 1) * den[i - j]
                   for j in range(i + 1)) for i in range(d + 1)]
    inv = [F(1, den[0])]
    for i in range(1, d + 1):
        inv.append(-sum(den[j] * inv[i - j] for j in range(1, i + 1)) / den[0])
    out = [F(0)] * (d + 1)
    choose = [F(1)]
    for i in range(d + 1):
        for j, v in enumerate(choose):
            out[j] += v * inv[d - i] / factorial(i)
        choose = times_linear(choose, i + 1, 1)
    return out


def envelope(n, poly):
    period = lcm(*range(1, n + 1))
    r = n // 2 - 1
    seq = [1, -2, 1] + [0] * ((r + 2) * period - 3)
    for h in range(1, n + 1):
        for i in range(h, len(seq)):
            seq[i] += seq[i - h]
    bound = [F(0)] * (r + 1)
    for j in range(period):
        nodes = [j + i * period for i in range(r + 2)]
        ys = [seq[v] - value(poly, v) for v in nodes]
        coeffs = [F(0)] * (r + 1)
        basis = [F(1)]
        for i in range(r + 1):
            for h, v in enumerate(basis):
                coeffs[h] += v * ys[0] / (factorial(i) * period**i)
            basis = times_linear(basis, -nodes[i], 1)
            ys = [b - a for a, b in zip(ys, ys[1:])]
        assert ys == [0]
        bound = [max(x, abs(y)) for x, y in zip(bound, coeffs)]
    return bound


def difference(values, i, j):
    return sum(comb(i, r) * comb(j, s) * (-1)**(i + j - r - s) * values[r][s]
               for r in range(i + 1) for s in range(j + 1))


def threshold(n):
    poly = polynomial_part(n)
    bound = envelope(n, poly)
    parts = [(i, sum(a)) for i in range((n + 1) // 2)
             for a in combinations(range(1, n + 1), i)]

    def lower(x, y):
        p = 2*x + y + 4 - n
        K = F(n*p - x, 2)
        base = -sum((-1)**i * value(poly, K - i*p - s) for i, s in parts)
        return base - sum(value(bound, K - i*p - s) for i, s in parts)

    def valid(x, y):
        p = 2*x + y + 4 - n
        if p < n:
            return False
        if min(n*p - x - 2*i*p - 2*s for i, s in parts) < 0:
            return False
        values = [[lower(x+i, y+j) for j in range(n-2)] for i in range(n-2)]
        return values[0][0] > 0 and all(difference(values, i, j) >= 0
                   for i in range(n-2) for j in range(n-2-i))

    t = 16
    while not (valid(t, 0) and valid(0, t)):
        t *= 2
        assert t < 4096
    return t


if __name__ == "__main__":
    for n in range(5, 9):
        t = threshold(n)
        print(f"n={n}, threshold x or y >= {t}, sufficient to check p <= {3*t + 1 - n}")
