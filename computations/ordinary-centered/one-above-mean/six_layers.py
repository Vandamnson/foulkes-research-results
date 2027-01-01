"""Uniform checks for the remaining tail of width six."""
import sys
from functools import cache
from math import comb

sys.dont_write_bytecode = True
from tiny_six import involution, prod, G, hw, add, genuine, smul, occupied
import binary_cut as cert


@cache
def syzygy(s, k, c):
    if k == 0:
        q = prod(s, s-5, G(s, c-4))
        q = add(q, prod(s-4, G(s, c-3)), -1)
        return add(q, prod(s*(c-2)-4))
    return add(prod(3, s-5, G(s+1, c-3)), prod(c, s*(c-2)-5), -1)


@cache
def reserve(s, k):
    nu = (6,) + (2,)*(s-6) + (1,)*3
    n = s+k

    def remainder(c):
        val = involution.direct(n, c, nu)
        if k:
            val = add(val, prod(c+1, involution.direct(s, c, nu)), -1)
        val = add(val, syzygy(s, k, c), -1)
        genuine(val)
        return val

    W4 = remainder(4)
    W5 = add(remainder(5), prod(n+1, W4), -1)
    genuine(W5)
    return W4, W5


def four(s, k):
    if not k:
        m = [2, 3, 5, 5]+[6]*(s-11)+[5, 3]
    else:
        m = [3, 9, 17, 25, 32, 36, 38]+[39]*(s-13)+[37, 30, 17]
    v = ()
    for l, r in enumerate(reversed(m), 1):
        v = add(v, prod((r,), 2*l))
    return v


def margins(s, k):
    # The lower bound on the fourth coefficient times E_2^(s+k-4)
    W = prod((15 if k else 2,), 2, s-8, s-6)
    lower = prod(W, G(2, s+k-6))
    e = 1+s%2
    if not k:
        cost = prod(s, s-5, 6, add(prod(e, s-4), prod(2, 5)))
    else:
        cost = prod(3, 5, 6, add(prod(2, s-5, s+2), prod(s-2, 4, e)))
    return add(lower, cost, -1)


@cache
def large_margin(s, k):
    A = margins(s, k)
    assert len(A) % 2 == 0 and len(A) <= 4*s-20
    return hw(A)


def large():
    # s = 2l+eps, output U_(2j+1), j = a*l + u, v = l-1-u.
    # When a coordinate >=64, move it by even steps and check initial
    # forward differences through total order two.
    regions = 0
    for k in (0, 1):
        for eps in (0, 1):
            for a in range(4):
                for u0 in range(66):
                    for v0 in range(66):
                        if u0+v0 < 9:
                            continue

                        def value(x, y):
                            u, v = u0+2*x, v0+2*y
                            l = u+v+1
                            return large_margin(2*l+eps, k).get(2*(a*l+u)+1, 0)

                        rx, ry = (2 if u0 >= 64 else 0), (2 if v0 >= 64 else 0)
                        for i in range(rx+1):
                            for j in range(min(2-i, ry)+1):
                                diff = sum((-1)**(i+j-x-y)*comb(i, x)*comb(j, y)*value(x, y)
                                           for x in range(i+1) for y in range(j+1))
                                assert diff >= 0, (k, eps, a, u0, v0, i, j, diff)
                        regions += 1
    print("large-s regions", regions, flush=True)


def exterior():
    cnt = 0
    for D in range(45, 259, 2):
        for j in range(3, 8):
            u = G(j, D-j)
            v = G(j-1, D+1-j)
            genuine(add(smul(add(u, v, -1), prod(D)), v, -1))
            cnt += 1
    print("small exterior checks", cnt, flush=True)


def terms(s, k):
    n = s+k
    for g, w in enumerate(reserve(s, k), 4):
        while w and w[0] == 0:
            w = w[1:-1]
        yield 1, prod(w, G(6-g, n-6)), 6, n-g, ()
    a = prod(3 if k else s, s-5)
    for h in (5-k, 4-k):
        b = prod(a, s+2*k-4) if h == 5-k else a
        yield -1, b, h, s+2*k-4, ((1, 0),)*(6-h)


def quartic():
    # Check mu_(2j+2i)(G(4,N)) >= mu_(2j), N=3i+1+d, i>=4, 2j<i.
    from itertools import product
    P = [1]+[0]*1024
    for v in (2, 3, 4):
        for l in range(v, len(P)):
            P[l] += P[l-v]
    cnt = 0
    for case in (0, 1, 2):
        ranges = (range(12) if case == 2 else [0], range(12), range(12))
        shifts = [p for p in product(range(3), repeat=3)
                  if sum(p) <= 2 and (case == 2 or p[0] == 0)]
        for a in product(*ranges):
            values = {}
            for delta in shifts:
                u, v, d = [x+12*t for x, t in zip(a, delta)]
                j = case+u
                i = max(4, 2*j+1)+v
                N = 3*i+1+d

                def mult(x):
                    assert N-x >= 4 and 2*N-x < len(P)
                    return P[2*N-x]-sum(P[N-x-r] for r in range(1, 5))

                values[delta] = mult(j+i)-mult(j)
                diff = 0
                for r, val in values.items():
                    w = 1
                    for D, t in zip(delta, r):
                        w *= (-1)**(D-t)*comb(D,t) if D >= t else 0
                    diff += w*val
                assert diff >= 0, (case,a,delta,diff)
            cnt += 1
    print("quartic regions", cnt, flush=True)


def short():
    # Reuse exactly the coefficient-bound verifier with the new terms.
    for s in range(8, 12):
        assert hw(occupied(s, s, 3)) == {s-5: -1}
        assert hw(occupied(s, s+1, 3)) == hw(prod(3, s-5))
    print("cubics", 8, flush=True)
    cert.families = terms
    for s in range(8, 20):
        for k in (0, 1):
            w = reserve(s, k)[0]
            if s >= 14:
                assert hw(w) == hw(four(s, k))
            if 14 <= s <= 16:
                e = occupied(s, s+k, 4)
                if k:
                    e = add(e, prod(3, s-5, s+2), -1)
                else:
                    e = add(e, prod(2*s-4))
                assert hw(e) == hw(w)
            cert.verify(s, k, 224)
            print("verified", s, k, flush=True)
        involution.coeff.cache_clear()


def odd():
    cnt = 0
    for s in range(8, 28):
        for k in (0, 1):
            n = s+k
            for D in range(3, 45, 2):
                for x in range(1, (D+1)//2):
                    y = D-x
                    target = prod(syzygy(s, k, n+x), G(n+x, y))
                    source = prod(syzygy(s, k, n+y), G(n+y, x))
                    genuine(add(target, source, -1))
                    cnt += 1
    print("small odd totals", cnt, flush=True)


if __name__ == "__main__":
    assert __debug__
    quartic()
    large()
    exterior()
    odd()
    short()
