"""Exact rational assignment of columns to bottom differences using layer means."""
from fractions import Fraction as Q
from math import comb, lcm
from itertools import product


def block(d, t, h):
    m = d-t
    left, used = h, 0
    for j in range(t):
        n = min(left, comb(d-1-j+m-1, m-1)*comb(j+t-1, t-1))
        left -= n
        used += n*j
    assert left == 0
    # Minimal integral rounding grid for the weight ratios.
    # The actual invariant can require a positive multiple.
    x = Q((d-1)*h-used, m)
    y = Q(used, t)
    w = lcm(x.denominator, y.denominator)
    return w, int(x*w), int(y*w)


def budgets(d, r, k, a, late):
    g = d-r
    a += (a+d-1)%2
    c = a+d-2
    b = a+g
    E = 3*d
    # Only budget identities are tested, without source nonvanishing assumptions.
    delta = [a//(r-1)]*(r-1)+[0]
    z = [x-y for x, y in zip(delta, delta[1:])]
    J = 2*a+r*(d-2)+E-sum(delta)
    total = J-late
    # Differences, including one much smaller term.
    dif = [(total//(k*k)) if h != 1 else 0 for h in range(1, k+1)]
    dif[0] = total-sum(i*x for i, x in enumerate(dif, 1))
    assert min(dif) > 0
    rem = z[:]
    chi = dif[:]
    weight = [0]*d
    for h, x in enumerate(dif, 1):
        for t, size in enumerate(z, 1):
            w, A, B = block(d, t, h)
            n = h*x*size//(total*(A-B))
            assert (d-t)*A+t*B == (d-1)*w*h
            assert (A-B)*t >= w*h
            rem[t-1] -= n*(A-B)
            chi[h-1] -= w*n
            weight = [u+n*(A if i < d-t else B) for i, u in enumerate(weight)]
    assert min(rem) >= 0 and min(chi) >= 0 and chi[-1] > 0
    xi = [sum(rem[i:]) for i in range(r)]
    size = sum(h*x for h, x in enumerate(chi, 1))
    assert sum(weight) == (total-size)*(d-1)
    assert all(weight[d-i-1]+x-y == weight[0] for i, (x, y) in enumerate(zip(delta, xi)))
    for m in (0, 3*d, 2*k, size):
        n = b+m+late-J
        e = (d-2)*n+m+late-E+sum(xi)
        assert e+(d-1)*(size-m) == d*(c-weight[0])
    return Q(chi[-1], dif[-1])


if __name__ == "__main__":
    low, count = Q(1), 0
    for d in range(5, 24):
        for r in range(3, d):
            for k, late in product((2, 5, min(20, comb(2*r-2, r-1))), (0, d)):
                low = min(low, budgets(d, r, k, 10**12, late))
                count += 1
    print("allocation profiles", count, "least fraction on final difference %.7f" % low)
