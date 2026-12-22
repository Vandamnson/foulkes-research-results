"""Check complementary subsets at every Laurent power of the balance variable."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from functools import cache
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"two-boundaries"))
from pairs import schur, groups
from strips import parts, principal, transpose
assert __debug__


def plus(a, b, f=1):
    c = a.copy()
    for j, t in b.items():
        c[j] = c.get(j, 0)+f*t
    return {k: v for k, v in c.items() if v}


def times(a, b):
    out = defaultdict(int)
    for i, x in a.items():
        for j, y in b.items():
            out[i+j] += x*y
    return dict(out)


@cache
def complete(n, q):
    if n < 0:
        return {}
    if n == 0:
        return {0: Q(1)}
    # Power sums of (z A + A/z | A + A).
    v = {}
    for k in range(1, n+1):
        w = Q(1, n)/(1-q**k)
        v = plus(v, times({k: w, -k: w, 0: 2*w*(-1)**(k-1)}, complete(n-k, q)))
    return v


@cache
def value(p, q):
    @cache
    def det(cols):
        if not cols:
            return {0: Q(1)}
        row = len(p)-len(cols)
        v = {}
        for k, j in enumerate(cols):
            v = plus(v, times(complete(p[row]-row+j, q), det(cols[:k]+cols[k+1:])),
                     (-1)**k)
        return v
    z = det(tuple(range(len(p))))
    assert min(z.values()) > 0
    assert all(z.get(-k) == v for k, v in z.items())
    assert sum(k*v for k, v in z.items()) == 0
    return z


def direct(letters, even, q, cap):
    # Parity of the empty subset is exterior if even is False.
    out = {(0, 0): 1}
    for i, j in product(range(2), repeat=2):
        ordinary = even == ((i+j)%2 == 0)
        for a in letters:
            v = defaultdict(int)
            for (d, w), t in out.items():
                for k in range(cap-d+1):
                    row = (k,) if k else ()
                    v[d+k, w+k*(1-i-j)] += t*a**k*principal(row if ordinary else transpose(row), q)
            out = v
    return out


def projected(letters, even, q, cap):
    out = defaultdict(int)
    for d in range(cap+1):
        for p in parts(d):
            if len(p) > len(letters):
                continue
            s = schur(p, letters)
            for w, z in value(p if even else transpose(p), q).items():
                out[d, w] += s*z
    return out


if __name__ == "__main__":
    for q in (Q(1, 2), Q(7, 9)):
        for even in (False, True):
            cases = 0
            for i,j,letters in groups((1, 2), (3, 5), 3):
                cap = 9
                A = direct(letters, even, q, cap)
                assert A == projected(letters, even, q, cap)
                # Restore the power for k-R, including the central boundary degree.
                assert all((i+j)*d >= w for d, w in A)
                cases += len(A)
            print(q, "empty ordinary", even, "coefficients", cases)
        for d in range(11):
            for p in parts(d):
                value(p, q)
    print("positive symmetric Laurent polynomials", value.cache_info().currsize)
    for p in [(8,), (1,)*8, (5, 2, 1), (4, 4)]:
        poly = value(p, Q(7, 9))
        for z in (Q(1), Q(5, 4)):
            m = sum(v*z**w for w, v in poly.items())
            e = sum(w*v*z**w for w, v in poly.items())/m
            variance = sum(w*w*v*z**w for w, v in poly.items())/m-e*e
            print("shape", p, "z", z, "mean %.6f variance %.6f" % (e, variance))
