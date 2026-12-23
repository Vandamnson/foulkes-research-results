"""Exact determinant counts and the Gaussian scale for both signs."""
from functools import cache
from itertools import combinations_with_replacement, permutations
from math import comb, log, exp, pi, lgamma


def measurement(j, eps, indices):
    r = comb(2*j-1, j)
    alphas = [tuple(w.count(i) for i in range(j))
              for w in combinations_with_replacement(range(j), j)]
    assert len(alphas) == r

    @cache
    def wt(n, x):
        # Newton recurrence for products of (1 - eps t z^alpha)^(-eps).
        if x[-1] < 0:
            return 0
        if n <= 1:
            assert sum(x) == j*n
            return 1
        total = 0
        for alpha in alphas:
            for k in range(1, n+1):
                y = tuple(a-k*b for a, b in zip(x, alpha))
                if min(y) < 0:
                    break
                total += (eps**(k-1))*wt(n-k, tuple(sorted(y, reverse=True)))
        assert total >= 0 and total % n == 0
        return total//n

    signs = [(tuple(p[i]-i for i in range(j)),
              (-1)**sum(a>b for i, a in enumerate(p) for b in p[i+1:]))
             for p in permutations(range(j))]

    def multiplicity(n, label):
        return sum(sign*wt(n, tuple(sorted((x+y for x, y in zip(label, shift)),reverse=True)))
                   for shift, sign in signs)

    for n in indices:
        scalar = multiplicity(n, (n,)*j)
        adj = multiplicity(n, (n+1,) + (n,)*(j-2) + (n-1,))
        assert adj >= 0 and scalar >= 0
        central = wt(n, (n,)*j)
        assert scalar + (j-1)*adj <= central
        # J via the Gaussian Vandermonde integral, obtained using monic
        # Hermite polynomials. The trace direction has coefficient j.
        mu = n/r
        L = n*(1+eps*mu)
        log_J = (.5*log(j)-.5*j*log(2*pi)+sum(lgamma(k+1) for k in range(1,j))
                 -.5*(j*j-1)*log(2*j/(j+1))-.5*j*j*log(L))
        log_E = -n*log(mu)+(eps*r+n)*log(1+eps*mu)
        inverse = exp(-log_E-log_J)
        print(f"{eps:+d} {j:2d} {n:2d} {scalar:14d} {adj:14d} "
              f"{scalar*inverse:9.5f} {(scalar+adj)*inverse/(j*j):9.5f}")
    wt.cache_clear()


if __name__ == "__main__":
    print("sign j  N      det count adjoint count     det/EJ   End/(j^2 EJ)")
    for d, samples in [(3,[3,4,5]), (4,[10,12,14,16]), (5,[9,10,11,12,13,14,15,16])]:
        for sign in [-1,1]:
            measurement(d,sign,samples)
