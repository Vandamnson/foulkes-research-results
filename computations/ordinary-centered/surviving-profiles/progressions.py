"""Translated monoids with several tied and untied objective slopes."""
from fractions import Fraction
from math import lcm
from random import Random


def add(x, y):
    return tuple(i+j for i, j in zip(x, y))


def ratio(g):
    return tuple(Fraction(c, g[0]) for c in g[1:])


def scalar(v):
    return 10000*v[0]+100*v[1]+v[2]


def exact(base, rays, limit):
    vals = [set() for _ in range(limit+1)]
    vals[base[0]].add(base[1:])
    for n, *delta in rays:
        for k in range(n, limit+1):
            vals[k].update(add(v, delta) for v in vals[k-n])
    return vals


def check():
    # At odd orders the first translate wins exact lex comparison
    # by its constant term.  The second has the better limiting point.
    systems = [
        ((1, 1, 0, 0), [(2, 2, 0, 0), (4, 4, 0, 0)]),
        ((1, 0, 0, 0), [(2, 2, 2, 0), (6, 6, 5, 1)]),
        ((2, 1, 1, 1), [(4, 4, 2, 2), (4, 4, 2, 1)]),
        ((4, 0, 0, 0), [(4, 4, 3, 1), (12, 12, 10, 3)]),
    ]
    period = lcm(*(g[0] for base, rays in systems for g in rays))
    cap = 300
    values = [exact(base, rays, cap) for base, rays in systems]
    n = ties = 0
    print('period', period)
    # The two odd-order scalar objectives cross at k = 101.
    for k in range(1, cap+1, 2):
        choices = set().union(*(arr[k] for arr in values))
        assert max(choices) == (k, 0, 0)
        assert max(map(scalar, choices)) == max(10000*k, 10100*(k-1))
    print('odd-order crossover verified at 101')
    types = set()
    for residue in range(period):
        indices = [i for i, arr in enumerate(values)
                   if any(arr[k] for k in range(residue, cap+1, period))]
        ratios = {ratio(g) for i in indices for g in systems[i][1]}
        assert ratios
        point = max(ratios)
        assert {v for v in ratios if scalar(v) == max(map(scalar, ratios))} == {point}
        lex_points, weighted = [], []
        for k in range(residue+period*9, cap+1, period):
            choices = set().union(*(arr[k] for arr in values))
            x = max(choices)
            y = max(choices, key=scalar)
            lex_points.append(x)
            weighted.append(y)
            ties += x != y
            n += 1
        for seq in (lex_points, weighted):
            diffs = {tuple(j-i for j, i in zip(y, x)) for x, y in zip(seq, seq[1:])}
            assert len(diffs) == 1
        assert tuple(y-x for x, y in zip(*weighted[:2])) == tuple(period*c for c in point)
        types.add(tuple(map(str, point)))
    assert ties > 0
    print('limiting choices', sorted(types))
    print('exact comparisons', n)
    print('different lexicographic and weighted maximizers', ties)

    rng = Random(71)
    replacements = 0
    for _ in range(3500):
        a, b = rng.randint(1, 20), rng.randint(1, 20)
        first = (a,)+tuple(rng.randint(0, a) for j in range(3))
        second = (b,)+tuple(rng.randint(0, b) for j in range(3))
        if ratio(first) > ratio(second):
            assert tuple(b*x for x in first) > tuple(a*x for x in second)
            replacements += 1
    print('strict same-order replacements', replacements)


if __name__ == '__main__':
    check()
