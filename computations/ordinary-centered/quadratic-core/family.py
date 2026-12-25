"""Exact checks for the binary source, and dimensions used in the comparison."""
from fractions import Fraction
from math import comb, prod


def binary(n, s, j):
    # S^n(S^s C^2). Highest multiplicity is the adjacent weight difference.
    tab = [[0]*(j+1) for _ in range(n+1)]
    tab[0][0] = 1
    for v in range(s+1):
        for k in range(1, n+1):
            for h in range(v, j+1):
                tab[k][h] += tab[k-1][h-v]
    return tab[n][j]-tab[n][j-1]


def gaussian(n, s, j):
    # Truncate (1-z) times the Gaussian polynomial just after degree j.
    coeff = [1, -1]+[0]*(j-1)
    for k in range(1, n+1):
        for t in reversed(range(s+k, j+1)):
            coeff[t] -= coeff[t-s-k]
        for t in range(k, j+1):
            coeff[t] += coeff[t-k]
    return coeff[j]


def family(i, n):
    a = i*n-4
    b, c = a+1, a+2
    X = a-n
    s = i+1
    assert c % 2 == 0 and a-2 >= n
    assert n*(c+i)+(a-2-n)*c == a*b
    assert X >= 8*i-1 and n*s-2*(n+2) == X
    assert X+n*s == 2*c
    # The source expression uses binary highest vectors with second parts 2,4.
    assert binary(2, s, 2) == binary(2, s, 4) == 1
    mult = binary(n, s, n+2)
    assert mult == gaussian(n, s, n+2) >= 1
    print("i n a", i, n, a, "empty", X, "charge", 3*i,
          "binary multiplicity before lifting", mult)


def dimension(label, D):
    return prod(Fraction(D+j-i, x-j+sum(y >= j for y in label[i:])+1)
                for i, x in enumerate(label, 1) for j in range(1, x+1))


def compare(p, D):
    n = 2*p+9
    for label in [(n,), (n,)*p, tuple(range(p, 0, -1)), (n, 1, 1)]:
        ratio = dimension(label, D)/dimension(label, p)
        by_weyl = prod(Fraction(j-i+x, j-i)
                       for i, x in enumerate(label, 1) for j in range(p+1, D+1))
        assert ratio == by_weyl
        assert ratio >= Fraction(D+sum(label), D)**(D-p)


if __name__ == "__main__":
    for i, n in [(4, 12), (6, 14), (12, 12), (20, 30), (50, 50), (100, 100)]:
        family(i, n)
    for p in range(4, 13):
        compare(p, comb(p+2, 2))
    for p in (16, 20, 25):
        compare(p, comb(p-4-p//8+2, 2))
    print("full and reduced symmetric degrees, 48 exact hook and Weyl ratios")
