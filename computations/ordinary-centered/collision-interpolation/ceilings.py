"""Check the dimension count by polynomials in the two transverse letters."""
from collections import Counter
from functools import cache
from math import comb


def product(f, g):
    out = Counter()
    for (i, j), a in f.items():
        for (r, s), b in g.items():
            out[i+r, j+s] += a*b
    return out


@cache
def dimension(k, R, c, r):
    if R < 0:
        return 0
    if r == 0:
        return comb(k+R, k)
    return sum(comb(k-h+R, R)*dimension(h, R+c+2-2*h, c, r-h)
               for h in range(1, min(k, r)+1))


def upper(n, c):
    f = Counter()
    for k in range(2, n+1):
        for i in range(k-1):
            for j in range(k-1):
                R = c+2+i+j-2*k
                f[i, j] += comb(k-2, i)*comb(k-2, j)*dimension(k, R, c, n-k)
    return f


def actual(n, c):
    # Expand the super generating function by the four types of site.
    f = Counter()
    for r in range(min(c, n)+1):
        for s in range(min(c, n-r)+1):
            for h in range(n-r-s+1 if c > 1 else 1):
                v = comb(c, r)*comb(c, s)*comb(c+n-r-s-h, c)
                if h:
                    v *= comb(c-2+h, h)
                f[r+h, s+h] += v
    if n:
        f[0, 0] -= n*c+1
        f[1, 0] -= n*c
        f[0, 1] -= n*c
        f[1, 1] -= n*c-1
    else:
        f[0, 0] -= 1
    return f


def main():
    P2 = {(i, j): comb(2, i)*comb(2, j) for i in range(3) for j in range(3)}
    count = coefficients = 0
    for c in range(1, 21):
        for n in range(31):
            a = actual(n, c)
            f = product(upper(n, c), P2)
            assert a == f, (n, c)
            count += 1
            coefficients += sum(v > 0 for v in f.values())
        dimension.cache_clear()
    print("coefficient identities in x,y", count)
    print("nonzero monomial coefficients", coefficients)


if __name__ == "__main__":
    main()
