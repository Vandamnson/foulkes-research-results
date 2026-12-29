"""Stress the conservative integer bounds in Appendix A at small ranks."""
for m in range(3, 300):
    n = m - 1
    # Scalar padding. Use the largest n and p0 for each m.
    assert (10000 * n**2 + 2 * n + 2) * 11 <= 10 * m**11
    assert 120 * n < m**7
    assert 20000 * n**2 + 4 * n <= m**12
    assert 2 * n + 2 * m**12 + 4 <= m**14
    assert 100 * n**2 * (m**38 + 10000 * n**2) <= 10000 * n**2 * m**38
    assert m**52 >= 2 * n * m**40
    assert m**40 >= 10000 * n**2

    # Initial levels, common high degree and the reserve for coefficient tests.
    reserved = 100 * n**2 + 2 * m + 4
    assert reserved <= m**7
    assert m**61 + 2 * m <= m**62
    assert m**60 + 4 * m**3 <= m**61
    assert m**60 - 2 * m >= m**52 * reserved
    assert m**10 > 4 * reserved
    assert m**10 >= 20 * m**2
    assert 20 * m**10 + m + 1 <= m**13
    assert m**52 * m**13 + 4 * m**3 <= m**66
    assert m**66 * m**61 * m <= m**128
    assert m**128 + m**12 * m**13 <= m**129
    assert m**324 >= 4 * m**132

    # Central rectangle with no exceptions, then bounded exceptions.
    for exponent in (0, 214):
        z = m**exponent
        tau = (m**2 + m) * m**62 + z
        assert tau <= m**(exponent + 66)
        h = 100 * n**2 + 4 + m * z + (m + 1) * tau
        assert h <= m**(exponent + 70)
        width = m**(exponent + 123) + 2 * m
        assert width <= m**(exponent + 124)
        assert tau * width <= m**(2 * exponent + 190)
        assert m**(2 * exponent + 208) - tau * (1 + width) > m**62 * (m**62 + 2 * m)
        assert 2 * m * z * 10000 * n**2 <= m**(2 * exponent + 210)
    assert m**210 + m + 2 * m**2 <= m**211
    assert 2 * m**2 + m + m**2 * m**211 <= m**214
    assert m**643 > m**(2 * 214 + 210)
    assert m**650 >= 2 * m**645
    assert m**1000 > 26 * m
    assert m**1000 // 2 > m**137
    assert 2 * 2**9 < m**1000

print("Checked integer budgets for 3 <= m <= 299, including both residual stages")
