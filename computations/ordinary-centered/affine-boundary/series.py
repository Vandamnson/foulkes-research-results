"""Compare the ordered derivatives in (10) with (12) through (16), over Q."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial as fac, perm, prod

assert __debug__


def parts(m, d):
    if m == 1:
        yield (d,)
        return
    for k in range(d + 1):
        for p in parts(m - 1, d - k):
            yield (k,) + p


def subsets(indices):
    for bits in product((0, 1), repeat=len(indices)):
        yield tuple(j for j, bit in zip(indices, bits) if bit)


def ordered(n, c, h, gamma, alpha):
    # R_0 = z_0^c z^gamma, scalar transverse direction 1.
    # Apply (10) then A_h. The full derivative count is n-1.
    d = (c,) + gamma
    take = (n-1-sum(alpha),) + alpha
    out = tuple(x-y for x, y in zip(d, take))
    total = 0
    for K in subsets([j for j in range(n) if j != h and take[j]]):
        r = len(K)
        ways = fac(n-1-r) // prod(fac(take[j]-(j in K)) for j in range(n))
        euler = prod(c-out[j] for j in range(n) if j not in K)
        total += (-1)**r * perm(n, r) * ways * euler
    return total * prod(perm(x, y) for x, y in zip(d, take))


def series(n, c, h, gamma, alpha):
    u = sum(alpha)
    constant = Q((n-1-u)*perm(c, n-1-u)*perm(n, u+1), n)
    answer = Q()
    # eta accounts for the quotient series, v for Phi exp(tX).
    for eta in product(*(range(r+1) for r in alpha)):
        v = tuple(r-e for r, e in zip(alpha, eta))
        value = Q(1)
        for d, j, e in zip(gamma, v, eta):
            phi = Q(comb(d, j))
            if j:
                phi -= Q(comb(d, j-1)*(d-j+1), c-d+j)
            value *= phi * Q(perm(d-j, e), prod(c-d+j+k for k in range(1, e+1)))
            value *= c-d+j+e
        l = sum(e > 0 and j != h for j, e in enumerate(eta, 1))
        if h:
            coeff = Q((-1)**(l+1)*(l+1), (n-1)*comb(n-2, l))
        else:
            coeff = Q((-1)**l, comb(n-1, l))
        answer += value*coeff
    return constant*answer


def check(n, c, cutoff):
    cases = nonzero = 0
    for degree in range(cutoff+1):
        for gamma in parts(n-1, degree):
            if max(gamma) >= c:
                continue
            for alpha in product(*(range(d+1) for d in gamma)):
                if sum(alpha) >= n-1:
                    continue
                for h in range(n):
                    left = ordered(n, c, h, gamma, alpha)
                    right = series(n, c, h, gamma, alpha)
                    assert left == right, (n, c, h, gamma, alpha, left, right)
                    nonzero += bool(left)
                    cases += 1
    print(n, c, "low degree <=", cutoff, "equalities", cases, "nonzero", nonzero)


if __name__ == "__main__":
    for args in [(3, 3, 3), (4, 5, 4), (5, 5, 5), (6, 9, 4), (8, 8, 3)]:
        check(*args)
