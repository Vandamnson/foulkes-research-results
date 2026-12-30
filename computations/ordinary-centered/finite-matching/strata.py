"""Short lists and contractions. Enumerate projective points and lists over F_5."""
from itertools import product, combinations_with_replacement, combinations
from functools import lru_cache

p = 5


def points(n):
    for i in range(n):
        for t in product(range(p), repeat=n - i - 1):
            yield (0,) * i + (1,) + t


def normalize(v):
    v = tuple(t % p for t in v)
    d = next((x for x in v if x), 1)
    return tuple(x * pow(d, -1, p) % p for x in v)


def rank(rows):
    pivots = {}
    for r in rows:
        while any(r):
            r = normalize(r)
            i = next(k for k, x in enumerate(r) if x)
            if i not in pivots:
                pivots[i] = r
                break
            r = tuple((x - y) % p for x, y in zip(r, pivots[i]))
    return len(pivots)


def dot(x, y):
    return sum(u * v for u, v in zip(x, y)) % p


@lru_cache(None)
def gram(q, r):
    a, b, c = q
    u, v, w = r
    return (b * v - 2 * (a * w + c * u)) % p


def grank(qs):
    return rank([tuple(gram(q, r) for q in qs) for r in qs])


def contractions(t):
    a, b, c, d = t
    return normalize((3*a, 2*b, c)), normalize((b, 2*c, 3*d))


lines = list(points(2))
qs = [(0,)*3] + list(points(3))
ts = [(0,)*4] + list(points(4))
squares = {normalize((x*x, 2*x*y, y*y)) for x, y in lines}
cubes = {normalize((x**3, 3*x*x*y, 3*x*y*y, y**3)) for x, y in lines}
tangents = [{q for q in qs if dot(q, (x*x, x*y, y*y)) == 0} for x, y in lines]
assert {q for q in qs[1:] if gram(q, q) == 0} == squares
cnt = [0]*7
for row in combinations_with_replacement(qs, 3):
    r, s = rank(row), grank(row)
    # A one-dimensional span always has a common zero over the algebraic closure.
    contained = r <= 1 or any(set(row) <= plane for plane in tangents)
    assert (s <= 1) == contained
    assert (s == 0) == (r == 0 or (r == 1 and set(row[2:]) <= squares))
    index = 0 if r == 3 else 1 if s == 2 else 2 if r == 2 else 4 if s else 5 if r else 6
    cnt[index] += 1
print('quadratic triples A B C D E F', *cnt[:3], *cnt[4:])
good, mixed = [], []
for t in ts:
    r = contractions(t)
    assert (grank(r) == 0) == (t in cubes or not any(t))
    if not grank(r):
        good.append(t)
    elif grank(r) == 1:
        assert rank(r) == 2
        assert sum(set(r) <= plane for plane in tangents) == 1
        mixed.append(t)
    for q in qs:
        actual = not grank(r) and all(gram(q, x) == 0 for x in r)
        expected = not any(t) or (t in cubes and any(set(r + (q,)) <= a for a in tangents))
        assert actual == expected
for t, u in combinations(ts, 2):
    assert (not grank(contractions(t) + contractions(u))) == (not any(t) and u in cubes)
print('cubic inputs', len(ts), 'cube or zero', len(good), 'mixed tangent', len(mixed))
print('cubic pairs', len(ts) * (len(ts)-1) // 2, 'quadratic-cubic pairs', len(ts) * len(qs))
