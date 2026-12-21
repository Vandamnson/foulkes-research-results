"""Class scalars on all small types, exact twists and simplex normalization."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import permutations, product
from math import comb, factorial, prod


def parts(j, cap):
    if j == 0:
        yield ()
    for i in range(min(j, cap), 0, -1):
        for v in parts(j-i, i):
            yield (i,)+v


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


@cache
def character(rho, cycles):
    # Coefficient of the shifted weight in Vandermonde times power sums.
    r = len(rho)
    poly = Counter({(0,)*r:1})
    for l in cycles:
        nxt = Counter()
        for v, c in poly.items():
            for i in range(r):
                if v[i]+l <= rho[i]+r-i-1:
                    nxt[v[:i]+(v[i]+l,)+v[i+1:]] += c
        poly = nxt
    return sum(sign(p)*poly[tuple(x-i+p[i] for i, x in enumerate(rho))]
               for p in permutations(range(r)))


def class_size(cycles):
    return factorial(sum(cycles))//prod(l**u*factorial(u) for l, u in Counter(cycles).items())


def scalar(rho, factors):
    j = sum(rho)
    value = sum(class_size(c)*character(rho, c)*prod(factors[l] for l in c)
                for c in parts(j, j))
    return Q(value, character(rho, (1,)*j))


def complete(x, k):
    a = [1]+[0]*k
    for u in x:
        for i in range(1, k+1):
            a[i] += u*a[i-1]
    return a[-1]


def hook(rho, alphabet):
    return prod(Q(alphabet+j-i, v-j+sum(u>j for u in rho[i+1:]))
                for i, v in enumerate(rho) for j in range(v))


def baseline(j, r, D):
    c = comb(D+r-1, r-1)
    weights = {l:Q(1, c**(l-1)) for l in range(1, j+1)}
    count = 0
    for rho in parts(j, j):
        dim = character(rho, (1,)*j)
        v = scalar(rho, weights)
        assert v == Q(factorial(j)*hook(rho, c), dim*c**j)
        assert v > 0
        count += 1
    return count


def check(j, D, offset, t, chi):
    # Clear the common exponential centering, which cancels from both
    # sides. The fixed site has content mu + offset and degree D-offset.
    x = (Q(11, 10), Q(10, 11), Q(1), Q(6, 7))
    H = complete(x, D)
    p = complete(x, D-offset)/H
    q = p-sum(u*v**(-offset) for u, v in zip(t, x))
    assert p > 0 and q > 0
    g = {l:complete(tuple(u**l for u in x), D-offset)/H**l for l in range(2, j+1)}
    ref = {1:Q(1), **{l:v/p**l for l, v in g.items()}}
    perturbed = {1:Q(1), **{l:v/q**l for l, v in g.items()}}
    raw = {1:q, **g}
    for rho in chi:
        a, b = scalar(rho, ref), scalar(rho, perturbed)
        assert a > 0 and b > 0
        assert scalar(rho, raw)/(p**j*a) == (q/p)**j*b/a
    return len(chi)


def simplex(n, s, D, parity):
    # For equal upper letters and lower determinant type, every K_i=mu.
    # The simplex restores exactly the cycle types with support at most N.
    N = n-s
    H = comb(D+s-1, s-1)
    coef = Q(0)
    tail = Q(0)
    for c in parts(n, n):
        moved = tuple(l for l in c if l > 1)
        f = sum(moved)
        x = (-1)**(parity*(n-len(c)))*Q(H**len(c), factorial(n))
        if f > N:
            tail += x*class_size(c)
            continue
        rem = moved+(1,)*(N-f)
        # Integral of (1-y)^(N-f) over the s-simplex.
        integral = Q(factorial(N-f), factorial(n-f))
        assert Q(factorial(n), factorial(N))*integral*class_size(rem) == class_size(c)
        coef += x*class_size(c)
    target = comb(H, n) if parity else comb(H+n-1, n)
    assert coef+tail == target
    return int(tail != 0)


if __name__ == "__main__":
    dims = ratios = profiles = tails = 0
    for j in range(1, 7):
        for r, D in ((3, 4), (4, 6), (5, 8)):
            dims += baseline(j, r, D)
        chi = list(parts(j, j))
        for D, offset, c in product((7, 10), (-2, -1, 0, 1, 2), (0, 1, 2)):
            t = tuple(Q(c*k, 125) for k in (1, 2, 3, 4))
            ratios += check(j, D, offset, t, chi)
    for s, D, parity in product((3, 4, 5), (2, 4, 7), (0, 1)):
        for n in range(s+1, 17):
            tails += simplex(n, s, D, parity)
            profiles += 1
    print("Class scalars against hook dimensions, exact ratios after fixed factors:", dims, ratios)
    print("Full cycle and simplex comparisons, nonzero discarded tails:", profiles, tails)
