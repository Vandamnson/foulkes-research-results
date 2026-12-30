"""A highest tensor at lambda = (22,12,3,3,1,1).
Symbols are masks of exterior letters. The ambient dimension q is even.
"""
from collections import defaultdict
from itertools import combinations, permutations
from random import Random

assert __debug__
a, s, d = 6, 6, 11
u = d
Y = (1 << d)-1
rng = Random(94355)


def mask(I):
    return sum(1 << i for i in I)


def sign(x, i):
    return (-1)**(x & ((1 << i)-1)).bit_count()


def canonical(cells):
    odd = [x for x in cells if x.bit_count() % 2]
    if len(set(odd)) < len(odd):
        return (), 0
    inv = sum(i > j for m, i in enumerate(odd) for j in odd[m+1:])
    return tuple(sorted(cells)), (-1)**inv


def Z(I):
    c, x = 1, Y
    for i in I:
        assert x >> i & 1
        c *= sign(x, i)
        x ^= 1 << i
    return x, c


def normalize(F):
    G = defaultdict(int)
    for cells, c in F:
        key, v = canonical(cells)
        G[key] += v*c
    return {key: c for key, c in G.items() if c}


def act(F, i, j=None):
    # Raising j to i, or the adjoint of the contraction at i below the top.
    def raw():
        for cells, c in F.items():
            h = c
            for k, x in enumerate(cells):
                if j is not None:
                    if x >> j & 1 and not x >> i & 1:
                        y = x ^ (1 << j)
                        yield cells[:k]+(y | (1 << i),)+cells[k+1:], h*sign(x, j)*sign(y, i)
                else:
                    if not x >> i & 1 and x.bit_count() < d-1:
                        yield cells[:k]+(x | (1 << i),)+cells[k+1:], h*sign(x, i)
                    h *= (-1)**x.bit_count()
    return normalize(raw())


def determinant():
    for K in combinations(range(d), s-1):
        first = mask(K) | (1 << u)
        second = Y ^ mask(K)
        inv = sum(i > j for i in K+(u,) for j in range(d) if j not in K)
        yield (first, second), (-1)**inv


def highest():
    i, j, k = d-3, d-2, d-1
    for v, w, z in [(i, j, k), (j, k, i), (k, i, j)]:
        x, b = Z([k])
        y, c = Z([v])
        r, e = Z([w, z])
        yield (x, y, r), b*c*e


def lift(G, I):
    z, sign_z = Z(I)
    return normalize(((Y, z)+cells, c*sign_z) for cells, c in G.items())


def coefficient(F, target):
    """Extract one coefficient after all d contractions, at threshold s+1."""
    assert all(x.bit_count() >= s+1 for x in target)
    result = 0
    for cells, c in F.items():
        # Each ordered assignment of output masks determines at most one way
        # to contract each letter exactly once. Retain all site signs.
        for raw in set(permutations(target)):
            if any((x & y) != y for x, y in zip(cells, raw)):
                continue
            cuts = [x ^ y for x, y in zip(cells, raw)]
            if sum(h.bit_count() for h in cuts) != d:
                continue
            it = list(cells)
            v = c
            for i in range(d):
                where = [j for j, h in enumerate(cuts) if h >> i & 1]
                if len(where) != 1:
                    break
                j = where[0]
                v *= (-1)**sum(h.bit_count() for h in it[:j])*sign(it[j], i)
                it[j] ^= 1 << i
            else:
                assert tuple(it) == raw
                result += v*canonical(raw)[1]
    return result


def witness(F):
    for _ in range(500):
        cells = list(rng.choice(list(F)))
        for i in range(d):
            places = [j for j, h in enumerate(cells)
                      if h >> i & 1 and h.bit_count() > s+1]
            if not places:
                break
            cells[rng.choice(places)] ^= 1 << i
        else:
            key, v = canonical(cells)
            if v:
                x = coefficient(F, key)
                if x:
                    return key, x
    raise AssertionError('No witness')


M = normalize(determinant())
G = normalize(highest())
assert len(M) == 462 and len(G) == 3
for i in range(d):
    assert not act(M, i, u) and not act(M, i, i+1)
    assert not act(G, i)
    if i+1 < d:
        assert not act(G, i, i+1)
    assert all(1+sum(x >> i & 1 for x in cells) == ([4]*8+[3, 3, 2])[i]
               for cells in G)

print('marked volumes', len(M), 'large harmonic terms', len(G))
print('primitive quotient witness', *witness(normalize(((Y,)+k, c) for k, c in G.items())))
# Fix the marker on {u,0,1,2,3,4}. Its complementary small site singles
# out this term of M. The final marker specifies the inserted subset I.
K = mask(range(s-1))
assert canonical((K | (1 << u), Y ^ K))[0] in M
for r in range(1, 4):
    I = tuple(range(s-1, s-1+r))
    assert not mask(I) & K
    print('reading', r, 'tags', I, 'large output and coefficient', *witness(lift(G, I)))
