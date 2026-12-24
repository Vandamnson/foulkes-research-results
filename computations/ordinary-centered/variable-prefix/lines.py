"""Quantify disagreement on scalar lines, including ties and clipped lines."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
assert __debug__


def check():
    stats = Counter()
    for den in (3, 8, 13, 24):
        for slope in (1, 2, 4):
            for first in range(1, den+1):
                for second in range(-2, den+1):
                    for other_slope in (1, 2, 3, 5):
                        # Work in numbers of scalar steps, then convert to p-cost.
                        b = Q(first, slope)
                        c = max(0, Q(second, other_slope))
                        for tie in (0, 2, 4):
                            loss = 0
                            for x in range(den+1):
                                r = first-x*slope
                                s = second-x*other_slope
                                # Minimize loss pointwise under the half-space conditions.
                                occ = (tie if s == 0 else
                                       4 if s > 0 and r >= 0 else
                                       0 if s < 0 and r <= 0 else 2)
                                loss += max(0, r)*4-r*occ
                            assert loss >= slope*max(0, abs(c-b)-3)**2
                            stats["line inequalities"] += 1
                            stats["clipped alternative"] += c == 0
                            stats["positive lower bound"] += abs(c-b) > 3
                            stats["rounding needed"] += not loss and c != b
    for cap in (24, 40, 80):
        for x, y, z in product(range(2, cap-1, 3), (1, 2, 3), (-1, 0, 1)):
            # Work at integer costs x and x+z over two different scalar slopes.
            b = Q(cap, y)
            c = Q(cap, 2)
            h = max(1, cap//(2*x))
            assert 4*h*x >= cap and h*x < cap
            a = Q(cap-x*h, y)
            d = Q(cap-(x+z)*h, 2)
            assert a > 0 and d > 0
            d0 = Q(y, 2)-1
            di = Q(y*(x+z), 2*cap)-Q(x, cap)
            assert (d-a)/b == d0-h*di
            assert abs(di)*Q(cap, x) <= 4*(abs(d-a)+abs(c-b))/b
            stats["slope recoveries"] += 1
    assert min(stats.values()) > 0
    for name, count in sorted(stats.items()):
        print(name, count)


if __name__ == "__main__":
    check()
