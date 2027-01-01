"""Independent character calculation via Newton identities and GL(3) branching."""
from functools import lru_cache
from shear import weights


def kostka(shape, weight):
    """Count interlacing patterns. The middle row is (p, a+b-p)."""
    u, v, w = shape
    a, b, c = weight
    assert u+v+w == a+b+c
    lo, hi = max(v, a+b-v, a, b), min(u, a+b-w)
    return max(0, hi-lo+1)


def multiplicity(n, cap, B, C):
    N, d = n*cap, B+C
    A = N-d
    assert A >= B >= C

    @lru_cache(None)
    def term(l, u, v):
        if not l:
            return int(u == v == 0)
        if u+v > l*cap:
            return 0
        total = 0
        for j in range(1, l+1):
            for i in range(1+min(cap, u//j)):
                for k in range(1+min(cap-i, v//j)):
                    total += term(l-j, u-i*j, v-k*j)
        assert total % l == 0
        return total // l

    higher = {}
    for t in range(d+1):
        for c in range(1+min(C, t//2)):
            if N-t < t-c:
                continue
            weight = N-t, t-c, c
            val = term(n, t-c, c)
            for shape, count in higher.items():
                if shape[2] <= c:
                    val -= count*kostka(shape, weight)
            assert val >= 0
            if val:
                higher[weight] = val
    return higher.get((A, B, C), 0)


def main():
    small = 0
    for n in range(1, 6):
        for cap in range(1, 6):
            for B in range(n*cap//2+1):
                for C in range(B+1):
                    if 2*B+C > n*cap:
                        continue
                    assert multiplicity(n, cap, B, C) == weights(n, cap, B, C)
                    small += 1
    print("small rank-three comparisons =", small)
    data = []
    for n, cap in [(14, 15), (15, 14), (15, 13)]:
        m = multiplicity(n, cap, 23, 16)
        assert m == weights(n, cap, 23, 16)
        print("sites, cap, multiplicity =", n, cap, m)
        data.append(m)
    assert data[1] >= data[0] > 0 and data[1]-data[2] >= 1
    print("target gain over source =", data[1]-data[0])
    print("target increment at fixed site count =", data[1]-data[2])


if __name__ == "__main__":
    main()
