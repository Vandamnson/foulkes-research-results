"""Room for normalization and degree gains in both cases."""
from math import comb


def P(t, i):
    return comb(2*t-3+i, t-1)


def test(d, r, k):
    A, D, B, C = [P(d, i) for i in range(4)]
    a0, d0, b0, c0 = [P(r, i) for i in range(4)]
    ell = k-2
    assert k <= P(d-1, 1)
    assert D >= 3*P(d-1, 1) and C >= 3*D and c0 <= D
    assert D-d0 >= k and k*(A-a0) >= d
    assert k*(B-b0) >= d and comb(k, 2)*(D-d0) >= k
    assert k*(D-d0) >= 1 and comb(k, 2)*B > k*d
    assert C-c0 >= ell and A-a0 >= d-r
    assert B-b0 >= 2*d+A-(d-r)
    jr = comb(r, 2)
    first = k*(D-d0)-k*k-d*d-(k+1)//2-2-jr
    second = ell*(C-ell)+2*(D-2)-(d*d-1)-(2+jr+2*(d0-1)+ell*(c0-1))
    assert min(first, second) > 0
    if k <= 60:
        whole = sum(comb(k, i)*(P(d, i)-P(r, i)) for i in range(1, k+1, 2))
        assert whole-d*d-k*k-(k+1)//2-2-jr >= first
    return first, second


if __name__ == "__main__":
    vals = []
    for d in range(5, 71):
        top = P(d-1, 1)
        for r in range(2, d):
            for k in sorted(set(range(4, min(top, 24)+1)) | {top//2, top}):
                a, b = test(d, r, k)
                vals.append((a, b, d, r, k))
    print("dimension tests", len(vals))
    print("minimum singles gain and d r k", *min((a, d, r, k) for a, b, d, r, k in vals))
    print("minimum boundary gain and d r k", *min((b, d, r, k) for a, b, d, r, k in vals))
    for d in range(5, 11):
        print("d and common K bound", d, P(d-1, 1))
