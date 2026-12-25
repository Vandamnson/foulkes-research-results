"""Test the spaces of colors, split sizes and a family at d=4."""
from math import comb


def D(t, i, j=0):
    return comb(2*t-2+i-j, t-1)


def fixed():
    for r in range(2, 18):
        d = max(4, r+1)
        m = D(r, 1)
        k = 4
        while D(d, k)//3 < D(r, k)+m*(m+4):
            k += 2
        assert D(d, 1)-d >= m
        assert r == 2 or D(d, 0, 1)-d >= D(r, 0, 1)
        assert D(d, 1, 1)-1 >= D(r, 1, 1)
        for i in range(2, k+61):
            p = d-1+i
            assert D(d, i) >= 3*D(r, i)
            periodic = (d//2)*comb(p//2+d//2-1, d//2-1)
            assert D(d, i)-periodic-d >= D(d, i)//3
            s = (p-2, 2)+(0,)*(d-2)
            for j in range(1, d):
                assert sum(abs(x-y) for x, y in zip(s, s[j:]+s[:j])) >= 4
        print("r d", r, d, "linear dimension", m, "chosen k", k)


def pieces():
    checked = 0
    # Perfect fourth powers for exact arithmetic. Pick a scale well above
    # the asymptotic size constraints on the reserves.
    for r in (2, 3, 4, 6, 8, 12):
        d = max(4, r+1)
        K = 12*r+24
        t = 10**12
        a, B = t**4, t**3
        for i in [B+1, B+B//4, 2*B-1, 2*B, a, a+100]:
            q = K*((i+B-1)//B)
            assert q*B <= 2*K*i
            for j in [0, 1, i//3, i//2]:
                for x in {i//q, (i+q-1)//q}:
                    for y in {j//q, (j+q-1)//q}:
                        assert B <= 3*K*x and x <= B
                        assert 3*y <= 2*x and 9*K*(x-y) >= B
                        # Allow J <= 2a and reserve every piece at the same type.
                        assert D(d, x, y)//3 >= D(r, x, y)+(4*K*t)*t**(2*r)
                        assert q >= K and (t**(2*r))**K >= D(r, i, j)*a**5
                        checked += 1
    print("piece size, multiplicity and disjoint capacity checks", checked)


def family():
    for L in (4, 6, 40, 100, 1000, 1000000):
        n = 6*L+12
        a = 3*L+2*n-9
        b, c = a+1, a+3
        assert c % 2 == 0 and n % 3 == 0 and L % 2 == 0
        assert 3*(c+L)+n*(c+2)+(a-6-n)*c == a*b
        assert a-3-n == 9*L and 3*(L+2)+4*n+18*L == 3*c
        print("L n a", L, n, a, "first four excesses over a", format((3*L+2)/a, ".8f"))


if __name__ == "__main__":
    fixed()
    pieces()
    family()
