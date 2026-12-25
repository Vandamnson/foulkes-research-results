"""Calculate the stable multiplicity in the binary full rectangle with a single W letter."""
from collections import Counter
from itertools import combinations

# Weights record defect, W degree and SL(2) exponent (x,x^{-1}).
Y = (-2, 0, 2)


def generators():
    even, odd = Counter(), Counter()
    for i in range(4):
        for I in combinations(Y, i):
            for j in range(i+2):
                if i == 1 and j == 0:
                    continue
                for b in range(i+2-j):
                    h = i+1-j-2*b+sum(I)
                    (even if i % 2 else odd)[(i-1, j, h)] += 1
    for y in Y:
        for j, h in ((0, -1), (0, 1), (1, 0)):
            odd[1, j, y+h] -= 1
    for h in (-1, 1):
        even[0, 1, h] -= 1
    assert min(even.values()) >= 0 and min(odd.values()) >= 0
    assert all(d+j > 0 for d, j, _ in even)
    return tuple(even.elements()), tuple(odd.elements())


def coefficients(Lmax, Emax):
    even, odd = generators()
    A = Counter({(0, 0, 0): 1})
    for a, b, k in sorted(odd):
        new = A.copy()
        for (d, j, x), c in A.items():
            if d+a <= Lmax and j+b <= Emax:
                new[d+a, j+b, x+k] += c
        A = new
    for a, b, k in sorted(even, reverse=True):
        new = Counter()
        for (d, j, x), c in A.items():
            while d <= Lmax and j <= Emax:
                new[d, j, x] += c
                d, j, x = d+a, j+b, x+k
        A = new
    return A


def value(A, a, g, E, u=0, v=0):
    d = g+2
    c = a+d-1
    L = 2*(d-1)+E-u-v
    assert c % 2 and (a+L) % 3 == 0 and u >= v >= 0
    m = (a+L)//3
    assert m <= a-3 and c-E >= u and m >= L+2+E
    # The auxiliary highest weight is (u,v). It asks for binary type u-v.
    k = u-v
    return A[L, E, k]-A[L, E, k+2]


if __name__ == "__main__":
    print("even and odd variable counts", *(len(v) for v in generators()))
    A = coefficients(20, 12)
    from pathlib import Path
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cubic-projection"))
    from counts import multiplicity
    tested = 0
    for a in [5, 7, 9, 11]:
        c = a+2
        for m in range(1, 5):
            for E in [1, 2]:
                L = 3*m-a
                if a < 3+m or m < L+2+E or L < -3:
                    continue
                for u in range(c-E, -1, -1):
                    v = 4+E-L-u
                    if 0 <= v <= u:
                        exact = multiplicity(a, (c-v, c-u, E), (3,)*m, 1)
                        assert value(A, a, 1, E, u, v) == exact
                        tested += 1
    print("mixed comparisons", tested)
    for a, g, E in [(101, 1, 12), (107, 1, 12), (103, 1, 4), (104, 2, 4)]:
        m = (a+2*g+2+E)//3
        s = value(A, a, g, E)
        print("a g E m S", a, g, E, m, s)
        assert s > 0 and a >= g+2+7*E//2+56
