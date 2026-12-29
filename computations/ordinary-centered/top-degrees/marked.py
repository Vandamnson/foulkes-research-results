"""Compound Cramer's rule and exact normalization on a rank-three quotient."""

from collections import Counter
from itertools import combinations
from random import Random


def determinant(columns, rows):
    if not rows:
        return 1
    return sum((-1)**i * columns[0][a]
               * determinant(columns[1:], rows[:i]+rows[i+1:])
               for i, a in enumerate(rows))


def replace(D, S, A):
    out = list(D)
    for pos, a in zip(S, A):
        out[pos] = a
    return tuple(out)


def cramer(rng):
    num = overlap = 0
    for r in range(1, 6):
        rows = tuple(range(r))
        for s in range(1, r+1):
            subsets = list(combinations(rows, s))
            for rep in range(30):
                vectors = [tuple(rng.randrange(-7, 8) for _ in rows)
                           for _ in range(r+s)]
                D = tuple(vectors[:r])
                shared = rng.randrange(s+1)
                overlap += shared > 0
                A = tuple(rng.sample(D, shared)+vectors[r:r+s-shared])
                rhs = [(tuple(D[i] for i in S),
                        determinant(replace(D, S, A), rows)) for S in subsets]
                for R in subsets:
                    assert (determinant(A, R)*determinant(D, rows) ==
                            sum(determinant(cols, R)*coeff
                                for cols, coeff in rhs))
                    num += 1
    print("compound identities", num, "samples sharing columns", overlap)


def degrees(G):
    return Counter(x for D in G for x in D)


def survives(G):
    # Each column ring is Q[x,y,z]/(xz,yz,z^3). A z label must be
    # used exclusively as z and have degree at most two. For any such
    # set meeting every determinant once, the remaining coefficient
    # is, up to sign, a product of nonzero binary determinants.
    if any(len(set(D)) != 3 for D in G):
        return False
    d = degrees(G)
    masks = {x: sum(1 << i for i, D in enumerate(G) if x in D)
             for x in d if d[x] <= 2}
    covered = {0}
    for m in masks.values():
        covered |= {c | m for c in covered if c & m == 0}
    return (1 << len(G))-1 in covered


def tops(G):
    d = sorted(degrees(G).values(), reverse=True)
    return tuple(sum(d[:j]) for j in range(3, 3*len(G)+1))


def check(G):
    # Fixed pivot size one or two. In either size, frequency three
    # means each pivot lies in the free binary part on every surviving
    # monomial, so an x or xy-row minor acts injectively.
    k = len(G)
    freq = degrees(G)
    shared = [x for x in freq if freq[x] == k]
    changes = [0, 0]
    initial = tops(G)
    while max((freq[x] for x in freq if x not in shared), default=0) >= 3:
        b = max((x for x in freq if x not in shared), key=freq.get)
        A = shared+[b]
        assert 1 <= len(A) <= 2
        for i, D in enumerate(G):
            if b in D:
                continue
            for S in combinations(range(3), len(A)):
                candidate = G[:i]+[replace(D, S, A)]+G[i+1:]
                if survives(candidate):
                    assert all(t >= u for t, u in zip(tops(candidate), tops(G)))
                    G = candidate
                    changes[len(A)-1] += 1
                    break
            else:
                raise AssertionError((G, A, i))
        freq = degrees(G)
        shared = [x for x in freq if freq[x] == k]
    assert all(x == k or x < 3 for x in freq.values())
    assert all(t >= u for t, u in zip(tops(G), initial))
    return changes


def normalize(rng):
    totals = [0, 0]
    good = bad = 0
    for k in range(3, 10):
        for rep in range(500):
            if rep % 2 == 0:
                G = [tuple(rng.sample(range(k+1), 3)) for _ in range(k)]
            else:
                G = [tuple(rng.sample([0 if rng.random() < .8 else 2,
                                       1 if rng.random() < .8 else 3,
                                       4+i//2], 3)) for i in range(k)]
            if survives(G):
                good += 1
                for i, n in enumerate(check(G)):
                    totals[i] += n
            else:
                bad += 1
    assert min(totals) > 100
    print("normalization survivors", good, "zero products", bad)
    print("successful single and simultaneous replacements", *totals)


if __name__ == "__main__":
    rng = Random(1241)
    cramer(rng)
    normalize(rng)
