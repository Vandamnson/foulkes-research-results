"""Test the separation lemma modulo a prime, allowing genuine dependencies."""
from functools import cache
from random import Random
import numpy as np

assert __debug__
P = 10009


@cache
def patterns(r, q, L, lowest=(1, 1)):
    # A scalar vector alphabet. No pure scalar sums and no linear vector sums.
    if r == 0:
        return ((),) if q == 0 else ()
    choices = []
    for n in range(1, r+1):
        for j in range(q+1):
            if (n, j) < lowest:
                continue
            cost = int((n, j) != (1, 1))
            if cost <= L:
                for tail in patterns(r-n, q-j, L-cost, (n, j)):
                    choices.append(((n, j),)+tail)
    return tuple(choices)


def rank(mat):
    # Column echelon in the supplied order. Low excess columns come first.
    M = mat.copy()
    piv = []
    row = 0
    for j in range(mat.shape[1]):
        idx = np.flatnonzero(M[row:, j])
        if not len(idx):
            continue
        i = row+idx[0]
        M[[row, i]] = M[[i, row]]
        M[row, j:] = M[row, j:]*pow(int(M[row, j]), -1, P) % P
        M[row+1:, j:] = (M[row+1:, j:]-M[row+1:, j:j+1]*M[row, j:]) % P
        row += 1
        piv.append(j)
    return piv


def check(r, q, L, t):
    N = 2*L-t+2
    excess = lambda word: sum(j > n for n, j in word)
    words = sorted(patterns(r, q, L), key=excess)
    count = len(words)
    low = sum(excess(w) < t for w in words)
    assert count > low
    rng = Random(43528+r+q*100+t)
    A = np.empty((count+12, count), dtype=np.int64)
    for row in range(len(A)):
        x = [rng.randrange(P) for i in range(N-1)]
        x.append(-sum(x) % P)
        w = [rng.randrange(P) for i in range(N)]
        vals = {pair: sum(pow(u, pair[0], P)*pow(v, pair[1], P)
                          for u, v in zip(x, w)) % P
                for pair in set(p for word in words for p in word)}
        for col, word in enumerate(words):
            value = 1
            for p in word:
                value = value*vals[p] % P
            A[row, col] = value
    piv = rank(A)
    assert piv[-(count-low):] == list(range(low, count))
    print(r, q, L, t, N, count, len(piv), count-low, sep=" ")
    return len(piv) < count


if __name__ == "__main__":
    print("vector scalar L t sites columns sampled_rank separated")
    cases = [(5, 4, 3, 0), (7, 6, 4, 2), (7, 6, 4, 3), (8, 7, 4, 3),
             (8, 8, 5, 4), (9, 8, 5, 4)]
    found = [check(*args) for args in cases]
    assert found[3] and found[5]
