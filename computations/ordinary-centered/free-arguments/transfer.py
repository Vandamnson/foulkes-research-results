"""Verify the factorial calculation and exhibit the sharp local drop."""
from math import comb, factorial, prod

assert __debug__


def fall(x, i):
    return prod(range(x-i+1, x+1))


def expansion(c):
    # Expand the spectrum polynomial in the basis of round-trip transfers.
    p = [1]
    for i in range(c, -1, -2):
        q = [0]*(len(p)+1)
        for j, u in enumerate(p):
            q[j] += (j*(j+1)-i*(i+1))*u
            q[j+1] += u
        p = q
    return p


def R(c, A):
    n = c//2+1
    if c % 2:
        return factorial(n)*fall(A-n-1, n)
    return factorial(n)*A*fall(A-n-1, n-1)


def compare(c):
    p = expansion(c)
    n = len(p)-1
    for j in range(0, c+12):
        assert sum(u*fall(j+t, 2*t) for t, u in enumerate(p)) == prod(
            j*(j+1)-s*(s+1) for s in range(c, -1, -2))
    for A in range(2*n+7):
        assert sum(u*fall(A, t)*factorial(t) for t, u in enumerate(p)) == R(c, A)
    count = 0
    for B in range(0, 17):
        for A in range(c+2+B, c+10+B):
            direct = sum(u*fall(A, t)*fall(B+t, t) for t, u in enumerate(p))
            values = [R(c, A-s) for s in range(min(n, B)+1)]
            total = 0
            for l in range(len(values)):
                assert values[0] >= 0
                total += values[0]*comb(B, l)*comb(A, l)
                values = [x-y for x, y in zip(values, values[1:])]
            assert total == direct > 0
            count += 1
    return count


def sharp(c, r):
    # u=e_1, x=(1,X), y=(1,Y). Terms are indexed by X degree.
    a = r+c
    g = [comb(r+min(i, c-i)-1, min(i, c-i)) for i in range(c+1)]
    p = [0]*(a+1)
    for i, v in enumerate(g):
        for j in range(r+1):
            p[i+j] += v*(-1)**j*comb(r, j)
    assert p == [-v for v in p[::-1]]
    # E_{u y} multiplies this term by the exponent of y_1.
    q = [i*v for i, v in enumerate(p)]
    order = lambda vals: next(i for i, v in enumerate(vals) if v)
    assert order(p) == 0 and order(q) == c//2+1
    return order(q), q[order(q)]


if __name__ == "__main__":
    print("positive transformed scalars:", sum(compare(c) for c in range(1, 81)))
    cases = [(c, r) for c in range(1, 61) for r in range(3, 42, 2)]
    for c, r in cases:
        sharp(c, r)
    print("sharp local drops:", len(cases))
    print("a r c drop first_nonzero")
    for c in [1, 2, 3, 4, 5, 8, 11, 16, 20]:
        print(c+23, 23, c, *sharp(c, 23))
