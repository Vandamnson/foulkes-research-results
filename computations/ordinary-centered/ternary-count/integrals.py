"""Numerical tests of the count angle with a moving exceptional factor."""
from pathlib import Path
import sys
from cmath import exp as phase
from math import exp, pi, prod, sqrt
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-extras"))
from estimates import logs, series, schur
assert __debug__


def complete(a, k):
    h = [1.0]+[0.0]*k
    for v in a:
        for j in range(1, k+1):
            h[j] += v*h[j-1]
    return h


def polynomial(pi, c, x, u, z):
    b = schur(series(logs(sum(pi), c, x, u, z, "actual")), pi)
    return [b[j]/x**j for j in range(sum(pi)+1)]


def evaluate(b, v):
    s = 0
    for q in reversed(b):
        s = s*v+q
    return s


def solve(a, b, k):
    lo, hi = 0.0, 1.0
    for _ in range(64):
        r = (lo+hi)*0.5
        mu = sum(r*t/(1-r*t) for t in a)
        slope = sum(j*v*r**j for j, v in enumerate(b))/evaluate(b, r)
        if mu+slope < k:
            lo = r
        else:
            hi = r
    assert abs(mu+slope-k) < 1e-8 and slope > 0
    return r, mu, slope


def sample(cap, alpha, beta, z, k, gamma):
    x, u = exp(-alpha), exp(-beta)
    grid = [(v-1, i) for v in range(cap+1) for i in range(cap-v+1) if v+i]
    A = [x**v*u**i for v, i in grid]
    b = polynomial(gamma, cap, x, u, z)
    r, mu, shift = solve(A, b, k)
    assert r/x < z and r < .997 and shift > 1
    var = sum(r*t/(1-r*t)**2 for t in A)
    sigma = sqrt(var)
    T = r*sum(A)
    sr = prod(1-r*t for t in A)
    B = evaluate(b, r)
    j = round(mu)
    assert 0 <= j <= k
    print("k, mean, shift, unit share", k, *(f"{v:.5f}" for v in
          (mu, shift, r/(1-r)**2/var)))
    for p in (0, .06, -.13):
        X = x*phase(1j*alpha*p)
        U = u*phase(-1j*beta*p)
        Z = z*phase(.5j*p)
        a = [X**v*U**i for v, i in grid]
        coeff = polynomial(gamma, cap, X, U, Z)
        cross = [-t/(X*Z) for t in (1, X, U)]
        h = complete(a+cross, k)
        exact = sr*r**k*sum(h[k-l]*v for l, v in enumerate(coeff) if l <= k)/B
        frozen = evaluate(coeff, r)/B/prod(1-v*r for v in cross)
        frozen *= sr*r**j*complete(a, j)[j]
        size = 4096
        integral = moment1 = moment2 = 0
        for i in range(size):
            omega = (i-size//2)*(2*pi/size)
            f = phase(1j*omega)
            y = r*f
            W = sr/prod(1-y*t for t in a)
            C = 1/prod(1-y*t for t in cross)
            integral += W*C*evaluate(coeff, y)/B/f**k
            mass = abs(W)*exp(.0005*T*omega**2)
            moment1 += abs(omega)*mass
            moment2 += omega**2*mass
        err = abs(integral/size-exact)
        assert err < 2e-10 and (p or exact.real > 0)
        yield (err, abs(frozen-exact)*sigma, moment1*sigma*sqrt(T)/size,
               moment2*sigma*T/size)


def main():
    tests = []
    for args in [(9,.12,.49,1.8,13,(5,)), (10,.16,.56,1.5,42,(4,2)),
                 (12,.14,.60,1.6,110,(3,2,1)), (14,.17,.72,1.6,160,(3,3)),
                 (18,.13,.51,1.7,20,(4,2,1)), (20,.12,.48,2.0,80,(5,2))]:
        tests.extend(sample(*args))
    print("quadratures", len(tests), "period samples each", 4096)
    for key, group in zip(("coefficient error", "scaled freezing difference",
                           "scaled first moment", "scaled second moment"), zip(*tests)):
        print(key, "maximum", f"{max(group):.7f}" if max(group) > 1e-7
              else "below 0.0000001")


if __name__ == "__main__":
    main()
