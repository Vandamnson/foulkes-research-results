"""Exact rank and weight checks for the fifty-eight-column family."""
from itertools import combinations, combinations_with_replacement
from math import comb


def check_rank():
    # Take u_i = x_{i mod 4}^3. The first two cubics are coprime.
    # For each linear row l_i and each core coordinate, differentiate
    # the quartic on the corresponding pair against that entry.
    pivots = {}
    n = 0
    for i, j in combinations(range(58), 2):
        for mon in combinations_with_replacement(range(4), 4):
            n += 1
            col = {}
            for h in set(mon):
                sub = list(mon)
                sub.remove(h)
                if sub == [j%4]*3:
                    col[4*i+h] = mon.count(h)
                if sub == [i%4]*3:
                    col[4*j+h] = -mon.count(h)
            while col:
                k = min(col)
                if k not in pivots:
                    pivots[k] = col
                    break
                other = pivots[k]
                aft = {t: other[k]*col.get(t, 0)-col[k]*other.get(t, 0)
                       for t in col.keys() | other.keys()}
                col = {t: c for t, c in aft.items() if c}
    assert n == 57855 and len(pivots) == 232
    print("pair coordinates and derivative rank", n, len(pivots))


def shape(y):
    a, b, c = 57604+112*y, 57605+112*y, 57607+112*y
    m, x = 56*y, 28*y-132
    h, l = 1991+y, 1992+x+m
    assert a == 57865+2*x+3+m and x%4 == 0 and x >= 0
    assert 0 < h < l-1 < a-4 and c%2
    rows = [(c+58, h), (c+3, 1), (c+2, l-h-1), (c, a-4-l)]
    assert sum(n*v for v, n in rows)+3 == a*b
    def H(j):
        return sum(n*max(0, v-c-j) for v, n in rows)
    assert H(58) == 0 and H(57) == h and H(2) == 56*h+1
    assert 2*H(2)+3-a == 165393
    assert 57802+3*x//2+70*y == a
    assert 57*35-4+x+m+1 == l and 57*35-4+y == h
    assert 5+35*comb(58, 2)-58 == 57802
    return a, b, h, l


if __name__ == "__main__":
    check_rank()
    for y in range(5, 5005):
        shape(y)
    print("first a b h l", *shape(5))
    print("family sizes checked", 5000)
