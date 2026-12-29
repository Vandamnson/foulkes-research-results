"""Arithmetic bounds for Sections 2, 4 and 6. Use worst-case rounding."""
from math import isqrt


def ceiling_sqrt(x):
    return 1 + isqrt(x - 1)


for g in range(21, 50001):
    G = g + 1
    M = 2 * G - 1
    budget = G * max(210, 20 * ceiling_sqrt(G))
    assert (38 * budget < 225 * G**2) == (g >= 35)
    for n in (g, G):
        d = ceiling_sqrt(16 * n)
        d += d % 2
        s = (3 * n + d) // (d + 1)
        L = d + 3 * s - 3
        P = 2 * L * (n - 1) + L + 3 * s * (M - 1)
        assert P <= budget
        assert P**2 <= 400 * G**3
    assert 2 * (g - 3) > g
    assert 3 * (G - 3) > 2 * g
    assert g // 3 >= 7

    # Treat P_g and P_G as large as W for the remaining inequalities.
    for W in {budget, 210 * G}:
        S = 5 * W
        H = 4 * W + 12 * M
        small = S - 165 * G
        assert small - 15 * G > H and H < S
        assert 38 * W - 1 - g > 34 * W
        for q in range(12):
            X = 12 - q
            start = 4 * W + q * (M - 1)
            P = small - q - G * X
            P -= (P - start) % M
            assert P >= start
            assert G * X + M + g < 15 * G
            assert P + q - g > small - 15 * G
            assert P + q + G * X <= small
            K = P + 2 * q + X
            assert P + q + X - K + 12 == X
            assert max(K, P + q + X + g + 11) < 6 * W

        K = 32 * W
        B0 = 4 * (W + 3)
        assert 38 * W - 1 > S + K + M
        assert K + M + g - 1 < 34 * W
        assert K - B0 - (S + 4 * M) > 4 * M
        assert 10 * (B0 // 2 + 4 * M) < 21 * W
        # Test rational lower bounds without rounding.
        assert 10 * (K - 2 - 3 * S) > 6 * 26 * W
        assert 10 * (K - 10 * M) > 5 * 26 * W
        assert 10 * (K - 12 * M) > 12 * 26 * W
        assert 20 * (K - 1) > 17 * K
        assert K > 10 * M

print("Checked both ranks and all 12 pair counts for 21 <= g <= 50000")
print("First improvement on 225(g+1)^2 in this range occurs at g=35")
