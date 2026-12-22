"""Hook ratios, all ties in a finite grid, and a square-complement identity."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import prod
from functools import cache
assert __debug__


def trans(shape):
    return tuple(sum(k >= j for k in shape) for j in range(1, max(shape, default=0)+1))


def index(shape):
    return sum(i*k for i, k in enumerate(shape))


def cells(shape):
    t = trans(shape)
    for i, k in enumerate(shape):
        for j in range(k):
            yield i, j, k-j+t[j]-i-1


@cache
def scalar(shape, q, F):
    return q**index(shape)*prod((1-q**(F+j-i))/(1-q**h) for i, j, h in cells(shape))


def add(shape, q, F):
    g = len(shape)
    H = tuple(a+g-1-i for i, a in enumerate(shape))
    assert sum(prod(Fraction(d+1, d) for j, u in enumerate(H)
                    if i != j for d in (H[i]-u,)) for i in range(g)) == g
    count = zeros = 0
    for i in range(g):
        up = shape[:i]+(shape[i]+1,)+shape[i+1:]
        change = prod((1-q**abs(H[i]+1-u))/(1-q**abs(H[i]-u))
                      for j, u in enumerate(H) if i != j)
        for e in [0, 1]:
            p = i if e else shape[i]
            ct = (shape[i]-i)*(1 if e else -1)
            want = q**p*(1-q**(F+ct))/(1-q**(H[i]+1))*change
            if i and shape[i] == shape[i-1]:
                assert want == 0
                zeros += 1
            else:
                top = up if e else trans(up)
                bot = shape if e else trans(shape)
                assert scalar(top, q, F) == want*scalar(bot, q, F)
            count += 1
    return count, zeros


def square(chi, m, F, q):
    """Removing the rotation of chi from the bottom of the m by m square."""
    return (q**(index(chi)-(m-1)*sum(chi))*
            prod((1-q**(m+j-i))*(1-q**(m+i-j))/((1-q**h)*(1-q**(F+i-j)))
                 for i, j, h in cells(chi)))


if __name__ == "__main__":
    for q in (Fraction(3, 5), Fraction(17, 19)):
        F = 13
        a = b = n = 0
        for rank in range(1, 6):
            for shape in combinations_with_replacement(range(7), rank):
                d, e = add(shape[::-1], q, F)
                a += d
                b += e
        for m in range(1, 7):
            full = scalar((m,)*m, q, F)
            for x in combinations_with_replacement(range(m+1), m):
                sigma = tuple(m-k for k in x)
                assert square(x[::-1], m, F, q)*full == scalar(sigma, q, F)
                n += 1
        print("q", q, "single additions", a, "forbidden", b, "complements", n)
