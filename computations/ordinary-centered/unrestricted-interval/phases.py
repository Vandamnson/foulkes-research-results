"""Large log weights. Retained scalar lines detect all phases."""
from collections import Counter
from itertools import product
from math import log1p, exp, cos, pi
assert __debug__


def lines(W, X, later, signed):
    # Integral grid for the progressions. The bit prices have |v| >= W.
    cut = int(X*log1p(W))
    rows = []
    def add(start, log_weight, tail):
        for v in range(start, start+X+1):
            f = log_weight-v/X
            rows.append(((v, 1)+tail, f))
    zeros = (0,)*(len(later)+len(signed))
    add(W*X, W, zeros)
    for i, b in enumerate(later):
        e = tuple(int(j == i) for j in range(len(zeros)))
        add(X*max(W-b, 0), W-b, e)
    for i, b in enumerate(signed, len(later)):
        e = tuple((1 if b < 0 else -1)*int(j == i) for j in range(len(zeros)))
        add(cut+X+1, W-abs(b), e)
    return rows, cut


def check():
    stats = Counter()
    for W in (8, 45, 500, 5000):
        for X in (2, 5):
            later = (W//2, W+2)
            signed = (W+1, -W-3)
            rows, cut = lines(W, X, later, signed)
            assert len({v for v, f in rows}) == len(rows)
            for v, f in rows:
                assert -10-log1p(W) <= f <= 0
                if any(v[-2:]):
                    assert v[0] > cut
                if v[0] > cut and any(v[-2:]):
                    stats["kept symmetric sites"] += 1
                stats["controlled real log weights"] += 1
            # The first two scalar exponents differ by one. For a zero phase
            # this forces the scalar and count phases to vanish modulo q.
            for q in (2, 3, 4):
                sample = [rows[j] for j in (0, 1, X+1, 2*(X+1), 3*(X+1), 4*(X+1))]
                for p in product(range(q), repeat=6):
                    roots = [sum(x*y for x, y in zip(v, p))%q for v, _ in sample]
                    assert any(roots) == any(p)
                    if any(p):
                        loss = sum(exp(-abs(f))*(1-cos(2*pi*l/q))
                                   for (_, f), l in zip(sample, roots))
                        assert loss > 0
                        stats["nonzero phase tests"] += 1
                    if any(p) and not any(roots[:4]):
                        stats["blind without symmetric lines"] += 1
    assert min(stats.values()) > 0
    for k, v in sorted(stats.items()):
        print(k, v)


if __name__ == "__main__":
    check()
