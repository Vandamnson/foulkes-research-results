"""Test passage from a weight bound to constituents and two fixed counts."""
from itertools import product
assert __debug__


def dim(p):
    return p[0]-p[1]+1


def weights(p):
    return [(p[0]-i, p[1]+i) for i in range(dim(p))]


def constituents(alpha, p):
    return [(alpha[0]-p[1]-i, alpha[1]-p[0]+i)
            for i in range(min(dim(alpha), dim(p)))]


def test():
    checked = limits = 0
    for i in range(12):
        for j in range(i+1):
            p = i, j
            for d in range(9):
                alpha = 45+d, 45
                labels = constituents(alpha, p)
                assert sum(map(dim, labels)) == dim(p)*dim(alpha)
                assert all(v[0]-v[1] <= d+i-j for v in labels)
                # A constituent of gap at least t gives a monomial of
                # coordinate difference at least t. Dimension loss is polynomial.
                for t in range(16):
                    if i-j >= t:
                        assert sum(a-b >= t for a, b in weights(p)) >= 1
                        limits += 1
                for lam in labels:
                    assert all(sum(w) == sum(alpha)-sum(lam) for w in weights(p))
                    for r, parity in product([6, 9, 12], [0, 1]):
                        if not parity:
                            sites = 2*alpha[0]+6
                            pair = lam[1]-r
                        else:
                            sites = sum(alpha)-sum(p)+d-4
                            pair = r
                        singles = tuple(v-pair for v in lam)
                        empty = sites-pair-sum(singles)
                        assert min(*singles, empty, pair) >= 0
                        assert tuple(x+pair for x in singles) == lam
                        if parity:
                            assert empty-r == sites-sum(lam)
                        else:
                            assert singles[1] == r and singles[0]-r == lam[0]-lam[1]
                        checked += 1
    print("fixed occupation assignments", checked, "highest weight bounds", limits)


if __name__ == "__main__":
    test()
