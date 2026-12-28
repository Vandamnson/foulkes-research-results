"""Exact Gaussian coefficients in all finite intervals left in Proof.md."""
from math import comb
import narrow
import remote


def limits():
    hi = {n: 3*narrow.threshold(n) + 1 - n for n in range(5, 9)}
    for n in range(9, 96):
        hi[n] = remote.threshold(n) - n - 1
    return hi


def run(hi):
    failures, ties = {}, {}
    rectangles = comparisons = 0
    rows = [[1] for n in range(max(hi) + 1)]
    for p in range(1, max(hi.values()) + 1):
        last = max(n for n in hi if hi[n] >= p)
        for n in range(1, last + 1):
            # G(n,p) = G(n-1,p) + q^n G(n,p-1).
            coeff = [0]*n + rows[n]
            for i, v in enumerate(rows[n-1]):
                coeff[i] += v
            rows[n] = coeff
            if n < 5 or n > p or p > hi[n]:
                continue
            assert coeff == coeff[::-1] and sum(coeff) == comb(n+p, n)
            # Independently check the defining product step.
            assert [u - v for u, v in zip(coeff + [0]*n, [0]*n + coeff)] == [
                u - v for u, v in zip(rows[n-1] + [0]*(p+n), [0]*(p+n) + rows[n-1])]
            rectangles += 1
            for j in range(n*p % 2, (n+p)//2 - 1, 2):
                assert 2*j + 4 <= n+p
                comparisons += 1
                i = (n*p-j)//2
                delta = 2*coeff[i-1] - coeff[i-2] - coeff[i]
                if delta < 0:
                    failures.setdefault((n, p), []).append(j)
                if delta == 0:
                    ties.setdefault((n, p), []).append(j)
    return rectangles, comparisons, failures, ties


if __name__ == "__main__":
    stats = run(limits())
    print(f"{stats[0]} rectangles, {stats[1]} comparisons")
    for label, group in zip(("decrease", "equality"), stats[2:]):
        print(label, sum(map(len, group.values())))
        for (n, p), js in sorted(group.items()):
            print(n, p, *js)
        assert all(n <= 8 and p <= 24 for n, p in group)
