"""Check (27)-(28), including the mixed numerator and the negative Laurent shifts."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb
from pathlib import Path
import sys

from characters3 import digit
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"column-profile"))
from transposed import series, read

assert __debug__


def grouped(n, f, bits, stats):
    q = 1 << bits

    @cache
    def row(d, j):
        if min(d, j) < 0:
            return 0
        if min(d, j) == 0:
            return 1
        return row(d, j-1)+q**j*row(d-1, j)

    @cache
    def ext(d, j):
        if j < 0 or j > d:
            return 0
        return q**comb(j, 2)*row(d-j, j)

    @cache
    def inv(i):
        return (-1)**i*((q**(i+1)-1)//(q-1))

    @cache
    def crossed(N, x, a, b):
        # The returned value is q^x times (28). The Y exponents are a+1,b.
        out = 0
        for i, t, v in product(range(x+1), range(a+2), range(b+1)):
            s, h = a+1-t, b-v
            scalar = ext(f, s-1)*ext(f, h)-ext(f, s)*ext(f, h-1)
            w = N-x+i-a-b+t+v
            out += (inv(i)*inv(t)*inv(v)*q**(x-i)*scalar
                    *ext(f-2, x-i)*row(f-2, w))
        return out

    def total(m, D1, D2):
        out = 0
        for r in range(D2+1):
            for j in range(min(m, D2-r)+1):
                top, low = D1-r-j, D2-r-j
                for v, h in combinations_with_replacement(range(min(m-j, top)+1), 2):
                    x = m-j-h-v
                    if x < 0:
                        continue
                    # GL2 tensor rule for rho=(h,v), sigma=(s,t).
                    for z in range(h-v+1):
                        s, t = top-h+z, low-v-z
                        if t < 0 or s-t < z:
                            continue
                        for u, y in product(range(2), repeat=2):
                            a, b = h-u, v-y
                            if b < 0 or a < b:
                                continue
                            det = (row(f-2, a)*row(f-2, b)
                                   -row(f-2, a+1)*row(f-2, b-1))
                            val = (row(f, r)*ext(f, j)*det
                                   *crossed(n-r-j-a-b, x, s, t))
                            stats['nonzero strip '+str(u+y)] += val != 0
                            out += (-1)**(u+y)*q**(m-x)*val
        return (1-q)*out

    return total


def run(n, f):
    stats = Counter()
    cap = n-2, n-1, n-2
    tab = series(n, f, 2, 1, cap)
    # A bound on digits in the final signed series using the ungrouped factors.
    bound = 16*comb(8*(f+1)+n, n)*comb(n+2, 2)**3
    bits = bound.bit_length()+2
    formula = grouped(n, f, bits, stats)
    for m, h2, h1 in combinations_with_replacement(range(n-1), 3):
        D = n-2-h2, n-2-h1
        result = formula(m, *D)
        # Test all Laurent coefficients, including the non-dominant range.
        for weight in range(-m, n*f+sum(D)+2):
            fitted = digit(result, bits, weight+m+3)
            expected = read(tab, weight, (m,), D)
            assert fitted == expected, (n, f, m, D, weight, fitted, expected)
            stats["Laurent digits"] += 1
            B = weight+2
            if B >= (3 if m else 2) and 2*B+m+h1+h2 <= n*f:
                stats['dominant'] += 1
                stats['positive'] += fitted > 0
        stats['profiles'] += 1
    print(n, f, dict(stats))
    return stats


if __name__ == "__main__":
    result = Counter()
    for n, f in ((3, 4), (4, 3), (5, 5), (6, 4), (7, 5), (8, 6)):
        result.update(run(n, f))
    print("combined", dict(result))
