"""Check (15)-(17) and the one-box mean bounds by semistandard branching."""
from fractions import Fraction as F
from functools import cache
from math import factorial as fac, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"alternating-columns"))
from alternating import dim, partitions, interlace
assert __debug__


def test(q, length, cutoff, cap):
    @cache
    def scalar(t, l):
        # Value and q times first derivative.
        if not t:
            return 1, 0
        if len(t) > l:
            return 0, 0
        a = b = 0
        for s in interlace(t):
            shift = (l-1)*(sum(t)-sum(s))
            x, y = scalar(s, l-1)
            a += x*q**shift
            b += (y+shift*x)*q**shift
        return a, b

    @cache
    def weights(t):
        a, b = scalar(t, length)
        N = sum(i*v for i, v in enumerate(t))
        kept = sum(i*v for i, v in enumerate(t[:cutoff]))
        stripped = a/q**N
        modified = stripped*q**kept
        assert modified >= a
        assert (modified == a) == (len(t) <= cutoff)
        return modified, stripped, F(b, a)

    assert q**(-cutoff)/(1-q**(length-cap+1)) <= 3
    cols = edges = tall = truncated = 0
    for h in range(1, cap+1):
        for tau in partitions(h, h):
            old, z, mean = weights(tau)
            v = len(tau)
            bar = tuple(i-1 for i in tau if i > 1)
            rem, zz, _ = weights(bar)
            exterior = weights((1,)*v)[1]
            assert old/rem <= z/zz <= exterior <= 1/prod(1-q**j for j in range(1, v+1))
            cols += 1
            tall += v > cutoff
            for s in interlace(tau):
                if sum(s) != h-1:
                    continue
                new, _, small = weights(s)
                cost = q**(-cutoff)*(1-q)/(1-q**(length-v+1))
                assert new/old <= cost*F(dim(s)*h, dim(tau))
                assert abs(mean-small) <= v-1+4*q/(1-q)
                edges += 1
                truncated += v > cutoff
    print("q length cutoff", q, length, cutoff, "columns", cols, "tall", tall,
          "edges", edges, "from tall diagrams", truncated)


if __name__ == "__main__":
    test(F(7, 8), 23, 3, 11)
    test(F(15, 16), 32, 5, 12)
    test(F(7, 8), 30, 1, 13)
