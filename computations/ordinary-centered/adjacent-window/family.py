"""Verify the consecutive-power example including the cyclic minor assignments."""
from math import comb as C, isqrt


def verify(v, w):
    b = 24*v
    a = b-1
    parts = [(b+4+w, 1), (b+4, 9*v-1), (b, 15*v-6),
             (b-w, 1), (20*v, 3), (0, 1)]
    assert all(x % 2 == 0 for x, _ in parts)
    assert all(x >= y for (x, _), (y, _) in zip(parts, parts[1:]))
    assert sum(n for x, n in parts) == a
    assert sum(x*n for x, n in parts) == a*b
    assert sum(n*max(0, x-b) for x, n in parts) == 36*v+w
    assert sum(n*(max(0, x-b-4)+max(0, b-x)) for x, n in parts[:-2]) == 2*w
    assert sum(n*max(0, b+1-x) for x, n in parts[:-2]) == 15*v-5+w
    if v <= 15:
        slots = [0]*a
        j = h = 0
        for (x, n), (y, _) in zip(parts, parts[1:]):
            h += n
            for _ in range((x-y)//2):
                band = {(j+l) % a for l in range(h)}
                assert len(band) == h
                for i in band:
                    slots[i] += 1
                j = (j+h) % a
        assert slots == [b//2]*a


if __name__ == "__main__":
    for v in range(1, 10001):
        for w in (0, 2*isqrt(v)):
            verify(v, w)
    R, R0 = (sum(C(4, i)*C(f-1+n+i, n+i) for i in (0, 2, 4))
             for f, n in [(5, 1), (4, 0)])
    assert R-R0-3-25-16+2 == 203
    print("members", 20000, "cyclic placements", 30)
    print("target and source sector dimensions", R, R0, "growth exponent", 203)
