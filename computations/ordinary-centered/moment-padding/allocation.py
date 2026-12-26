"""Rounding on both row lists, defect and central character accounting."""
from math import comb, gcd
from random import Random


def diffs(x):
    return [a-b for a, b in zip(x, x[1:]+[0])]


def parts(d):
    return [sum(d[i:]) for i in range(len(d))]


def divide(weight, n, rng):
    cuts = sorted(rng.sample(range(1, weight), n-1))
    return sorted([b-a for a, b in zip([0]+cuts, cuts+[weight])], reverse=True)


def check(rng, h):
    m = rng.randint(4, 7)
    t = m+rng.randrange(1, 4)
    f = rng.randint(150, 350)
    g = f-t
    d, s = m+g, m+g-1
    a = 10**16+rng.randrange(10000)
    a += 1-(a+d)%2
    p, b = a+d, a+g
    k = rng.randint(2, 6)
    L, H = rng.randrange(1000), rng.randrange(1000)
    I = H+(rng.randrange(a//5, 4*a//5) if h else 0)
    # A residual of n sites with total initial row degrees x and y.
    x = rng.randrange(1000)
    y = rng.randrange(1000) if h else 0
    n = (x+y+L+H)//2
    p0, p2 = rng.randrange(50), rng.randrange(7)
    phi = x+y+L+H-n
    D = a+phi-p0+p2-I
    B = t*p-m*a-I+D
    assert d*b+I-D+B == f*p
    bot = sorted([B//(t-1)+int(i < B%(t-1)) for i in range(t-1)], reverse=True)+[0]
    assert bot[0] < 9*a//10
    gamma, nu = divide(D-L, k, rng), divide(I-H, h, rng) if h else []
    C = s*sum(gamma)+(s+2)*sum(nu)
    assert f*bot[0] < C
    pay = [0]*t
    used = []
    # Numerical grid of allowed widths and core differences. No occurrence
    # statement at these particular small widths is assumed.
    for q, label in [(s, gamma), (s+2, nu)]:
        cost = [0]*len(label)
        for l, part in enumerate(diffs(label), 1):
            for j, z in enumerate(diffs(bot)[:-1], 1):
                w = (f-j)//gcd(q*l, f-j)*rng.randint(1, 9)
                u = q*l*w//(f-j)
                a0 = (z*q*l*part)//(C*u)
                cost[l-1] += w*a0
                pay[j-1] += u*a0
        for x0, y0 in zip(cost, diffs(label)):
            assert x0*C <= y0*f*bot[0]
        used.append(sum(parts(cost)))
    assert all(x0 <= y0 for x0, y0 in zip(pay, diffs(bot)))
    B0 = sum(parts(pay))
    assert (s*used[0]+(s+2)*used[1]+B0)%f == 0
    assert 0 <= B-B0 < 9*(k+h)*t*t*(s+2)*(k+h)
    # Reserved lists, leading degrees and two interpolations.
    Q = comb(k, 2)*f+3*f*(f-1)+h*k*f*f
    T0 = Q-(k+h)*f+g+p0-p2
    assert f*f <= T0 <= f+s*comb(f, 2)
    assert phi+Q-(k+h)*f-T0 == I+D-b
    mixed = h*k*f*f
    x += 2*(Q-mixed)+mixed-k*f
    y += mixed-h*f
    sites = n+Q+T0
    assert sites == b+x+y+H+L-I-D
    core = d*sites+y+H-x-L+B-B0
    chi = sum(gamma)-used[0]
    theta = sum(nu)-used[1]
    assert core+s*(chi-x)+(s+2)*(theta-y) == f*p-s*used[0]-(s+2)*used[1]-B0
    z = a//(f*500)
    if h:
        z += (chi-x-z)%f
        assert (core+s*z+(s+2)*(theta-y))%f == 0
    else:
        assert y == theta == 0
    assert (core+s*z+(s+2)*(theta-y)+s*(chi-x-z))%f == 0
    return gcd(s, f)>1


if __name__ == "__main__":
    rng = Random(823)
    for h in [0, 1, 4]:
        print("second rows", h, "grids", 2000, "noncoprime", sum(check(rng, h) for i in range(2000)))
