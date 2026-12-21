"""Exact first differences from the two orientations, using integer series."""
from math import comb
from pathlib import Path
import sys

assert __debug__
sys.path.insert(1, str(Path(__file__).resolve().parents[1]/"binary-asymptotics"))
from collapse import pieces


def start(a, m, n):
    return comb(m-n+2, 2)+a-m


def limits(a, b, m, n):
    assert 2 <= m <= a-2 and 1 <= n <= m and b > a
    d, x = b-a, a-m-1
    H = (m+1)*(d-1)+2*m*x+(n-1)*(m-n)
    P = 2*(x*(m//2)+((d-1)//2)*((m+1)//2)+((n-1)//2)*((m-n)//2))
    N = H+m-1
    R = (n-1)*max(d-m-n, 0)
    assert 2*P <= H and P >= m-1
    bound = (N-R+1)//2
    strict = max(t+min(m-1, H-2*t) for t in range(0, P+1, 2))
    return min(bound, strict), bound


def original(a, b, m, n):
    """Products in the shifted Schur formula, before reflection."""
    W = a*b-m-n
    for k in range(1, n+1):
        for j in range(min(b-a, k)):
            p, r = a-k+j+1, b-j
            for i in range(m-k+2, p+1):
                C = 2*p*r-a*b-i*(a+b-m-n)
                rect = [(i, p-i), (i, r-i-1), (m-k+1, i-m+k-2),
                        (n-k, i-1-n+k), (k, i-2)]
                num = [r-p, i, m-n+1]
                den = [p, r-i, i-1]
                D = sum(u*v for u, v in rect)+sum(num)-sum(den)
                v = i-m+k-2
                cost = ((k-1)*(b-m+k-2)-j*(b-a+k-2-j)+v*(m-n+3-k+v))
                B = start(a, m, n)+cost
                assert W-D-C == 2*B and cost >= 0
                assert (cost == 0) == ((k, j, i) == (1, 0, m+1))
                yield B, rect, num, den


def reflected(a, b, m, n):
    W = a*b-m-n
    for (k, j, h), C, rect, num, den in pieces(a, b, m, n):
        D = sum(u*v for u, v in rect)+sum(z-1 for z in num)-sum(z-1 for z in den)
        alpha = m-n+1
        if k == 1:
            cost = (m+1)*(n-1)+h*(alpha+h)
        else:
            l = n-k
            cost = j+h*(alpha+1+h)+l*(alpha+1+h+l)
        B = start(a, m, n)+cost
        assert W-D+C == 2*B
        yield B, rect, num, den


def first_differences(rect, num, den, limit):
    """Expand (1-q) times a rectangle product times a string ratio."""
    ex = [0]*(limit+2)
    ex[1] = 1-len(num)+len(den)
    for i in num:
        assert i > 0
        if i <= limit:
            ex[i] += 1
    for i in den:
        assert i > 0
        if i <= limit:
            ex[i] -= 1
    for u, v in rect:
        assert min(u, v) >= 0
        u, v = sorted((u, v))
        for j in range(1, min(u, limit)+1):
            ex[j] -= 1
            if v+j <= limit:
                ex[v+j] += 1
    vec = [1]+[0]*limit
    for i, e in enumerate(ex):
        for _ in range(-e):
            for j in range(i, limit+1):
                vec[j] += vec[j-i]
        for _ in range(e):
            for j in range(limit, i-1, -1):
                vec[j] -= vec[j-i]
    return vec


def evaluate(formula, a, b, m, n):
    cap = (a*b-m-n)//2
    out = [0]*(cap+1)
    for p, rect, num, den in formula(a, b, m, n):
        if p > cap:
            continue
        ds = first_differences(rect, num, den, cap-p)
        for j, val in enumerate(ds, p):
            out[j] += val
    return out


def verify(a, b, m, n):
    left = evaluate(original, a, b, m, n)
    right = evaluate(reflected, a, b, m, n)
    assert left == right
    B = start(a, m, n)
    assert B < len(left) and not any(left[:B]) and left[B] == 1
    K, L = limits(a, b, m, n)
    assert min(left[B:B+K+1]) > 0 and min(left[:B+L+1]) >= 0
    exceptions = [j for j in range(B, len(left)) if left[j] <= 0]
    assert exceptions == ([len(left)-1] if (n == 1 and m == a-2 and
                          b == a+1 and a % 4 == 1 and not (a*b-m-n) % 2) else [])
    print((a, b, m, n), "first", B, "strict through", min(B+K, len(left)-1),
          "nonnegative through", min(B+L, len(left)-1), "last", len(left)-1,
          "exceptions", exceptions, flush=True)
    for i in sorted({B-1, B, min(B+K, len(left)-1), len(left)-1}):
        print("B", i, "difference", left[i], flush=True)


if __name__ == "__main__":
    for data in [(24, 27, 19, 17), (30, 35, 25, 20), (41, 42, 39, 1),
                 (64, 72, 55, 46), (100, 103, 86, 83)]:
        verify(*data)
