"""Exact checks for the pair estimate and source comparison in section 7."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod
from characters import mon
from peaks import char


def split(vector, n):
    f = [1]
    for i, l in enumerate(vector):
        allowed = range(max(0, l - 1), 2) if i >= n and l else range(l + 1)
        if i >= n and l == 0:
            allowed = [0]
        next_f = [0] * (len(f) + l)
        for j in allowed:
            for k, z in enumerate(f):
                next_f[j + k] += z
        f = next_f
    return f


def pair_checks():
    groups = diagonal = checks = 0
    for n, k, t in product(range(1, 4), range(5), range(1, 6)):
        x, y = (3, 2, 1)[:n], (7, 5, 4, 2)[:k]
        a = char(t + 1, x, y)
        c0 = c1 = skipped = 0
        for v, _ in mon(2*t, n, 2*k, 0):
            # Collapse two binary registers by summing their odd coordinates.
            # Pick exactly one ordered representative per sum.
            if any(v[n+j] < v[n+k+j] for j in range(k)):
                continue
            w = v[:n] + tuple(v[n+j]+v[n+k+j] for j in range(k))
            f = split(w, n)
            assert f == f[::-1] and len(f) == 2*t + 1
            mass = prod(xi**wi for xi, wi in zip(x + y, w))
            c0 += mass * f[t]
            c1 += mass * f[t-1]
            if not any(w[:n]) and 1 not in w[n:]:
                assert f[t] == 1 and f[t-1] == 0
                skipped += mass
                diagonal += 1
            else:
                assert 2*f[t-1] >= f[t]
            groups += 1
        assert c0 == a[t]**2 and c1 == a[t-1] * a[t+1]
        peak = max(prod(xi**wi for xi, wi in zip(x+y, w))
                   for w, _ in mon(t, n, k, 0))
        assert skipped <= peak * a[t]
        assert 2*c1 >= c0 - skipped >= c0 - peak*a[t]
        checks += 1
    print("pair groups", groups, "pure odd exceptions", diagonal, "weighted comparisons", checks)


def bounds():
    def exp_upper(z):
        assert 0 <= z <= 1
        return sum(z**j/factorial(j) for j in range(15)) + 2*z**15/factorial(15)

    base = Q(1974, 1000)
    assert exp_upper(Q(68, 100)) < base
    assert exp_upper(Q(693, 1000)) < 2
    for g, r in enumerate((Q(42, 100), Q(20, 100), Q(1, 10)), start=1):
        def N(j):
            return comb(g+j-1, j)
        if g < 3:
            assert 2*N(g-1)*N(g+1)*r*(r-Q(1, 10000)) > (1-N(g)*r)**2
        else:
            assert r*N(g) == 1
        assert base**(-g) > r and (base**(-g) - r)**2 > r/10000
    for g in range(4, 1001):
        assert 2*g*comb(2*g-1, g) >= 4**g
    assert 8*(base/4)**4 < Q(48, 100)
    assert Q(1, 10000) < Q(54, 1000)**2*Q(13, 1000)*Q(27, 10)
    assert Q(68, 100)*Q(989, 1000)-Q(1, 1000) > Q(2, 3)
    print("source constants and binomial bounds through gap 1000")


def samples():
    tests = 0
    for n, k, t, g in product((6, 8, 10, 12), (0, 5, 8), (6, 10, 14, 18), range(1, 11)):
        x, y = (1,)*n, (1,)*k
        old = char(t, x, y)[t]
        h = char(t+g, (1,)*g+x, y)[t+g]
        b = 500
        if h < 10000 * b*b:
            continue
        assert (old + b - g)*Q(1974, 1000)**g < h
        tests += 1
    print("uniform weight comparisons satisfying the atom cap", tests)


if __name__ == "__main__":
    pair_checks()
    bounds()
    samples()
