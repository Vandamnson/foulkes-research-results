"""Exact examples for the upper budgets, row reserves and spare sites.

The arithmetic here tests scales used in the proof. It does not give
a threshold for the result. Powers are integers at a=t^1000.
"""
from itertools import product


def ledger():
    count = 0
    for t in (10**5, 10**6, 10**7):
        a = t**1000
        H = t**5
        pmax = H//6
        gmax = H//6
        totalmax = 3*a*H
        m = t**430
        D = t**660
        A = t**6
        assert A**500 == a**3
        assert (1000*A+3+H)*t**988 < 25*t**995//2
        assert (1000*A+3+H)*(4*t**925) < t**934//2
        assert t**980//H//2 - t**960 - t**950 > 2*t**971
        assert 2*t**100 < D
        for W in (t**940, totalmax):
            assert W//m-m-1 > 2*t**100 and W//m+m+1 < D
            assert W//H > W//m+m+1
        for p, g in product((1, 2, pmax), (1, 2, 3, gmax)):
            f = p+1
            b = a+g
            for s in sorted({-g, -1, 0, 1, 2, g, gmax}):
                c = a-s
                u = g+s
                V = f*D+c%2*(f*(f-1)//2)
                U = V+f*s
                assert 0 < U <= 2*t**665 and 0 < V <= 2*t**665
                assert 25*a//p >= U and c >= V
                assert D+s > 0
                assert t**735-max(U, V) > t**720
                # The sign test and the degree totals after the strip removal.
                w = 25*a
                assert a*u+w-U-(g*c+w-V) == (b-f)*s
                for removed in (t**820, t**925, a//3, a):
                    Z = removed + g - f - m
                    assert 0 <= Z <= removed
                    rv = g*(removed-s)+t**960 - V - H*(t**920+t**720)
                    ru = u*removed+t**960 - U - H*(t**920+t**720)
                    assert rv >= g*Z + t**950
                    assert ru >= u*Z + t**950
                    assert removed - s - V > t**720
                    assert removed - s + t**960 - t**950 - V - t**720 >= Z
                    if s >= 2:
                        ru -= Z*s
                    elif s == 1:
                        ru -= 2*Z
                        rv -= Z
                    elif s < 0:
                        rv -= (-s)*Z
                    assert min(ru, rv) >= t**940+H**2
                    count += 1
                # Independent positive-sign construction with many zero Y.
                selected = t**988
                Z = b-f-m-selected
                assert c - V - t**720 > Z
                R = (1000*A+H)*selected + H*(t**920+t**720) + max(U, V)
                assert min(w+a*u-Z*u, w+c*g-Z*g) >= R+t**950
    print("Large degree ledgers at five types of site difference", count)


def distinct():
    cases = 0
    for m in range(3, 60):
        for mean in (m+1, 10*m, 2**100):
            for last, s in product(range(m), (-1, 0, 1, 3)):
                W = mean*m+last
                lo, step = divmod(W-m*(m-1)//2, m)
                v = [lo+i+int(i>=m-step) for i in range(m)]
                assert len(set(v)) == m and sum(v) == W
                assert max(abs(m*x-W) for x in v) <= m*(m+1)
                u = [x+s for x in v]
                assert min(u) > 0 and sum(u) == W+m*s
                cases += 1
    print("Distinct correction schedules", cases)


def allocate():
    count = 0
    for k in range(2, 6):
        for d in range(2, 6):
            for caps in product(range(7), repeat=k):
                # After losing less than k*d to rounding, all remaining
                # advertised sites must fit.
                need = max(0, sum(caps)//d-k)
                sites = []
                for i, c in enumerate(caps):
                    sites += [i]*min(c//d, need-len(sites))
                assert len(sites) == need
                assert all(d*sites.count(i) <= z for i, z in enumerate(caps))
                assert all(2*d > 2 for x, y in product(sites, repeat=2) if x != y)
                count += 1
    print("Pure-power allocations", count)


if __name__ == "__main__":
    ledger()
    distinct()
    allocate()
