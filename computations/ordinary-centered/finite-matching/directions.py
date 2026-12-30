"""Cubic corrections on mixed lists and the contraction images in reserve B."""
from itertools import combinations, combinations_with_replacement
from math import comb


def check(stage, g):
    old = ('x', 'y')
    physical = tuple(range(g))
    lines = physical + {'C': ('x',), 'D': old}.get(stage, ())

    def old_allowed(t):
        if len(t) < 2:
            return True
        return {
            'A': True, 'B': len(set(t)) == 1,
            'C': t.count('x') <= 1,
            'Cp': t.count('x') <= 1 if len(t) == 2 else 'x' not in t,
            'D': t == old, 'E': 'y' not in t, 'F': False
        }[stage]

    def basis(d, mixed=False):
        for i in range(int(mixed), min(g, d) + 1):
            for t in combinations_with_replacement(old, d - i):
                if old_allowed(t):
                    for z in combinations(physical, i):
                        yield z + t

    probes = list(basis(3, mixed=True))
    if stage == 'Cp':
        for line in physical + ('x',):
            image = {tuple(i for i in t if i != line) for t in probes if line in t}
            assert len(image) == comb(g, 2) + g + (line != 'x')
    # Only monomials with at most three old letters can be witnesses.
    witnesses = {}
    for e in range(3):
        witnesses[e] = [t for t in basis(g + e)
                        if sum(i in old for i in t) <= 2
                        or (stage == 'C' and tuple(i for i in t if i in old) == ('x', 'y', 'y'))]
    sets = axes = images = 0
    for selected in combinations(lines, g):
        sets += 1
        ss = set(selected)
        # A probe z_i z_j v gives a nonzero diagonal derivative in direction v
        # for the i-th line, with zero derivative in the j-th line.
        for i in selected:
            for v in physical + old:
                if i == v:
                    continue
                assert any({i, j, v} == set(t) for j in ss - {i, v} for t in probes)
                axes += 1
            # Every pure power is killed by every mixed equation.
            for j in ss - {i}:
                assert all((i == c) * (j == c) == 0 for c in physical)
        for e in range(3):
            target = {t for t in basis(e) if ss.isdisjoint(t)}
            image = {tuple(i for i in t if i not in ss) for t in witnesses[e]
                     if ss.issubset(t)}
            assert image == target, (stage, g, selected, e)
            images += 1
    return sets, axes, images


stages = ['A', 'B', 'C', 'Cp', 'D', 'E', 'F']
total = [0, 0, 0]
print('gap subsets directions images')
for g in range(3, 11):
    row = [sum(x) for x in zip(*(check(w, g) for w in stages))]
    print(g, *row)
    total = [a + b for a, b in zip(total, row)]
print('total', *total)
