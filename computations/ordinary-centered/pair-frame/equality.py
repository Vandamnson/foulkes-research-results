"""Exact equality cases by two Jacobi-Trudi determinants and exterior weights."""
from collections import Counter
from itertools import permutations, combinations_with_replacement
from functools import lru_cache


def sign(p):
    return (-1)**sum(x > y for j, x in enumerate(p) for y in p[j+1:])


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def weights(d, p):
    for inds in combinations_with_replacement(range(d), p):
        yield tuple(inds.count(i) for i in range(d))


def powers(alphabet, n, exterior):
    series = [Counter() for i in range(n+1)]
    series[0][(0,)*len(alphabet[0])] = 1
    for v in alphabet:
        for j in (range(n, 0, -1) if exterior else range(1, n+1)):
            for u, m in series[j-1].items():
                series[j][add(u, v)] += m
    return series


def highest(char_at, mu):
    return sum(sign(p)*char_at(tuple(x-i+p[i] for i, x in enumerate(mu)))
               for p in permutations(range(len(mu))))


def rectangle(k, exterior):
    # Both determinants express S_(k,k,k) on the ten weights of ternary cubics.
    l, step = (k, 3) if exterior else (3, k)
    F = powers(list(weights(3, 3)), step+l-1, exterior)
    @lru_cache(None)
    def coeff(indices, wt):
        if min(wt) < 0:
            return 0
        if not indices:
            return int(not any(wt))
        if len(indices) == 1:
            return F[indices[0]][wt]
        return sum(n*coeff(indices[1:], tuple(x-y for x, y in zip(wt, w)))
                   for w, n in F[indices[0]].items())
    terms = Counter()
    for p in permutations(range(l)):
        key = [step+p[j]-j for j in range(l)]
        if min(key) >= 0:
            terms[tuple(sorted(x for x in key if x))] += sign(p)
    def char(wt):
        return sum(c*coeff(t, wt) for t, c in terms.items() if c)
    return highest(char, (3*k,)*3)


def complement(a, b, r, lam, expect):
    # Direct weight in the exterior power at c+3=b+r+1.
    top = b+r+1
    assert top % 2 == 1 and len(lam) == a and sum(lam) == a*b
    assert max(lam) <= top and lam == tuple(sorted(lam, reverse=True))
    gamma = tuple(top-x for x in reversed(lam) if x < top)
    assert sum(gamma) == a*(r+1)
    D = list(weights(len(gamma), r+1))
    bounds = tuple(x+len(gamma)-1-i for i, x in enumerate(gamma))
    series = [Counter() for i in range(a+1)]
    series[0][(0,)*len(gamma)] = 1
    for index, w in enumerate(D):
        for j in range(min(index+1, a), 0, -1):
            if j+len(D)-index-1 < a:
                continue
            for v, c in series[j-1].items():
                t = add(v, w)
                if all(x <= y for x, y in zip(t, bounds)):
                    series[j][t] += c
    mult = highest(series[a].__getitem__, gamma)
    assert mult == expect, (gamma, mult, expect)
    print("a b r", a, b, r, "complement", gamma, "source", mult)


if __name__ == "__main__":
    for k in (1, 3, 5, 7):
        value = rectangle(k, False)
        assert value == rectangle(k, True) > 0
        print("u", (k+5)//2, "rectangle width", k, "source", value)
    complement(7, 8, 2, (11,)*4+(8, 2, 2), 1)
    complement(7, 8, 2, (11,)*3+(10, 9, 4, 0), 1)
    complement(9, 10, 2, (13,)*6+(12, 0, 0), 0)
    complement(10, 12, 2, (15,)*8+(0, 0), 0)
    complement(11, 12, 2, (15,)*6+(14,)*3+(0, 0), 0)
    complement(18, 19, 3, (23,)*14+(20, 0, 0, 0), 1)
