"""Distances from parity subsets and changes of reference width."""
from itertools import combinations_with_replacement, combinations
from math import comb


def distances(a, x):
    k = max(x+(0,))
    cols = [sum(t >= j for t in x) for j in range(1, k+1)]
    r = a-len(x)
    J = sum(max(t, 0) for t in x)
    E = sum(max(-t, 0) for t in x)
    for j in range(k+1):
        least = min((a*j+J-2*sum(cols[i] for i in idx)
                     for idx in combinations(range(k), j)))
        assert least == a*j+J-2*sum(cols[:j])
        assert least+E-r*j == sum(abs(t-j) for t in x)
        if j >= 4 and J <= 2*a:
            assert least >= 2*a
    assert sum(abs(t-2) for t in x) == 2*(a-r)+J+E-2*sum(cols[:2])
    return k


if __name__ == "__main__":
    n = 0
    for length in range(2, 8):
        for x in combinations_with_replacement(range(-2, 7), length):
            distances(length+4, x)
            n += 1
    print("reference lists", n)
    # Unconstrained K at the first adjacent gap beyond the old cutoff.
    print("r=4 gap=1; old interval limit, single dimension, example K",
          comb(6, 3), comb(8, 4), 168)
