"""Elementary checks for Cover.md, with exact integer arithmetic."""
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod, gcd
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "dual-count"))
from small import centered, ordinary, det
import small
sys.path.insert(0, str(ROOT / "omission-count"))
import newton


def check_newton():
    n = 0
    for k, high in [(1, 8), (2, 8), (3, 4), (4, 4)]:
        for i in range(1, high+1):
            for w in [9, 10]:
                assert newton.low(i, k, w) == small.low(i, k, w)
                n += 1
    print("Small symmetric and exterior character cross-checks", n)
    small.low = newton.low


def wedges(u, h):
    # u_0,...,u_{u-2} are a basis, u_{u-1} is minus their sum.
    labels = range(u)
    basis = list(combinations(range(u-1), h))
    for I in combinations(labels, h):
        v = {}
        for j, J in enumerate(basis):
            value = det([[int(i == t) - int(i == u-1) for i in I] for t in J])
            if value:
                v[j] = value
        yield set(I), v


def tensor_wedges(u, heights, k):
    choices = [list(wedges(u, h)) for h in heights]
    for r in product(*choices):
        if any(sum(i not in I for I, _ in r) < k for i in range(u)):
            continue
        v = {(): 1}
        for _, t in r:
            v = {key + (j,): x*y for key, x in v.items() for j, y in t.items()}
        yield v


def rank(rows, n):
    pivots = {}
    for v in rows:
        while v:
            key = min(v)
            if key not in pivots:
                pivots[key] = v
                break
            w = pivots[key]
            a, b = w[key], v[key]
            v = {j: a*v.get(j, 0) - b*w.get(j, 0) for j in v.keys() | w.keys()}
            c = gcd(*v.values()) or 1
            v = {j: x//c for j, x in v.items() if x}
        if len(pivots) == n:
            break
    return len(pivots)


def check_spanning():
    total = good = 0
    for u, max_g in [(1, 4), (2, 6), (3, 5), (4, 4), (5, 3)]:
        for g in range(1, max_g+1):
            for heights in combinations_with_replacement(range(u), g):
                size = prod(comb(u-1, h) for h in heights)
                for k in range(1, g+1):
                    actual = rank(tensor_wedges(u, heights, k), size)
                    predicted = g >= sum(heights[:k]) + k
                    assert (actual == size) == predicted, (u, heights, k, actual)
                    total += 1
                    good += predicted
    print("Coordinate wedge ranks", total, "full", good, "proper", total-good)


def check_exchange():
    def minor(J):
        return det([[cols[i][t] for i in J] for t in range(len(J))])
    count = 0
    # All ordered pairs of sets of heights up through five in one matrix.
    # The final column is dependent and the others are Vandermonde columns.
    cols = [[i**t for t in range(5)] for i in range(1, 7)]
    cols.append([-sum(row) for row in zip(*cols)])
    for h in range(1, 6):
        for l in range(1, h+1):
            for J in combinations(range(7), h):
                for I in combinations(range(7), l):
                    for d, x in enumerate(I):
                        rhs = sum(minor(J[:s]+(x,)+J[s+1:]) *
                                  minor(I[:d]+(t,)+I[d+1:]) for s, t in enumerate(J))
                        assert minor(J)*minor(I) == rhs
                        count += 1
    print("Determinant exchanges", count)


def old_height(a, b, c, k):
    # Compare just the sufficient tests in Height.md, sections 3 to 6.
    H = c[0]
    if any(H >= p-1+k*(v+1) for p, v in enumerate(c, 1) if p >= 2):
        return True
    B = sum(c[a:]) + k
    if B <= len(c) and c[B-1] > B:
        return True
    for g in range(2*k, H+k):
        hsum = sum(c[H+k-g:H+k])
        if k*hsum < g*(g-(k if b >= a+2 else 2*k-1)):
            return True
    return False


def check_coefficients():
    count = pos = extra = 0
    examples = {}
    # Tail heights between 2 and a-1. Generate the first a columns in
    # four different patterns, and allow any last k columns in range.
    for a in range(4, 12):
        for b in range(a+1, a+4):
            for k in range(1, 5):
                for H in range(2, a):
                    for rev in combinations_with_replacement(range(1, H+1), k):
                        if H <= sum(rev) + k*(b == a+1):
                            continue
                        h = rev[-1]
                        for t in sorted({1, a//2, a-1, a}):
                            c = (H,)*t + (h,)*(a-t) + rev[::-1]
                            if H == h and t != a:
                                continue
                            rho = tuple(sum(x >= i for x in c) for i in range(1, H+1))
                            if sum(rho) + rho[0] > a*b:
                                continue
                            S = ordinary(a, b, rho)
                            I = centered(a, rho)
                            T = ordinary(b, a, rho)
                            assert 0 <= S <= I <= T, (a, b, rho, S, I, T)
                            count += 1
                            pos += S > 0
                            if not old_height(a, b, c, k):
                                extra += 1
                                if k >= 2 and S > 0:
                                    examples.setdefault((k, min(b-a, 2)),
                                                        (a, b, rho, S, I, T))
    print("Character comparisons", count, "positive source", pos,
          "beyond Height.md tests", extra)
    print("Samples beyond those tests in order a, b, rho, S, unrestricted, T")
    for key in sorted(examples):
        print(*examples[key])


if __name__ == "__main__":
    assert __debug__, "Enable assertions"
    check_spanning()
    check_exchange()
    check_newton()
    check_coefficients()
