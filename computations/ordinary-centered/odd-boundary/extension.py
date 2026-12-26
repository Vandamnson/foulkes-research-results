"""Spare columns of the second matrix and gains in fixed dimension."""
from math import comb


def C(r):
    return comb(2*r, r+1)


def D(r):
    return comb(2*r-2, r-1)


if __name__ == "__main__":
    n = 0
    low = None
    for d in range(5, 81):
        for r in range(2, d):
            assert d*C(d-1) == (d-1)*D(d)
            assert C(d) >= 3*D(d)
            assert C(r)+2 <= D(d+1)
            for ell in sorted(set(range(2, min(C(r), 60)+1)) | {C(r)}):
                assert C(d)-C(r) >= ell
                source = 2+comb(r, 2)+2*(D(r)-1)+ell*(C(r)-1)
                target = ell*(C(d)-ell)+2*(D(d)-2)-(d*d-1)
                gain = 2*(D(d)-D(r)-1)-d*d-1-comb(r, 2)+ell*(C(d)-ell-C(r)+1)
                assert gain > 0 and gain == target-source
                if low is None or gain < low[0]:
                    low = gain, d, r, ell
                n += 1
    print("room and exponent tests", n, "minimum gain d r ell", *low)
    for r in range(4, 11):
        print("r adjacent interval and boundary counts", r, D(r), C(r)+2)
