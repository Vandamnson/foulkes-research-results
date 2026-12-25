"""Restrict ternary Schur characters to SO(3) using interlacing patterns."""
from collections import Counter
from math import comb
from itertools import combinations_with_replacement
from quartics import differences, schur


def restrict(u, v):
    # A GL3 pattern with top (u+v,v,0) and torus diag(z,1,1/z).
    weights = Counter()
    total = u+2*v
    for a in range(v, u+v+1):
        for b in range(v+1):
            for c in range(b, a+1):
                weights[c-(total-a-b)] += 1
    dim = (u+1)*(v+1)*(u+v+2)//2
    assert sum(weights.values()) == dim
    mult = [weights[m]-weights[m+1] for m in range(u+v+1)]
    assert min(mult) >= 0
    assert sum((2*m+1)*n for m, n in enumerate(mult)) == dim
    assert mult[0] == int(u % 2 == v % 2 == 0)
    if not v % 2:
        for m in range(u, -1, -2):
            assert mult[m] >= 1
    return mult


def empty_powers(end):
    # Weights by a direct recurrence on the six quadratic generators.
    chars = [Counter() for _ in range(end+1)]
    chars[0][(0, 0, 0)] = 1
    for i, j in combinations_with_replacement(range(3), 2):
        for n in range(1, end+1):
            for key, mult in chars[n-1].items():
                w = list(key)
                w[i] += 1
                w[j] += 1
                chars[n][tuple(w)] += mult
    for n, ch in enumerate(chars):
        assert sum(ch.values()) == comb(n+5, 5)
        for key in ch:
            if key[0] >= key[1] >= key[2]:
                assert sum(schur(ch, key)) == int(all(x % 2 == 0 for x in key))
    return chars


if __name__ == "__main__":
    total = fixed = 0
    for u in range(41):
        for v in range(41):
            mult = restrict(u, v)
            total += 1
            fixed += mult[0]
    print("spin decompositions", total, "with a fixed line", fixed)
    chars = empty_powers(24)
    print("complete empty characters in degrees 0 through 24")
    count = 0
    for width in range(2, 17, 2):
        for gamma in combinations_with_replacement(range(width+1), 3):
            if sum(gamma) % 2 or not restrict(*differences(gamma[::-1]))[0]:
                continue
            lam = tuple(width-i for i in gamma)
            assert not sum(lam) % 2
            assert sum(schur(chars[sum(lam)//2], lam)) == 1
            count += 1
    print("even rectangle complements", count)
