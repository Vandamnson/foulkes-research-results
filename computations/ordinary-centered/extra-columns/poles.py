"""Exact pole specialization of the two possible pairs of subset products."""
from fractions import Fraction
from functools import cache
from math import prod
from itertools import product
from collections import Counter
assert __debug__


@cache
def levels(q, d, parity, bound):
    # Coefficient of w^k by inserting one level at a time.
    value = [1]+[0]*bound
    for i in range(d):
        x = q**i
        for k in (range(bound, 0, -1) if parity else range(1, bound+1)):
            value[k] += value[k-1]*x
    return value


def test(q, cap):
    stats = Counter()
    for c in range(5):
        for d in range(max(1, c), 6):
            signs = [1]*c+[-1]*(d-c)
            for index, sign in enumerate(signs):
                others = signs[:index]+signs[index+1:]
                for pole in (-1, -q**(-sign)):
                    second = pole != -1
                    # Companion denominator and the scalar difference.
                    other = 1+pole*(1 if second else q**sign)
                    assert (1-q)/other == (1 if (second == (sign == -1)) else -q)
                    for s in others:
                        # Identify which remaining linear denominator cancels.
                        root = -1/pole if s == sign else -pole
                        assert root == (q**s if second else 1)
                        stats["linear cancellations"] += 1
                    for subset in product(range(2), repeat=len(others)):
                        delta = sum(x*t for x, t in zip(subset, others))
                        e = (c+sum(subset)) % 2
                        for f in [6, 11, 17]:
                            m = f-c+1+delta
                            v1 = levels(q, m, e, cap)
                            v2 = levels(q, m+sign, 1-e, cap)
                            # An extra level in the factor using this letter
                            # has the opposite parity and negative variable.
                            power = (-1 if sign == 1 else 0) if second else min(m, m+sign)
                            exterior = (1-e if sign == 1 else e)
                            z = q**power*(-1 if sign == 1 else 1)
                            for r in range(cap+1):
                                got = sum(v1[r-k]*v2[k]*pole**k for k in range(r+1))
                                want = 0 if exterior and r > 1 else z**r
                                assert got == want, (c, d, sign, pole, r, got, want)
                                stats["low" if second else "high"] += 1
    print("q", q, "cap", cap, dict(stats), flush=True)


if __name__ == "__main__":
    for x in (Fraction(1, 2), Fraction(7, 8), Fraction(-4, 5)):
        test(x, 7)
