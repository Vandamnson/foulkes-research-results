"""Weyl coefficient calculations and the positive adjacent family."""
from collections import Counter
from itertools import combinations_with_replacement, permutations


def power(d, s, n, cap):
    tab = [Counter() for _ in range(n+1)]
    tab[0][(0,)*d] = 1
    for mon in combinations_with_replacement(range(d), s):
        u = tuple(mon.count(i) for i in range(d))
        for j in range(1, n+1):
            for v, c in tab[j-1].items():
                w = tuple(x+y for x, y in zip(v, u))
                if max(w) <= cap:
                    tab[j][w] += c
    return tab


def signed(d, mu):
    for p in permutations(range(d)):
        inv = sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        yield (-1)**inv, tuple(mu-i+p[i] for i in range(d))


def single(d, s, n):
    assert n*s % d == 0
    mu = n*s//d
    tab = power(d, s, n, mu+d-1)[n]
    return sum(sign*tab[w] for sign, w in signed(d, mu))


def cubic():
    tab = power(4, 3, 5, 9)
    def get(i, j, w):
        return sum(c*tab[j][tuple(x-y for x, y in zip(w, v))]
                   for v, c in tab[i].items())
    return sum(sign*(get(4, 4, w)-get(3, 5, w)) for sign, w in signed(4, 6))


def shape(m):
    a, b, c = 2*m+80, 2*m+81, 2*m+83
    x = (m-40)//2
    h, l = m+67, m+68+x
    assert x % 4 == 0 and m % 8 == 0
    lam = (c+3,)*h+(c+2,)*(l-h)+(c,)*(a-4-l)+(6, 3, 0, 0)
    assert len(lam) == a and sum(lam) == a*b and c%2
    assert lam == tuple(sorted(lam, reverse=True))
    assert sum(max(0, c-i)+max(0, i-c-3) for i in lam[:-4]) == 0
    assert sum(max(0, i-c-2) for i in lam[:-4]) == h
    assert sum(max(0, c+1-i) for i in lam[:-4]) == a-4-l
    assert a == 10+105+m+2*x+5
    assert (l, l, h) == tuple(2*35-4+m+v for v in (x+2, x+2, 1))
    core = 10*2//4+105*4//4-3+5*m//4+3*x//2
    assert tuple(core+i for i in (6, 6, 3, 0)) == (c, c, c-3, c-6)
    return a, b, c, h, l


if __name__ == "__main__":
    assert cubic() == 2
    print("cubic width 4 multiplicity", 2)
    for n in (4, 8):
        v = single(4, 5, n)
        print("quintic degree and invariant multiplicity", n, v)
    assert v > 0
    for i in range(6, 256):
        data = shape(8*i)
        if i == 6:
            print("first a b c h l", *data)
    print("positive family checks", 250)
