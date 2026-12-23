"""Exact count distributions and the displacement of conditional means."""
from fractions import Fraction as F
from itertools import product
from math import prod
assert __debug__


def moments(letters, r, n, coordinate):
    mass = [F(1)]+[F(0)]*n
    first = [F(0)]*(n+1)
    second = [F(0)]*(n+1)
    mean = variance = F(0)
    for t, a, b in letters:
        p = r*t
        f = coordinate(a, b)
        for j in range(1, n+1):
            mass[j] += p*mass[j-1]
            first[j] += p*(first[j-1]+f*mass[j-1])
            second[j] += p*(second[j-1]+2*f*first[j-1]+f*f*mass[j-1])
        mean += f*p/(1-p)
        variance += f*f*p/(1-p)**2
    scale = prod(1-r*t for t, _, _ in letters)
    means = [v/p for v, p in zip(first, mass)]
    variances = [v/p-u*u for v, u, p in zip(second, means, mass)]
    return [v*scale for v in mass], means, variances, mean, variance


def main():
    x, u = F(4, 5), F(3, 8)
    tests = centers = dominant = diffuse = 0
    max_ratio = F(0)
    for cap, r in product((2, 3, 4, 5), (F(1, 9), F(2, 5), F(2, 3), F(4, 5), F(19, 20))):
        minus = [(x**a*u**b, a, b) for b in range(cap+1) for a in range(cap-b+1)]
        plus = [(t/x, a-1, b) for t, a, b in minus if a+b]
        def variance(A):
            return sum(r*t/(1-r*t)**2 for t, _, _ in A)
        assert variance(minus) <= 2*variance(plus)
        assert variance(plus) <= 4*variance(minus)/x
        for A in (plus, minus):
            assert max(A) == (1, 0, 0)
            mu = sum(r*t/(1-r*t) for t, _, _ in A)
            n = int(mu)+2
            V = variance(A)
            if r/(1-r)**2 >= V/2:
                dominant += 1
            else:
                diffuse += 1
            for coord in (lambda a,b: max(a, 0), lambda a,b: max(-a, 0),
                          lambda a,b: b, lambda a,b: a+3*b):
                probs, means, vs, mean, var = moments(A, r, n, coord)
                assert all(v >= 0 for v in vs)
                assert all(a <= b for a, b in zip(means, means[1:]))
                assert all(b*b >= a*c for a,b,c in zip(probs, probs[1:], probs[2:]))
                for j in {int(mu), int(mu)+1}:
                    lo, hi = sum(probs[:j+1]), 1-sum(probs[:j])
                    diff = means[j]-mean
                    assert diff**2*(hi if diff >= 0 else lo) <= var
                    assert (vs[j]+diff**2)*probs[j] <= var
                    bound = sum(coord(a,b)**2*t*(1+t)/(1-t)**2
                                for t,a,b in A if t < 1)
                    assert vs[j] <= bound
                    if var:
                        max_ratio = max(max_ratio, diff**2/var)
                    centers += 1
                tests += n
    print("count laws", dominant+diffuse, "unit at least half", dominant,
          "unit below half", diffuse)
    print("monotone neighboring means", tests, "central size tests", centers)
    print("largest squared displacement / unconditional variance", f"{float(max_ratio):.7f}")
    assert min(dominant, diffuse) > 0


if __name__ == "__main__":
    main()
