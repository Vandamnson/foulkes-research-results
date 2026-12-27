"""The numerical hypotheses, transverse cofactor frames and separating vectors."""
from fractions import Fraction
from functools import cache
from math import comb, factorial, prod
from random import Random

assert __debug__


def lower(a, r, l):
    h = (a-r)//2+1
    if l == 1:
        return r-1
    return r-1-min(2, h)-(l-2)*h


def ratio(a, r, k, q):
    term = Fraction(1)
    value = 0
    for i in range(1, k+1):
        term *= Fraction((q+i-1)*(k-i+1)*(a-r+1), i*(a-k+i))
        value += term
    return value


def allowed(a, r, m):
    return (2*m <= a and lower(a, r, 2*m) >= 2
            and all(ratio(a, r, k, 2*m-2*k) < 1 for k in range(1, m)))


def simple(a, r, m):
    return m == 1 or a >= (a-r+1)*m*m+m-1


def cutoff(a, r, test):
    k = 1
    while test(a, r, k+1):
        k += 1
    return k


def det(rows):
    matrix = [list(row) for row in rows]
    n, prev, sign = len(matrix), 1, 1
    for i in range(n-1):
        if not matrix[i][i]:
            j = next((j for j in range(i+1, n) if matrix[j][i]), None)
            if j is None:
                return 0
            matrix[i], matrix[j] = matrix[j], matrix[i]
            sign *= -1
        pivot = matrix[i][i]
        for j in range(i+1, n):
            for k in range(i+1, n):
                v = pivot*matrix[j][k]-matrix[j][i]*matrix[i][k]
                assert v % prev == 0
                matrix[j][k] = v//prev
        prev = pivot
    return sign*matrix[-1][-1]


def frame(a, m):
    n = a//2
    b = n+1-m
    # A is first. The last m of the B coordinates are omitted.
    y = [0]*n+[1]*b+[0]*(m-1)+[-b]
    transverse = [y]
    for i, j in [(0, n), (n+1, a)]:
        for t in range(i, j-1):
            transverse.append([int(h == t)-int(h == j-1) for h in range(a)])
    assert len(transverse) == a-2
    rng = Random(29*a+m)
    x = [rng.randrange(1, 10) for _ in range(a)]
    rows = [x]+transverse
    minors = [(-1)**j*det([u[:j]+u[j+1:] for u in rows]) for j in range(a)]
    expected = [sum(x[n:])]*n+[-sum(x[:n])]*(n+1)
    assert minors == expected or minors == [-v for v in expected]


def coefficient(a, m):
    n = a//2
    p = 2*m-1
    b = n+1-m
    v = (a-5*p)//2
    assert v >= 0 and b >= p
    # Classes of sites: exceptional A, remaining A, active B.
    # 'one' records whether the site with target exponent 3 is still available.
    # d is its actual exponent, f is the number of exponent-one B sites.
    @cache
    def count(pairs, squares, one, other, blue, d, f):
        if pairs == squares == 0:
            A = a-d-2*(n-1-other)
            B = 2*blue+f
            num = factorial(A)*factorial(B)
            den = factorial(3-d)*2**(other+blue)
            assert num % den == 0
            return num//den
        ans = 0
        if pairs:
            # First term with i in B, j anywhere else. Its sign is negative.
            if blue:
                ans -= blue*count(pairs-1, squares+1, one, other, blue-1, d, f)
            # Second term with i the exceptional site, j in B.
            if one and blue:
                ans -= blue*count(pairs-1, squares, 0, other, blue-1, 3, f+1)
        else:
            if one:
                ans += count(0, squares-1, 0, other, blue, 2, f)
            if other:
                ans += other*count(0, squares-1, one, other-1, blue, d, f)
            if blue:
                ans += blue*count(0, squares-1, one, other, blue-1, d, f)
        return ans
    answer = count(p, v, 1, n-1, b, 0, 0)
    assert answer < 0
    return answer


if __name__ == "__main__":
    checked = 0
    for a in range(6, 202):
        for r in range(5, a, 2):
            m = cutoff(a, r, simple)
            assert allowed(a, r, m)
            checked += 1
    print("simple bound checked at", checked, "pairs")
    print("a r simple_M path_M")
    for a, r in [(9, 5), (15, 11), (21, 15), (31, 25), (99, 93),
                 (150, 141), (401, 395), (1001, 995), (2001, 1995)]:
        print(a, r, cutoff(a, r, simple), cutoff(a, r, allowed))
    print("a M min_order exact_coefficient")
    for a, m in [(9, 1), (11, 1), (19, 2), (21, 2), (29, 2), (65, 3), (115, 4)]:
        r = a-(4 if m == 1 else 6)
        if a <= 31:
            frame(a, m)
        assert allowed(a, r, m)
        print(a, m, r, coefficient(a, m))
