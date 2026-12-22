"""Compute the first gain directly on both sides of the odd cuts."""
from math import comb
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"deficit-strips"))
from levels import N, series
assert __debug__


def check(a, b, j, h):
    assert max(h) <= a-2 and tuple(sorted(h, reverse=True)) == h
    mu = h[j:]
    beta = lambda n: tuple(n-2-x for x in reversed(h[:j]))
    R = lambda n: n-sum(mu)-sum(beta(n))
    def H(n):
        return j+N(mu)+N(beta(n))+comb(R(n), 2)+(beta(n)[0] if j == 1 else 0)
    def index(n):
        v = {w: n-sum(h[w:])-sum(n-2-i for i in h[:w])
             for w in range(1, len(h)+1, 2)}
        return max(v, key=v.get)
    assert R(b) > 0 and index(b) == j
    first = H(a+1 if j == 1 else b)
    start, end = len(h), min(max(first+8, max(H(n) for n in range(a+1, b+1))+3), (a*b-sum(h))//2)
    assert start < first < end and R(b)**2 >= first
    rows = []
    for n in range(a, b+1):
        value = series(n, a+b-n, j, len(mu), j, end-j+sum(mu))
        row = [value(mu, beta(n), B) for B in range(start, end+1)]
        assert min(row) >= 0
        if rows:
            diff = [x-y for x, y in zip(row, rows[-1])]
            assert all((v == 0 if B < H(n) else v == 1 if B == H(n) else v > 0)
                       for B, v in enumerate(diff, start))
        rows.append(row)
        value = None
    diff = [x-y for x, y in zip(rows[-1], rows[0])]
    hit = start+next(i for i, x in enumerate(diff) if x)
    assert hit == first and diff[hit-start] == 1 and min(diff[hit-start:]) == 1
    print("a b j", a, b, j, "h", h, "steps", [H(n) for n in range(a+1, b+1)],
          "B range", start, end, "first", hit, "S", rows[0][hit-start],
          "gains", diff[hit-start:], flush=True)


if __name__ == "__main__":
    for case in [(12, 13, 1, (10, 3, 2, 1)), (14, 16, 1, (11, 3, 2, 1, 1)),
                 (14, 15, 3, (12, 11, 10, 2, 1)), (16, 18, 3, (14, 13, 12, 1, 1)),
                 (16, 17, 3, (13, 13, 12, 2, 1))]:
        check(*case)
