"""Floating-point checks of the signed omitted-letter formula (27)-(28)."""
from itertools import product
from math import exp, expm1, log1p, prod, fsum

assert __debug__


def phi(x, odd):
    return log1p(x) if odd else -log1p(-x)


def check(c, L, w, d):
    T = (.19, .024, .011)
    X = (.42, .15, .032, .013)
    # Retain the first row and two columns, omit one row and column per sign.
    pure, full = [], []
    for a in product(range(24), range(12), range(10)):
        r = prod(t**j for t, j in zip(T, a))
        for I in product(range(2), repeat=len(X)):
            u = r*prod(x for x, bit in zip(X, I) if bit)
            term = (u, (sum(I)+c) % 2, a, I)
            full.append(term)
            if not any(a[1:]+I[2:]):
                pure.append(term)
    J = lambda l: -expm1(-w*l*L)/(w*l) if w else L
    mark = expm1(d)*prod(1+x for x in X)/prod(1-t for t in T)
    Q = exp(-w*L)

    def mass(x, odd):
        if w == 0:
            return L*x/(1+x if odd else 1-x)
        return (phi(x, odd)-phi(x*Q, odd))/w

    def total(z):
        return fsum(mass(z*r, odd) for r, odd, _, _ in full)+mark*z*J(1)

    lo, hi = 0., min(1/r for r, odd, _, _ in full if not odd)
    for _ in range(57):
        mid = (lo+hi)/2
        if mid == lo or mid == hi:
            break
        if total(mid) > 1:
            hi = mid
        else:
            lo = mid
    z = lo
    assert abs(total(z)-1) < 2e-13
    A = z*J(1)*exp(d)*prod(1+x for x in X)/prod(1-t for t in T)

    # p_l after signed reconstruction. d appears only for l = 1.
    def p(l):
        return (d if l == 1 else 0.)+fsum(x**l for x in X[2:])-fsum((-t)**l for t in T[1:])

    # For a cycle of length l the logarithmic site contribution is
    # scale(l)*(exp(sum_j (-1)^(lj-1) p_lj / j)-1)/l.
    def scale(l):
        return ((-1)**(c*(l-1))*z**l*J(l)
                *prod(1-(-x)**l for x in X[:2])/(1-T[0]**l))

    def ep(l):
        return fsum((-1)**(l*j-1)*p(l*j)/j for j in range(1, 33))

    terms = [0.]+[scale(l)*exp(ep(l)) for l in range(1, 25)]
    assert abs(terms[1]-A) < 2e-13

    def marked(m):
        return (-1)**(m-1)*fsum(terms[l] for l in range(1, m+1) if m % l == 0)

    # Independent direct differentiation by sums over monomials.
    errors = []
    for i in range(1, len(T)):
        direct = (fsum(a[i]*mass(z*r, odd) for r, odd, a, I in full)
                  +mark*z*J(1)*T[i]/(1-T[i]))
        restored = -fsum((-T[i])**m*marked(m) for m in range(1, 25))
        errors.append(abs(direct-restored))
    for i in range(2, len(X)):
        direct = (fsum(I[i]*mass(z*r, odd) for r, odd, a, I in full)
                  +mark*z*J(1)*X[i]/(1+X[i]))
        restored = fsum(X[i]**m*marked(m) for m in range(1, 25))
        errors.append(abs(direct-restored))

    for u in (z, z*Q):
        direct = fsum(phi(u*r, odd) for r, odd, _, _ in full)+u*mark
        restored = fsum(phi(u*r, odd) for r, odd, _, _ in pure)+fsum(
            scale(l)*(u/z)**l*expm1(ep(l))/(J(l)*l) for l in range(1, 25))
        errors.append(abs(direct-restored))
    assert max(errors) < 2e-12, errors
    return z


if __name__ == "__main__":
    print("c L w d z")
    for args in product((0, 1), (1., .72), (0., 1.4), (0., .1)):
        print(*args, f"{check(*args):.9f}")
    print("All endpoint and mean discrepancies below 2e-12.")
