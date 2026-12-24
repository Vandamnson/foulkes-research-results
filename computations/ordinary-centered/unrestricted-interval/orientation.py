"""Check the oriented Laurent approximation in exactly rational arithmetic."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
assert __debug__


def approx(u, orientation, M=8, D=63):
    v = 1/u if orientation else u
    R = (M-v)/(1+M)
    w = sum((R**j for j in range(D+1)), Q(0))/(1+M)
    return (v if orientation else 1)*w, R**(D+1)


def block(X, Y, orient):
    out = Q(1)
    for x, y in product(X, Y):
        v, _ = approx(y/x, orient)
        out *= v
    return out


def main():
    stats = Counter()
    for a, b, delta in product((-80, -9, 0, 5, 71), repeat=3):
        x = Q(2)**a
        y = Q(2)**b
        u = y/x*(1+Q(delta, 1000))
        f, rem = approx(u, b > a)
        assert (1+u)*f == 1-rem
        assert 0 <= rem <= Q(8, 9)**64 and f > 0
        stats["remainder identities"] += 1
        stats["used inverse orientation"] += b > a
        stats["large log gaps"] += abs(a-b) > 70
    for a, b in product((-50, 0, 50), repeat=2):
        X = (Q(2)**a, Q(101, 100)*Q(2)**a)
        Y = (Q(2)**b, Q(99, 100)*Q(2)**b)
        orient = b > a
        result = block(X, Y, orient)
        for x, y in product((X, X[::-1]), (Y, Y[::-1])):
            assert block(x, y, orient) == result
            stats["within-group permutations"] += 1
    for k, v in sorted(stats.items()):
        print(k, v)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
