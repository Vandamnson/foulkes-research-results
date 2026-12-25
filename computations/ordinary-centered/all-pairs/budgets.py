"""Test fixed-dimensional exponents and the joint degrees across higher profiles."""
from math import comb
from random import Random
rng = Random(10023)


def B(t):
    return comb(2*t, t+1)


def V(t, k):
    return sum(comb(k, i)*comb(2*t-2+i, t-1+i) for i in range(0, k+1, 2))


margins = []
for d in range(3, 25):
    for r in range(2, d):
        for k in range(3, 35):
            m = comb(k, 2)
            if m >= B(d):
                break
            assert B(d)-(k+1)//2 >= B(r)
            q = V(d, k)-V(r, k)-k*k-d*d
            assert q >= 19 and q > r*(r-1)//2
            margins.append(q)
assert comb(5, 2) < B(3) == comb(6, 2)
assert comb(11, 2) < B(4) < comb(12, 2)
print(len(margins), "interior exponent checks, minimum", min(margins))

tested = 0
for k in range(3, 17):
    for d in range(3, 17):
        m = comb(k, 2)
        if m >= B(d):
            continue
        for _ in range(70):
            X, Y = 10**30, 10**29
            n = rng.randrange(10**8)
            e = rng.randrange(10**13, 10**14)
            e += (X-Y-e) % d
            reserve = d*rng.randrange(10**20)
            t0 = Y-reserve
            aux = (-n-2*t0) % k + 3*k
            common_sites = X+Y
            core = e+(d-1)*X+(d+1)*Y
            assert core % d == 0
            for level in range(3):
                t, x = t0, X
                extra = rows = size = 0
                for i in range(4, k+1, 2):
                    h = rng.randrange(0, level*10**8+1)
                    x += (i//2-1)*h
                    t -= i//2*h
                    extra += h*(d-1+i)
                    rows += i*h
                    size += h
                assert t+x+reserve+size == common_sites
                assert e+extra+(d-1)*x+(d+1)*(t+reserve) == core
                assert n+rows+2*(t+reserve) == n+2*Y
                assert (2*t+n+rows+aux) % k == 0 and (x-t-e-extra) % d == 0
                lower = 100*(1+n+rows+aux+e+extra)
                t1 = lower+(t-lower) % k
                x1 = lower+(e+extra+t1-lower) % d
                assert x1 < x and t1 < t
                assert (x-x1-t+t1) % d == 0 and 2*(t-t1) % k == 0
                tested += 1
print(tested, "formal site, core and row budgets with mixed degrees")
