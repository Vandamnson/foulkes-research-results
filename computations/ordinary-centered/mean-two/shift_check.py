"""Test the first-twist recurrence with simultaneous centered increments."""
from collections import Counter
import sys
from edge_moments import incs, shapes

sys.path.insert(0, "../neighboring-tails")
from neighbors import top, times, genuine

assert __debug__


def bracket(j):
    n = abs(j)
    return range(1 - n, n, 2)


def first(rho, m, r, inc):
    # Transpose nu=(rho+1^m) for negative-twist extraction.
    mu = (m,) + tuple(sum(x >= i for x in rho) for i in range(1, rho[0] + 1))
    _, euler = top(mu, r + 1)
    ans = euler.copy()
    if r == 1:
        for M, copies in inc.items():
            length = m + 2 - M - sum(rho)
            coefficient = copies if length >= 0 else -copies
            ans.update(times(Counter({i: coefficient for i in bracket(M)}), bracket(length)))
    assert genuine(ans), (rho, m, r, ans)
    return ans


def test(R):
    tails = multi = identities = nonzero = corrected = 0
    for rho in shapes(R, min(R, 6)):
        if rho[0] < 4:
            continue
        inc = incs(rho)
        tails += 1
        multi += len(inc) >= 2
        corrected += bool(inc)
        for r in range(1, R):
            for m in (R + 2, R + 3):
                a, b, c = (first(rho, t, r, inc) for t in (m - 2, m, m + 2))
                lhs = times(b, (-2, 2))
                a.update(c)
                assert lhs == a and genuine(lhs), (rho, m, r, inc)
                identities += 1
                nonzero += bool(sum(lhs.values()))
    print(R, tails, corrected, multi, identities, nonzero, flush=True)


if __name__ == "__main__":
    print("R tails positive-increments multiple-starts identities nonzero")
    for R in range(4, 9):
        test(R)
