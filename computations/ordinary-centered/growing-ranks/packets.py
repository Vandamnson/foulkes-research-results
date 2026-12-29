"""Check the directed packets and the lattices of admissible orders."""
from math import gcd, lcm


def round_up(x, step):
    return ((x + step - 1) // step) * step


def representation(n, k, length):
    e = gcd(k, k + 2)
    u, v = k // e, (k + 2) // e
    b0 = 2 + u
    b = b0 + ((length // e - b0 * v) * pow(v, -1, u)) % u
    a = (length // e - b * v) // u
    assert a * k + b * (k + 2) == length
    assert a >= 2 and b >= b0
    assert (a + v) * k + (b - u) * (k + 2) == length
    assert (a + v + b - u) - (a + b) == 2 // e
    assert 10 * n * (a + b + 2 // e) <= length <= 15 * n * (a + b)


cases = 0
for n in range(1, 61):
    for g in range(n):
        e = gcd(g, 2)
        lengths = [10000 * n**2, 10000 * n**2 + e]
        if g:
            lengths.append(round_up(lengths[0], 2 * g))
        for i in range(n):
            k = 10 * n + g % 2 + 4 * i
            for length in lengths:
                representation(n, k, length)
        for q in range(g + 1, n + 1):
            p = q - g
            size = round_up(20000 * n**2, 2 * e * p)
            representation(n, 10 * n + g % 2 + 4 * (n - 1), size // 2)
            cases += 1
            if g == 0:
                for j in range(1, 4):
                    degree = 2 * q * j
                    assert degree % q == 0 and (degree // q) % 2 == 0
                continue
            ell = gcd(2 * q, g)
            step = lcm(2, ell)
            period = 2 * g // ell
            assert 2 * g % period == 0 and step <= 2 * g and period % 2 == 0
            for j in range(1, 4):
                degree = step * j
                allowed = [h for h in range(0, 2 * g, 2) if (q * h - degree) % g == 0]
                assert allowed == list(range(allowed[0], 2 * g, period))
                for t in (0, 2, 18):
                    assert (p * 2 * j - g * t) % step == 0

print("Packet and congruence tests for 1 <= n <= 60 and 0 <= g < n")
print("Checked height triples", cases)
