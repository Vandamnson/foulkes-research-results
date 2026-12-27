"""Rational tests of the polarization, norm ratios and sufficient thresholds."""
from fractions import Fraction as Q
from math import comb, perm

assert __debug__


def norm(a, b, j):
    return sum(Q(comb(j, r)**2, comb(a, r)*comb(b, j-r)) for r in range(j+1))


def squared(n, c, v, j):
    w = c-n+1+v
    return Q(perm(w, j)*perm(v, j), perm(c+1, j)*perm(n, j))


def check_metric(n, c):
    count = pairs = 0
    for v in range(n):
        w = c-n+1+v
        for j in range(v+1):
            # Expand the j bracket positions in the output. All j must go
            # to the first of the two receiving sets.
            f = Q(comb(c+1-j, w-j), comb(c+1, w))
            ratio = f**2*norm(w, n, j)/norm(c+1, v, j)
            assert ratio == squared(n, c, v, j) > 0
            count += 1
            for r in range(1, n-v):
                for s in range(r+1):
                    bound = comb(v+r, r)
                    assert squared(n, c, v+r, j+s) <= bound**2*ratio
                    pairs += 1
    print("n", n, "c", c, "singular values", count, "ratios", pairs)


def error(n, p):
    t = Q(n, n-p-1)
    return sum((r+1)*(r+3)*t**r*comb(2*p, r) for r in range(1, p+1))/(n-2)


def threshold(p):
    # For c=n the summands decrease with n.
    lo = 2*p+3
    hi = 7*(p+1)*(p+3)*9**p+3
    while hi-lo > 1:
        m = (lo+hi)//2
        if error(m, p) < Q(1, 7):
            hi = m
        else:
            lo = m
    assert hi >= 2*p+4 and error(hi, p) < Q(1, 7)
    assert hi == 2*p+4 or error(hi-1, p) >= Q(1, 7)
    print("p", p, "sufficient n by (20)", hi)


if __name__ == "__main__":
    for n in (4, 7, 12, 18):
        for c in (n, n+1, 3*n):
            check_metric(n, c)
    for p in range(9):
        threshold(p)
