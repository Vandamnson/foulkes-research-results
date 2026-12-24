"""Ordered completion counts with two singleton types and repeated labels."""
from itertools import product, permutations
from fractions import Fraction as F
from collections import Counter
from math import perm
assert __debug__


def main():
    # A pair occupied in either color cannot receive another insertion.
    # Counts larger than one are allowed, including both colors at once.
    alphabet = [(0,0), (1,0), (0,1), (1,1), (2,0), (0,1000)]
    size = 6
    forward = backward = paths = heavy = 0
    worst = F(0)
    for b1, b2 in [(0,0), (1,0), (0,1), (1,1), (2,0), (2,1), (1,2)]:
        b = b1+b2
        colors = ((1,0),)*b1+((0,1),)*b2
        hits, mass = Counter(), Counter()
        total = 0
        for old in product(alphabet, repeat=size):
            free = [j for j,u in enumerate(old) if u == (0,0)]
            if len(free) < b:
                continue
            total += 1
            heavy += any(q >= 1000 for _,q in old)
            count = perm(len(free), b)
            for pt in permutations(free, b):
                z = list(old)
                for j, color in zip(pt, colors):
                    z[j] = color
                target = tuple(z)
                hits[target] += 1
                mass[target] += F(1, count)
                paths += 1
        for target, multiplicity in hits.items():
            # The eligible reverse labels have occupation precisely one
            # in one color and zero in the other.
            expected = perm(target.count((1,0)), b1)*perm(target.count((0,1)), b2)
            assert multiplicity == expected
            denominator = perm(target.count((0,0))+b, b)
            assert mass[target] == F(expected, denominator)
            worst = max(worst, mass[target])
        assert sum(mass.values()) == total
        forward += total
        backward += len(hits)
    print("old profiles with specified insertions", forward)
    print("profiles with an occupation of at least one thousand", heavy)
    print("ordered paths", paths)
    print("inverse counts and exact masses", backward)
    print("largest assigned mass on the six-pair test", worst)
    assert min(heavy, forward, backward) > 0 and paths > forward


if __name__ == "__main__":
    main()
