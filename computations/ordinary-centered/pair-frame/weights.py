"""Row action, dimensions, and exact arithmetic of the three-pair comparison."""
from math import comb
from itertools import product


def cross(u, v):
    return tuple(u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3))


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def rows():
    n = 0
    for a in range(-10, 11):
        for b in range(-10, 11):
            G = [(a, 1, 2), (b, 3, -1), (2, b, a+1)]
            cols = list(zip(*G))
            det = dot(G[0], cross(G[1], G[2]))
            # The i-th coordinate of the transformed volume vector is
            # evaluation on the transformed pair (i+1,i+2), cyclically.
            for z in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 2, -3)]:
                moved = [dot(z, cross(cols[i-2], cols[i-1])) for i in range(3)]
                assert [dot(row, moved) for row in G] == [det*x for x in z]
            n += 1
    print("volume identity", n, "matrices including singular ones")


def P(t):
    return comb(2*t-1, t)


def Q(t):
    return comb(2*t, t+1)


def test():
    records = 0
    for d in range(3, 81):
        r = d-1
        assert 3*(P(d)-P(r))-d*d-7 >= 5
        assert Q(d)-Q(r) >= 3*d and Q(d) >= d*d
        assert 3*(comb(2*d-2, d-1)-comb(2*r-2, r-1)) >= d
        for K, E, H, delta in product((0, 3, 9), repeat=4):
            a = 10**7+d%2
            b, c = a+1, a+d-2
            J = 2*a+r*(d-2)+E-delta
            N = J-H
            n = 2*d*d+K+50
            m = 2*n+N-2*b
            assert (d-2)*n+m+H-E+delta == d*(n+r-2)
            h = (4*a)//5
            gamma = (h, (N-h+1)//2, (N-h)//2)
            p = (N-3*m)//2
            label = [p+m-u for u in gamma[::-1]]
            assert label == sorted(label, reverse=True) and min(label) >= 0
            assert sum(label) == p
            assert tuple(p-t+m for t in reversed(label)) == gamma
            assert n+m+p == b
            assert 3*(a-r)-J+E+H == a-r*(d+1)+delta+H
            records += 1
    print("row weights, site and degree identities", records)
    for u in (3, 4, 5, 6, 50, 100, 10000):
        a, b, c, m = 6*u, 6*u+1, 6*u+2, 4*u+2
        assert m*(c+3)+(a-3-m)*c == a*b
        assert a-3-m == 2*u-5
        assert 15+3*(2*u-5) == a and 12+2*(2*u-5) == m
        assert 51+9*(2*u-5) == 3*c
    print("family identities and exponents", 3*(P(3)-1), 3*(P(4)-3)-15)


if __name__ == "__main__":
    rows()
    test()
