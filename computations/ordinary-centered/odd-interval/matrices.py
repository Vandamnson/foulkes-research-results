"""Matrix pivots, substitution equivariance and rank on the boundary."""
from math import prod
from random import Random


def det(mat):
    a = [row[:] for row in mat]
    n = len(a)
    s, prev = 1, 1
    for i in range(n-1):
        if a[i][i] == 0:
            j = next((j for j in range(i+1, n) if a[j][i]), None)
            if j is None:
                return 0
            a[i], a[j] = a[j], a[i]
            s *= -1
        for j in range(i+1, n):
            for k in range(i+1, n):
                a[j][k], rem = divmod(a[i][i]*a[j][k]-a[j][i]*a[i][k], prev)
                assert rem == 0
        prev = a[i][i]
    return s*a[-1][-1]


def add(x, y):
    return [a+b for a, b in zip(x, y)]


def combine(c, mat):
    return [sum(a*b for a, b in zip(c, col)) for col in zip(*mat)]


def cleared(u, X):
    # Last two columns are test values outside the pivot.
    P = [v[:-2] for v in X]
    ell = len(P)
    num = [det(P[:i]+[u[:-2]]+P[i+1:]) for i in range(ell)]
    return [det(P)*x-y for x, y in zip(u, combine(num, X))]


def test(rng, d, ell):
    def draw(n):
        return [rng.randint(-3, 3) for _ in range(n)]
    h = rng.randrange(d)
    # Cyclic Vandermonde after scaling the rows by powers of d.
    vals = [1+(h+i)%d for i in range(ell)]
    X = [[x**i for x in vals]+draw(2) for i in range(ell)]
    D = det([v[:-2] for v in X])
    assert D == prod(y-x for i, x in enumerate(vals) for y in vals[i+1:]) != 0
    u = draw(ell+2)
    a = cleared(u, X)
    assert not any(a[:-2])
    assert cleared(add(u, combine(draw(ell), X)), X) == a
    # GL(Z) covariance of the clearing, including a row permutation.
    Y = [v.copy() for v in X]
    Y[0] = add(Y[0], Y[1])
    Y[0], Y[1] = Y[1], Y[0]
    assert cleared(u, Y) == [-x for x in a]
    for i in range(ell):
        row = [int(i == j) for j in range(ell)]+[0, 0]
        assert not any(cleared(row, X)[:-2])
    return any(a)


if __name__ == "__main__":
    rng = Random(20709)
    n = nonzero = 0
    for ell in range(2, 11):
        for i in range(35):
            nonzero += test(rng, 41, ell)
            n += 1
    print("matrix substitutions", n, "nonzero tests", nonzero)
    for d in (23, 41, 73):
        for ell in range(2, 19):
            # A 12 column has derivative (u2,-u1) per core direction.
            # For h=1 and 2 this gives an invertible two by two block.
            # The remaining columns have one diagonal derivative each.
            for i in range(1, d+1):
                t = [1+(d-1)*(i == h) for h in (1, 2)]
                M = [[h*t[h-1], -t[h-1]]+[0]*ell for h in (1, 2)]
                M += [[rng.randrange(100), 0]+[-d*(i == j) for j in range(ell)]
                      for i in range(ell)]
                assert abs(det(M)) == prod(t)*d**ell
        print("d and derivative blocks", d, 17*d)
