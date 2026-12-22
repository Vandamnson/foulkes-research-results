"""Check the finite shifts, upper and lower ends and finite inverse residuals."""
from functools import cache
from itertools import product, permutations
from math import prod

assert __debug__
steps = tuple(product(range(3), repeat=3))


def check_shifts(q, f):
    mod = 1_000_000_007
    power = lambda x: pow(q, x, mod)
    inv = lambda x: pow(x, -1, mod)
    F = f-2
    D = f-4

    @cache
    def ext(m, h):
        if h < 0 or h > m:
            return 0
        if not h:
            return 1
        return (ext(m-1, h)+power(m-1)*ext(m-1, h-1)) % mod

    @cache
    def row(m, h):
        if h < 0:
            return 0
        if not h:
            return 1
        if not m:
            return 0
        return (row(m-1, h)+power(m-1)*row(m, h-1)) % mod

    @cache
    def block(h, b):
        if h < 0:
            return 0
        return power(b*h)*prod(1-power(h+j) for j in range(1, D+1)) % mod

    def J(k):
        return prod(1-power(k-j) for j in range(6)) % mod

    checks = [0, 0, 0, 0]
    for H, b in product(((0, 2, 1), (4, 4, 1), (5, 3, 2)), permutations(range(3))):
        base = prod(block(h, y) for h, y in zip(H, b))
        for step in steps:
            d = sum(step)
            shifted = prod(block(h-j, y) for h, y, j in zip(H, b, step))
            # (24) for each shift separately, with the common c_j omitted.
            U = prod(power(-y*j)*prod((1-power(h-l))*inv(1-power(h+D-l))
                                      for l in range(j))
                     for h, y, j in zip(H, b, step))
            for k in range(-6, F+2):
                left = shifted*ext(F, k+d)*J(k+d)
                right = (base*ext(F, k)*U*prod(power(k+l)-power(F) for l in range(d))
                         *prod(1-power(k+l) for l in range(d-5, 1)))
                assert (left-right) % mod == 0
                checks[0] += 1
                checks[1] += k < 0
    for x, y, z in product((0, 2, 4), range(4), range(4)):
        h = x, y, z
        Farray = F, f, f
        w = 9
        B = row(f-1, w)*prod(ext(t, v) for t, v in zip(Farray, h))
        det = (row(f-1, w)*ext(F, x)
               *(ext(f, y-1)*ext(f, z)-ext(f, y)*ext(f, z-1)))
        mult = (q*(1-power(f+1))*(power(z)-power(y))*inv(power(y)-power(f+1))
                *inv(power(z)-power(f+1)))
        assert (det-B*mult) % mod == 0
        checks[2] += 1
        for step in steps:
            dst = tuple(i-j for i, j in zip(h, step))
            shifted = row(f-1, w+sum(step))*prod(ext(t, v) for t, v in zip(Farray, dst))
            ratio = 1
            for m, i, j in zip(Farray, h, step):
                ratio *= prod(q*(1-power(i-l))*inv(power(i-l)-power(m+1))
                              for l in range(j))
            ratio *= prod((1-power(f-1+w+l))*inv(1-power(w+1+l))
                          for l in range(sum(step)))
            assert (B*ratio-shifted) % mod == 0
            checks[3] += 1
    return checks


def finite_inverse(case):
    # Powers of p test the order of the residual near q=1. Keep long powers
    # as separate parameters, with q^F=q^2 q^D in (24).
    p = 1009
    N = 4
    mod = p**(N+1)
    q = p+1
    power = lambda x: pow(q, x, mod)
    inv = lambda x: pow(x, -1, mod)
    A = 5
    b = (1, 2, 0)
    X = (2, 3, 7)
    Y = 11

    @cache
    def data(sh):
        U = tuple(x*power(-i) % mod for x, i in zip(X, sh))
        V = Y*power(sum(sh)) % mod
        if case == 3:
            rhs = 1
            denominator = prod(((1-A)*(1-x*V)*inv(1-A*x))**2 for x in U)
        else:
            rhs = (q*(1-A*q*q)*(U[2]-U[1])
                   *inv(U[1]-A*q*q)*inv(U[2]-A*q*q))
            denominator = prod((1+(1-x)*inv(x-B)*(1-A*V)*inv(1-V))**2
                               for x, B in zip(U, (A, A*q*q, A*q*q)))
        return U, V, inv(denominator), rhs % mod

    @cache
    def kernel(sh):
        U, V, _, _ = data(sh)
        out = []
        for j in steps:
            d = sum(j)
            if case == 3:
                c = (1, 1+q, q)
                t = prod(c[l]*power(-i*l)*prod((1-x*power(-h))*inv(1-x*A*power(-h))
                                                for h in range(l))
                         for x, l, i in zip(U, j, b))
                t *= prod(V*power(h)-A*q*q for h in range(d))
                t *= prod(1-V*power(h) for h in range(d-5, 1))
            else:
                t = 1
                for x, l, a, B in zip(U, j, (power(-1), q, q), (A, A*q*q, A*q*q)):
                    t *= (1, 1+a, a)[l]
                    t *= prod(q*(1-x*power(-h))*inv(x*power(-h)-B)
                              for h in range(l))
                t *= prod((1-A*V*power(h))*inv(1-V*power(h+1)) for h in range(d))
            out.append((tuple(x+y for x, y in zip(sh, j)), t % mod))
        return out

    @cache
    def g(sh, n):
        if n == 0:
            return 0
        _, _, dinv, rhs = data(sh)
        return (g(sh, n-1)+dinv*(rhs-apply(sh, n-1))) % mod

    def apply(sh, n):
        if not n:
            return 0
        return sum(t*g(dst, n) for dst, t in kernel(sh)) % mod

    zero = (0, 0, 0)
    residuals = []
    for n in range(1, N+1):
        value = (apply(zero, n)-data(zero)[3]) % mod
        assert value % (p**n) == 0
        residuals.append(value//(p**n) % p)
    return residuals


if __name__ == "__main__":
    total = [0]*4
    for q, f in ((2, 11), (5, 14), (7, 18)):
        counts = check_shifts(q, f)
        print("q", q, "f", f, counts)
        total = [x+y for x, y in zip(total, counts)]
    print("totals (24), subset with k<0, determinant, (30)", total)
    for case in (3, 2):
        print("c", case, "residual digits at orders 1 through 4", finite_inverse(case))
