"""Highest weights from three rows of binary and quaternary cubics."""
from itertools import combinations_with_replacement, permutations
from collections import Counter
from functools import lru_cache


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def mult(d, w):
    assert 9*w % d == 0
    t = 9*w//d
    tab = [Counter() for _ in range(w+3)]
    tab[0][(0,)*d] = 1
    for f in combinations_with_replacement(range(d), 3):
        v = tuple(f.count(i) for i in range(d))
        for k in range(1, len(tab)):
            for x, c in tab[k-1].items():
                tab[k][tuple(a+b for a, b in zip(v, x))] += c

    @lru_cache(None)
    def product(labels, target):
        if len(labels) == 1:
            return tab[labels[0]][target]
        return sum(c*product(labels[1:], tuple(sorted(a-b for a, b in zip(target, v))))
                   for v, c in tab[labels[0]].items() if all(a >= b for a, b in zip(target, v)))

    alt = Counter()
    for p in permutations(range(d)):
        alt[tuple(sorted(t-i+p[i] for i in range(d)))] += sign(p)
    return sum(sign(q)*c*product(tuple(sorted(w-i+q[i] for i in range(3))), target)
               for target, c in alt.items() for q in permutations(range(3)))


def trial(n):
    a, b, p = 20+36*n, 21+36*n, 25+36*n
    x = 8*(n-2)
    h = 1+12*n
    delta = (8+18*n, 5+18*n, 5, 5)
    assert 65+3+12*n+3*x == a
    assert 16+1+4*n+x == h
    assert 35+15+3 == 53
    u = 53+9*x//4
    core = (u+3+18*n, u+3+18*n, u+3, u)
    assert tuple(p-i for i in reversed(core)) == delta
    assert (a-4-h)*p+h*(p-3)+sum(delta) == a*b
    assert p%2 and max(delta) <= p-3 and 0 < h < a-4
    assert sum(delta) == a+3 and 3*h == a-17
    return a, b, p, h


if __name__ == "__main__":
    for d in (2, 4):
        v = mult(d, 4)
        print("dimension width four multiplicity", d, v)
        assert v > 0
    for n in range(2, 10002):
        trial(n)
    print("first a b p h", *trial(2))
    print("sizes", 10000)
