"""Rectangles of two rows of cubics and a ten-direction derivative minor."""
from collections import Counter
from itertools import combinations_with_replacement, permutations
from fractions import Fraction
from functools import lru_cache


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def mult(v, w):
    assert 6*w % v == 0
    t = 6*w//v
    weights = [Counter() for _ in range(w+2)]
    weights[0][(0,)*v] = 1
    for f in combinations_with_replacement(range(v), 3):
        a = tuple(f.count(i) for i in range(v))
        for j in range(1, len(weights)):
            for x, val in weights[j-1].items():
                weights[j][tuple(b+c for b, c in zip(a, x))] += val

    @lru_cache(None)
    def two(i, target):
        return sum(z*weights[2*w-i][tuple(a-b for a, b in zip(target, x))]
                   for x, z in weights[i].items())

    val = 0
    for p in permutations(range(v)):
        y = tuple(sorted(t-i+p[i] for i in range(v)))
        val += sign(p)*(two(w, y)-two(w-1, y))
    return val


def minor():
    # X_0^3+...+X_3^3+X_0 X_1 X_4 and the squarefree cyclic sum.
    forms = [[(i, i, i) for i in range(4)]+[(0, 1, 4)],
             [tuple(sorted((i, (i+1)%5, (i+2)%5))) for i in range(5)]]
    pairs = list(combinations_with_replacement(range(5), 2))[:-1]
    pivots = {}
    for form in forms:
        for i in range(5):
            row = [Fraction(0)]*len(pairs)
            for term in form:
                if i in term:
                    u = list(term)
                    u.remove(i)
                    if tuple(u) in pairs:
                        row[pairs.index(tuple(u))] += term.count(i)
            for pos, x in enumerate(row):
                if not x:
                    continue
                if pos not in pivots:
                    pivots[pos] = [a/x for a in row]
                    break
                row = [a-x*b for a, b in zip(row, pivots[pos])]
    return sorted(pivots)


if __name__ == "__main__":
    print("derivative columns", minor())
    for v, w in [(2, 1), (5, 5)]:
        print("core dimension, width, multiplicity", v, w, mult(v, w))

    assert len(minor()) == 10 and mult(2, 1) == mult(5, 5) == 1
    for n in range(1, 10001):
        a = 134+18*n
        b, p, l = a+1, a+5, 34+9*n
        bot = (77+12*n, 75+12*n, 75+12*n, 0, 0)
        assert 70+14+2*(4*n+25)+10*n == a
        assert 14-5+4*n+25+5*n == l
        assert 0 < l < a-5 and bot[0] < p-2
        assert p%2 and (a-5)*p-2*l+sum(bot) == a*b
        assert 2*l == a-66 and 2*l+p-bot[0] == a-4+6*n
        core = [64+3*(4*n+25)+6*n]*2+[64+6*n]*2+[62+6*n]
        assert core == [p-i for i in reversed(bot)]
    print("first a b p l", 152, 153, 157, 43)
    print("family sizes", 10000)
