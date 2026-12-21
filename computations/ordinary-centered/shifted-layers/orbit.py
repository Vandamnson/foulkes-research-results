"""A six-slot interpolation example with two orders and row-dependent small tests."""
from itertools import permutations, combinations
from collections import Counter


def entry(i, x):
    c, bit = divmod(x, 2)
    if i == 0:
        return c, 0
    if i == 1 and c in (0, 2):
        return 0, bit if c == 0 else 0
    if (i, c) in [(2, 1), (3, 2)]:
        return 0, bit
    if i >= 4:
        return 0, 0
    return None


slots = tuple(range(6))
perms = list(permutations(slots))
tests = [(0, 3), (1, 2, 5), (0, 1, 2, 4)]
for i in range(12):
    tests.extend([(i % 2, 2, 3, 4, 5), (i % 2, 2+i % 2, 4, 5)])
v = [sum(x in t for t in tests) for x in slots]
w = [27, 28, 27, 28, 27, 28]
assert v == [14, 14, 20, 19, 25, 25]
print("Large incidences and common final degrees:", v, w)

minors = {}
for m in range(1, 6):
    for sub in combinations(slots, m):
        scores = []
        for order in permutations(sub):
            edges = [entry(i, x) for i, x in enumerate(order)]
            if None not in edges:
                scores.append(tuple(map(sum, zip(*edges))))
        # Independent indeterminates distinguish all bijections in each minor.
        minors[sub] = min(scores) if scores else None


def large(g):
    terms = [minors[tuple(sorted(g[x] for x in t))] for t in tests]
    if None in terms:
        return None
    return tuple(map(sum, zip(*terms)))


data = {g: large(g) for g in perms}
base = data[slots]
assert base == (1, 6)
print("Large product orders at identity and all finite evaluations:", base,
      sum(x is not None for x in data.values()))
finite = Counter()
rows = set()
for sigma in perms:
    inv = tuple(sigma.index(x) for x in slots)
    small = tuple(w[inv[x]]-v[x] for x in slots)
    rows.add(small)
    assert min(small) >= 0 and sum(small) == sum(w)-sum(v)
    assert [v[sigma[x]]+small[sigma[x]] for x in slots] == w
    best = (base[0]+sum(small[x]*(x//2) for x in slots), base[1])
    for pi in perms:
        g = tuple(pi[inv[x]] for x in slots)
        if data[g] is None:
            assert pi != sigma
            continue
        p, s = data[g]
        # Each small test is a one-column minor.
        order = p+sum(small[x]*(g[x]//2) for x in slots), s
        same = all(g[x]//2 == x//2 for x in slots)
        assert (order[0] == best[0]) == same
        assert order >= best and (order == best) == (pi == sigma)
        finite["equal" if pi == sigma else "secondary" if same else "primary"] += 1
print("Distinct vectors of small incidences:", len(rows))
print("Entries, finite ties at minimum, higher secondary, higher primary, zero:",
      len(perms)**2, finite["equal"], finite["secondary"], finite["primary"],
      len(perms)**2-sum(finite.values()))
