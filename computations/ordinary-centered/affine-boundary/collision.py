"""Compute the collision ranks on highest-for-x vectors using rational elimination."""
from math import comb
from chart import patterns, gradient, rank

assert __debug__


def check(n, wt):
    words = list(patterns(n, n, wt, True))
    # An alternating basis wedge maps at u=(1,0) to zero unless it contains
    # the constant and every other term has degree < n. In that remaining
    # case its image is a distinct nonzero multiple of a basis wedge.
    surviving = [not any(t[0]) and all(sum(x) < n for x in t) for t in words]
    deriv = [gradient(t, True) for t in words]
    lost = [d for flag, d in zip(surviving, deriv) if not flag]
    l = len(words) - rank(deriv)
    k = len(lost) - rank(lost)
    d = len(wt)
    first = []
    j = 1
    while len(first) < n-3:
        first += [j]*comb(d+j-1, j)
        j += 1
    bound = 2*n-1+sum(first[:n-3])
    if sum(wt) < bound:
        assert l and not k
    print(n, wt, "U", sum(wt), "threshold", bound, "words", len(words),
          "translation kernel", l, "lost", k)


def example(d):
    n = comb(d+3, 3)
    u = sum(k*comb(d+k-1, k) for k in (1, 2, 3))
    assert u == d*comb(d+3, 2) and 3*n-u == comb(d+3, 2) > 4
    assert d+1 <= n-1
    print("full cubic basis", d, "n", n, "U", u,
          "outside two letters", u-u//d)


if __name__ == "__main__":
    for n, wt in [(4, (4, 3)), (4, (4, 4)), (4, (4, 3, 3)), (3, (3, 3)),
                  (5, (5, 5)), (5, (6, 5)), (6, (7, 7)), (7, (8, 8))]:
        check(n, wt)
    for d in (3, 4, 8, 12):
        example(d)
