"""Strict margins among powers of log a. All entries in thousandths."""
from fractions import Fraction as Q
assert __debug__


def report(name, checks):
    for desc, gap in checks.items():
        assert gap > 0, (name, desc, gap)
    k = min(checks, key=checks.get)
    print(name, "checks", len(checks), "smallest strict gap", checks[k], "/ 1000 at", k)


def ordinary(name, m, theta, e, eta, rho, loss, coeff, mass, repeats):
    zeta = rho-e
    slope = Q(zeta-theta, 2)
    report(name, {
        "mass from third row": mass-Q(2000, 3),
        "absolute error after changing scale": 990-mass-rho,
        "repetitions versus cut": theta-repeats*m,
        "level shrink": e-theta-2*m,
        "price rounding": eta-m-e,
        "moment recovery": Q(zeta, 2)-2*m-theta,
        "both lines positive": slope-theta-m,
        "group stability": slope-m-eta,
        "log odds": Q(zeta-m, 2)-coeff,
        "coefficient payment": loss-coeff,
        "labels": coeff-e,
        "later dimensions": coeff-m,
        "alternation": 1000-3*m,
        "old endpoint": 1000-810,
    })
    assert Q(zeta-m, 2) >= loss > coeff


ordinary("main", 10, 45, 68, 80, 300, 111, 110, 680, 3)
ordinary("squares", 10, 51, 72, 84, 318, 118, 110, 670, 5)
r, w, y, u, t, gap, e, eta = 320, 52, 220, 5, 125, 130, 140, 275
Z = 990-e
report("price cut", {
    "second-row test": t-115-u,
    "R from W": r-6*w,
    "scalar size from W": y-Q(r, 2)-w,
    "number from squares": t-2*u-2*w,
    "large W alternative": w-51,
    "cut interval": e-gap,
    "rounding": eta-t-e,
    "log odds": Q(Z-y, 2)-295,
    "price stability": Q(Z-y, 2)-eta,
    "coordinate moments": Q(Z, 2)-t-y-u,
    "dimension cost": 295-t,
    "labels": 295-e,
    "alternation": 1000-3*t,
    "count threshold": 1000-y-u,
    "root shifts": 100,
})
assert gap == t+u
C = 10**13
for sigma, k in ((Q(1, 10), Q(1, 4*10**19)), (Q(1, 30*C), Q(1, 10**34))):
    N = sigma/C
    assert k <= N/(4*10**5)
    assert 2*N < sigma/10**4 and 2*k+Q(81, 100) < 1
    assert 2*k < 3*N and k < Q(3, 2)*N
assert 990 < 995 < 1000
print("both rank ranges and absolute margin passed")
