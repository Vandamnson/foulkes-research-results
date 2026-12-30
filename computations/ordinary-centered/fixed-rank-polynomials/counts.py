"""Arithmetic sanity checks only. No symbolic inference from finite ranges."""
from math import isqrt

def prime(n):
    return n >= 2 and all((n % i for i in range(2, isqrt(n) + 1)))

def staircase(g):
    M = next((n - 1 for n in range(g + 2, 2 * g + 3) if prime(n)))
    Q = M if g >= 4 else 6
    return (M, 3 * Q + g + 1)

def check_endpoint(g, r, P):
    # The zero-petal endpoint of Section 11.
    M, B = staircase(g)
    R = 0
    count = []
    for p in range(P, -1, -1):
        u = max(P + 1, (R + M - 1) // M + (r + 1) * g)
        prev = R
        R = B + u * M + g * P * (g + r - 1)
        assert prev <= R and (u - (r + 1) * g) * M >= prev and (u > P)
        count.append((p, u, R))
    assert R <= (P + 1) * (B + M * (P + 2 + (r + 1) * g) + g * P * (g + r - 1))
    a = R + r + P * (g + r) + 2 * g + 2
    for p, u, Rp in count:
        for t in set([(p + r - 1) // r, p]):
            h = t * (g - 1) + p
            K = B + u * M + t
            assert R >= Rp >= B + u * M + g * h
            D = a + g - K
            assert B + g - 1 + u * M + r + h + t <= a + g
            common = a - (B - 1) - u * M - (h + t)
            assert common == D - g + 1 - h >= r
            current = [-1] + [h + common] * g
            Y = D
            T = [-1] + [D] * (g - 1)
            for i in range(g, 1, -1):
                assert Y > current[i]
                Y -= 1
                current[i] += 1
                for j in range(1, g - i + 1):
                    assert T[j] > current[i]
                    T[j] -= 1
                    current[i] += 1
            for j in range(1, g):
                assert T[j] > current[1]
                T[j] -= 1
                current[1] += 1
            assert Y == D - g + 1 and all((T[j] == D - g + j for j in range(1, g)))
            assert current[1] == D and all((current[i] == D - i + 2 for i in range(2, g + 1)))

def check_positive(g, r, c, P, q):
    # Positive petals and the double descent of equation (10).
    d = r - c
    s = q
    J = q
    D = (c + 1) * g
    np, nB = (3 * g + 11, 7 * g + q)
    Lmax = (P + 1) * (2 * q + s * (2 * J + D))
    A = g * (np + Lmax * nB + P * (g + r) + 2 * g + 2)
    Rmax = (P + 1) * (P + 1 + s * (D + A))
    L = R = 0
    for p in range(P, -1, -1):
        prevL, prevR = (L, R)
        L += 2 * q
        R += P + 1
        assert L >= 2 * q and R > P
        for m in range(s - 1, -1, -1):
            l = L + J + D
            u = R + D
            assert l - D >= prevL and u - D >= prevR
            assert l - D >= L + J and u - D >= R
            assert l - D - J >= 2 * q and u > P
            for t in set([(p + c - 1) // c, p]):
                spec = t * (g + d - 1) + p
                assert spec <= P * (g + r - 1) and spec <= p * (g + d)
                assert g * (np + l * nB + spec + 2 * g + 2) <= A
            L = l + J
            R = u + A
    assert L == Lmax and R == Rmax
if __name__ == '__main__':
    endpoints = positive = 0
    for g in range(3, 18):
        for r in range(1, 9):
            for p in [0, 1, 2, 5, 10, 19, 45]:
                check_endpoint(g, r, p)
                endpoints += 1
                for c in range(1, r):
                    for q in (1, 2, 5, 9):
                        check_positive(g, r, c, p, q)
                        positive += 1
    print(f'{endpoints} endpoint cases, {positive} positive-petal recursions passed')
