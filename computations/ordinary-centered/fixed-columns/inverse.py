"""Check the alternated scalars, conjugated shifts and truncated inverse."""
from functools import cache
from itertools import product, permutations
from math import comb, prod

assert __debug__


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def determinant(matrix):
    return sum(sign(p)*prod(matrix[i][j] for i, j in enumerate(p))
               for p in permutations(range(len(matrix))))


def block_test():
    # Principal specializations by direct level insertion, followed by the
    # two Jacobi-Trudi determinants. Compare (21)-(22) and each step of (26).
    mod = 1_000_000_007
    q = 3
    power = lambda j: pow(q, j, mod)
    inv = lambda x: pow(x, -1, mod)

    @cache
    def K(e, F, h):
        if h < 0 or F < 0:
            return 0
        if not h:
            return 1
        if not F:
            return 0
        return (K(e, F-1, h)+power(F-1)*K(e, F-e, h-1)) % mod

    @cache
    def Q(v):
        return prod(1-power(i) for i in range(1, v+1)) % mod

    checks = [0]*4
    for e, s, g in product((0, 1), (-1, 1), range(1, 7)):
        m = 15
        F = m+s
        def b(h):
            if e:
                return K(0, F-g+1, h)
            return power(-(g-1)*h)*K(1, F+g-1, h) % mod
        if e:
            C = power(-comb(g, 3))*prod(Q(F-g)*inv(Q(F-i)) for i in range(1, g+1))
        else:
            C = power(comb(g+1, 3))*prod(Q(F+i-1)*inv(Q(F+g-1)) for i in range(1, g+1))
        for off in (0, 1, 4):
            for h in (tuple(off+i for i in range(g)),
                      tuple(off+2*(g-1-i) for i in range(g)),
                      tuple(off+i//2 for i in range(g))):
                A = [[K(1-e, F, x-g+j+1) for j in range(g)] for x in h]
                det = determinant(A)
                vand = prod(power(y)-power(x) for i, x in enumerate(h) for y in h[i+1:])
                assert (det-C*vand*prod(b(x) for x in h)) % mod == 0, (e, s, g, h)
                checks[0] += 1
                checks[1] += len(set(h)) < len(h)
        for h, k in product(range(12), range(m+1)):
            u, v, X = power(h), power(k), power(m)
            if e:
                t = (1-u)*inv(1-u*power(F-g))*(v-X)*inv(1-q*v)
            else:
                t = power(g)*(1-u)*inv(u-power(F+g))*(1-X*v)*inv(1-q*v)
            assert (b(h)*K(e, m, k)*t-b(h-1)*K(e, m, k+1)) % mod == 0
            checks[2+e] += 1
    print("determinants, including collisions, even and odd shifts", checks)


def finite(d, c, initial_v=17, X=19, N=3, order=5):
    e, r = c % 2, d-c
    p = 1009
    mod = p**order
    q = 1+p
    power = lambda j: pow(q, j, mod)

    @cache
    def inv(x):
        return pow(x, -1, mod)

    blocks = (range(r), range(r, d))
    blocksize = [r]*r+[c]*c
    s = [-1]*r+[1]*c
    x = [2, 3, 5, 7, 11, 13][:d]
    zero = (0,)*d

    @cache
    def values(h):
        U = [a*power(-b) % mod for a, b in zip(x, h)]
        v = initial_v*power(sum(h)) % mod
        delta = prod(U[j]-U[i] for block in blocks for i in block for j in block if i < j) % mod
        D = prod(((1-X*a if e else a-X)*(1-v)*inv(1-X)*inv((1-a*v) % mod))**2
                 for a in U) % mod
        return U, v, delta, D

    @cache
    def apply(h, j, n):
        # The product of all (1+T_i)(1+q^s_i T_i) evaluated from right to left.
        if not n:
            return 0
        if j == 0:
            return G(h, n)
        i = (j-1)//2
        g = blocksize[i]
        U, v, _, _ = values(h)
        u = U[i]
        if e:
            ratio = (1-u)*inv((1-u*X*power(s[i]-g)) % mod)*(v-X)*inv(1-q*v)
        else:
            ratio = power(g)*(1-u)*inv((u-X*power(s[i]+g)) % mod)*(1-X*v)*inv(1-q*v)
        shifted = h[:i]+(h[i]+1,)+h[i+1:]
        mult = power(s[i]) if j % 2 == 0 else 1
        return (apply(h, j-1, n)+mult*ratio*apply(shifted, j-1, n)) % mod

    @cache
    def G(h, n):
        if n == 0:
            return 0
        _, _, delta, D = values(h)
        return (G(h, n-1)+D*(delta-apply(h, 2*d, n-1))) % mod

    _, _, delta, D = values(zero)
    residual = []
    for n in range(1, N+1):
        t = (apply(zero, 2*d, n)-delta) % mod
        assert t % p**n == 0, (d, c, n)
        residual.append(t//(p**n) % p)
    ratio = (G(zero, N)*inv(delta)) % mod
    assert (ratio-D) % p == 0
    for fn in (values, inv, apply, G):
        fn.cache_clear()
    return ratio, residual


if __name__ == "__main__":
    block_test()
    for d, c in ((4, 0), (4, 1), (4, 2), (4, 3), (4, 4), (5, 2), (5, 3)):
        print("width", d, "flips", c, "first residual digits", finite(d, c)[1])
    p = 1009
    for vorder in (0, 1, 2, 3):
        v = 17*p**vorder
        X = 19*p**(vorder+1)
        old = finite(4, 0, v*pow(1+p, -1, p**5), X*(1+p))[0]
        new = finite(4, 0, v, X)[0]
        assert (old-new) % p**(vorder+1) == 0
        print("v order", vorder, "change digit", (old-new)//p**(vorder+1) % p)
