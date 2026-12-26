"""Exact dimensions, partial layers, and cyclic orbit budgets."""
from math import comb, gcd


def dim(m, p):
    return comb(m+p-1, m-1)


def short(m, p):
    n = gcd(m, p)
    return sum(dim(v, p*v//m) for v in range(1, m) if m % v == 0 and m//v <= n and p % (m//v) == 0)


def planes():
    c = 0
    for v in range(2, 90):
        for u in range(2, 130):
            N = dim(v, u)
            assert N-short(v, u)-v >= v*(N//(2*v))
            if v >= 4 and u >= 4:
                assert 3*(v//2)*dim(v//2, u//2) <= N
            if v >= 3 and u >= v:
                t = u-v+2
                assert N-short(v, u)-v >= v*(N//(2*v)+(t-1)//v)
            c += 1
    print("symmetric powers and j=1 orbit budgets", c)


def layers():
    n = 0
    for d in range(5, 101):
        p = d-1
        for t in range(1, d-1):
            m = d-t
            N = dim(d, p)
            rows = [dim(m, p-j)*dim(t, j) for j in range(t)]
            assert 2*sum(rows) == N
            h = dim(d-1, d-2)
            assert h < sum(rows)
            w, r = 0, h
            for j, z in enumerate(rows):
                q = min(z, r)
                w += j*q
                r -= q
            assert r == 0
            # Cross multiply the normalized difference at the largest allowed height.
            lhs = (h*p-w)*t-m*w
            assert lhs >= h*m and (lhs == h*m) == (t == 1)
            n += 1
    print("half counts and difference bounds", n)


if __name__ == "__main__":
    planes()
    layers()
