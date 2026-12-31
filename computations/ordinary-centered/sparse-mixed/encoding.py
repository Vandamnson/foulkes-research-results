"""Exact checks on the special factor, the reserve of multiplicities and the constants.

Run with Python 3.11 or later and assertions enabled. Only the standard
library is used. The lattice and inequality checks cover every ordinary
and residual special site, without iterating over all their weight vectors.
The reversal examples are a deterministic sample.
"""
from fractions import Fraction as Fr
from itertools import product
from random import Random
from collections import Counter

L = 2000
K_rate = Fr(15, 10**6)
B_rate = Fr(1, 200000)
s_rate = Fr(1, 2**36)
assert 100000 * s_rate + 2 * B_rate < K_rate < Fr(2, 10**5)
assert L * K_rate == Fr(3, 100) < Fr(1, 20)
assert (4 + 3 * L + 2 * L) * K_rate < 1 - 4 * K_rate
print("L", L, "K/a", K_rate, "LK/a", L * K_rate)
print("margin over 100000/2^36 + 2/200000", K_rate - 100000 * s_rate - 2 * B_rate)


def solve(A, B):
    """Find x,y,z with x(3,5)+y(4,-6)+z(5,7)=(A,B)."""
    assert (A - B) % 2 == 0
    options = []
    for z in range(19):
        C = A - 5 * z
        W = B - 7 * z
        if (6 * C + 4 * W) % 38 == 0 and (5 * C - 3 * W) % 38 == 0:
            x = (6 * C + 4 * W) // 38
            y = (5 * C - 3 * W) // 38
            options.append((x, y, z))
    assert len(options) == 1
    x, y, z = options[0]
    assert (3 * x + 4 * y + 5 * z, 5 * x - 6 * y + 7 * z) == (A, B)
    return x, y, z


# Integer solvability depends only on both residues modulo 38.
residues = Counter()
for a, b in product(range(38), repeat=2):
    if (a - b) % 2 == 0:
        residues[solve(a, b)[2]] += 1
assert residues == {z: 38 for z in range(19)}
print("equal-parity residues", sum(residues.values()), "solutions for each z", 38)

# Independent overestimates for all markers and all special sites.
# For each corner fix U=0 or U=J, then z_* = +/-(J-U).
# On that polytope 3A - 2|B| is concave. The other choices are
# intervals, so a minimum is attained at a listed vertex.
margins = []
for J, D_offset, u_full, sign, excess, m, w0, cost_round, z in product(
        (L, 2 * L + 2), (-1, 2), (0, 1), (-1, 1), (0, 1),
        (1, 30), (0, 3), (0, Fr(3, 2)), (0, 18)):
    U = J * u_full
    A0 = J + D_offset - Fr(U, 2) - cost_round - 6 * m - 5 * z
    B0 = (J - U) * sign + excess - w0 - 8 * m - 7 * z
    assert A0 >= J - Fr(U, 2) - 273
    assert abs(B0) <= J - U + 370
    assert 3 * A0 > 2 * abs(B0)
    margins.append(3 * A0 - 2 * abs(B0))
print("polytope vertices", len(margins), "minimum 3A-2|B|", min(margins))

# The ten marker choices have at most one potential fixed point under reflection.
for start in (1, 11):
    for opposite in range(32):
        assert sum(m != opposite for m in range(start, start + 10)) >= 9


def direction(p):
    return -1 if p == 6 else 1


def encode(g, J, D, U, zstar, m):
    """Return a Counter of (target degree, Z degree, signed binary weight)."""
    w = zstar + int(g == 1)
    q, r = divmod(U, 4)
    w0 = 4 - r if r else 0
    x, y, z = solve(D - 2 * (q + bool(r)) - 6 * m, w - w0 - 8 * m)
    assert min(x, y, z) >= 0
    C = Counter()
    for p, u, count in ((4, 4, q), (4, r, int(r > 0)), (5, 0, x),
                        (6, 0, y), (7, 0, z), (8, 0, m)):
        if count:
            C[p, u, direction(p) * (p - u)] += count
    assert sum(t * u for (p, u, h), t in C.items()) == U
    assert sum(t * (p - 2) for (p, u, h), t in C.items()) == D
    assert sum(t * h for (p, u, h), t in C.items()) == w
    return C


rng = Random(2718281828)
examples = 0
collisions_with_ordinary_pairs = 0
for g in (1, 2):
    for residual in (False, True):
        for case in range(500):
            J = L if residual else rng.randrange(L, 2 * L + g + 1)
            D = J + g if residual else J - (2 - g)
            U = rng.choice((0, J, rng.randrange(J + 1)))
            A = J - U
            zstar = rng.choice((-A, A, 2 * rng.randrange(A + 1) - A))
            # Force use of the ordinary positions sharing all five reserve degrees.
            ordinary = Counter()
            for p in range(4, 9):
                i = p - g
                for u in range(i + 1):
                    for h in range(-(i-u), i-u+1, 2):
                        w = h - direction(p) if g == 1 else h
                        ordinary[p, u, w] += rng.randint(1, 3)
            start = 11 if residual else 1
            for m in range(start, start + 10):
                special = encode(g, J, D, U, zstar, m)
                joint = special + ordinary
                read = Counter({(p, u, h): t for (p, u, h), t in joint.items()
                                if h == direction(p) * (p - u)})
                assert read == special and joint - read == ordinary
                assert read[8, 0, 8] == m
                assert (read[8, 0, 8] > 10) == residual
                collisions_with_ordinary_pairs += sum(u <= p-g for p, u, h in read)
                examples += 1
print("sampled encode/decode examples", examples,
      "reserve pairs sharing (p,u) with ordinary sites", collisions_with_ordinary_pairs)
