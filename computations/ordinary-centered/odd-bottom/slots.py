"""Dimensions, signs of growth, and the fixed frame conditions."""
from math import comb


def A(t):
    return comb(2*t-3, t-1)


def D(t):
    return comb(2*t-2, t-1)


def B(t):
    return comb(2*t-1, t)


if __name__ == "__main__":
    n = 0
    low = None
    for d in range(5, 91):
        s = d-1
        missed = sum(comb(s-j+d-3, d-3)*((j+1)//2) for j in range(s+1))
        assert missed > d*d-d
        assert D(d)-d*d >= D(d-1) and D(d) == 2*A(d)
        assert D(d) >= 3*D(d-1)
        if d <= 7:
            print("d misses and linear dimension", d, missed, D(d))
        for r in range(2, d):
            g = d-r
            assert A(d) >= g+A(r)
            for k in set((2, D(r), min(D(r), 11))):
                assert D(d)-D(r) >= k
                assert k*(A(d)-A(r)) >= d
                assert comb(k, 2)*(B(d)-B(r)) >= k*d+A(d)-g
                assert k*(B(d)-B(r)) >= d
                assert comb(k, 2)*(D(d)-D(r)) >= k
                assert k*(D(d)-D(r)) >= 1
                loss = k*(D(r)-1)+1+r*(r-1)//2
                gain = k*(D(d)-k)-(d*d-1)-loss
                assert gain > 0
                if low is None or gain < low[0]:
                    low = gain, d, r, k
                n += 1
    print("pivot inequalities and gains", n, "minimum gain d r k", *low)
