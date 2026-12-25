"""Check (8) on full auxiliary tensor powers, including the two-site wedge."""
from collections import Counter
from itertools import product, permutations, combinations_with_replacement
from functools import lru_cache


def sign(seq):
    return (-1)**sum(x > y for i, x in enumerate(seq) for y in seq[i+1:])


def unit(t, i):
    return tuple(int(j == i) for j in range(t))


def build(v, r, slots, g, p):
    d = g + 2
    ordinary = tuple((e, m-e) + (c,)*g for e, (m, c) in zip(v, slots))
    powers = tuple(tuple(g*x for x in unit(d, i)) for i in range(2, d))
    if (g, p) == (1, 1):
        # Replace each letter, adding the corresponding second wedge factor.
        for i, j in enumerate(r):
            yield powers+(unit(d, j),), ordinary, r[:i]+(2,)+r[i+1:]
    else:
        if p:
            powers += ((0, 0)+(1,)*g,)
        yield powers, ordinary, r


@lru_cache(None)
def orbit(a, word, r):
    # Use orbit representatives in place of a full signed Reynolds matrix.
    d = len(a[0])
    leading = None
    signs = set()
    for pi in permutations(range(d)):
        def move(v):
            return tuple(v[j] for j in pi)
        wedge = tuple(map(move, a))
        assert len(set(wedge)) == len(wedge)
        key = (tuple(sorted(wedge)), tuple(map(move, word)),
               tuple(pi.index(j) for j in r))
        s = sign(pi)*sign(wedge)
        if leading is None or key < leading:
            leading, signs = key, {s}
        elif key == leading:
            signs.add(s)
    assert len(signs) == 1
    return leading, signs.pop()


def sample(slots, g, p, delta):
    h = sum(c for m, c in slots)+g+p
    assert sum(m for m, c in slots)+delta == 2*h
    support = set()
    inputs = 0
    for v in product(*(range(m+1) for m, c in slots)):
        for r in product((0, 1), repeat=delta):
            if sum(v)+r.count(0) != h:
                continue
            swap = (tuple(m-j for j, (m, c) in zip(v, slots)), tuple(1-i for i in r))
            if (v, r) >= swap:
                continue
            col = Counter()
            for s, z in ((1, (v, r)), (-1, swap)):
                for mon in build(*z, slots, g, p):
                    w, a = orbit(*mon)
                    col[w] += s*a
            assert col and all(col.values())
            assert support.isdisjoint(col)
            support.update(col)
            inputs += 1
    return inputs, len(support)


for g in (1, 2, 3):
    for p in (0, 1):
        orbit.cache_clear()
        stats = Counter()
        for slots in combinations_with_replacement(((1, 1), (2, 1), (3, 1), (4, 1),
                                                     (5, 1), (2, 2), (4, 2)), 2):
            delta = 2*(g+p)+sum(2*c-m for m, c in slots)
            if not (int((g, p) == (1, 1)) <= delta <= (5 if g < 3 else 3)):
                continue
            for extra in range(3 if g < 3 else 1):
                n, s = sample(slots+((2, 1),)*extra, g, p, delta)
                stats.update(lists=1, columns=n, orbits=s)
        print('g', g, 'p', p, dict(stats))
        assert stats['columns'] > 0

# At gap one a trivial auxiliary factor cannot use (15).
assert not list(build((4,), (), ((8, 2),), 1, 1))
print('trivial auxiliary and two degree-one marks: zero as expected')
