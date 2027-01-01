#!/usr/bin/env python3
"""Finite checks for the eligibility register, separation, and local copies."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import perm, sqrt


def placement():
    count = 0
    for n in range(2, 10):
        for s in range(1, n):
            full = set(permutations(range(n), s))
            restricted = set(permutations(range(n-1), s))
            a, b = perm(n, s), perm(n-1, s)
            assert len(full) == a and len(restricted) == b
            assert Q(len(full & restricted)**2, a*b) == Q(n-s, n)
            assert 2-2*sqrt(b/a) <= 2*s/n
            count += 1
    return count


def decode():
    # Small analog with two pairs. Include perturbations by any single root.
    B, L, R = 3, 7, 2
    inputs = [x for x in product(range(B+1), repeat=4) if sum(x) <= B]
    labels = [(L*i, L*(R-i), L*j, L*(R-j))
              for i, j in product(range(R+1), repeat=2)]
    vals = [(0,)*5]
    for i in range(5):
        for d in (1, -1):
            vals.append(tuple(d*int(z == i) for z in range(5)))
        for j in range(5):
            if i != j:
                vals.append(tuple(int(z == i)-int(z == j) for z in range(5)))
    seen = {}
    trials = 0
    for x, v, q, sign in product(inputs, labels, range(B+1), (-1, 1)):
        if sum(x)+q > B:
            continue
        z = 1000*(q+2)+50+5*sign
        w = tuple(a+b for a, b in zip(x, v))+(z,)
        assert (sum(w)-(sum(x)+q)) == sum(v)+z-q
        for dx in vals:
            data = tuple(a+b for a, b in zip(w, dx))
            if min(data) < 0:
                continue
            assert 31 <= data[-1] % 1000 <= 89
            # Values attainable after one root may coincide for inputs
            # within the same branch, but the assigned label is recovered.
            assert seen.setdefault(data, (v, q, sign)) == (v, q, sign)
            trials += 1
    return trials


def recurrence():
    # Check triangle conditions for both shifted y powers.
    count = 0
    for q, E in product(range(65), (25, 500, 11000)):
        for t in range(1, 81):
            w = [t+E+1000*(q+2)+50+5*s-q for s in (-1, 1)]
            assert (4*t-sum(w))**2 <= 4*w[0]*w[1]
            assert (Q(sum(w), 2)-t) == E+1000*(q+2)+50-q
            count += 1
    return count


if __name__ == "__main__":
    print("eligible placement comparisons", placement())
    print("labels after one root or less", decode())
    print("shift triangles and variances", recurrence())
