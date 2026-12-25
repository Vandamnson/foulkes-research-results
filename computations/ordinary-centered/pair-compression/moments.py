"""Small exact tests for the list of fourth powers and its zero set."""
from itertools import combinations
from fractions import Fraction as Q


def rank(M):
    tab = {}
    for row in M:
        v = [Q(x) for x in row]
        for i, x in enumerate(v):
            if not x:
                continue
            if i not in tab:
                tab[i] = [z/x for z in v]
                break
            v = [a-x*b for a, b in zip(v, tab[i])]
    return len(tab)


def matrix(A, k):
    diag = [[0]*A for _ in range(A)]
    for i, v in enumerate(k):
        diag[i][A-1-i] = diag[A-1-i][i] = v
    return diag


def tests(M):
    A = len(M)
    out = [M[i][i] for i in range(A)]
    for h in range(1, 2*A-2):
        pairs = [(i, h-i) for i in range(A) if i < h-i < A]
        for u in range(3):
            out.append(sum((i+1)**u*M[i][j] for i, j in pairs))
    assert len(out) == 7*A-9
    return out


def gram(q):
    # The order is 12,13,14,34,24,23 on a four-dimensional space.
    pairs = [(0, 1), (0, 2), (0, 3), (2, 3), (1, 3), (1, 2)]
    G = []
    for a in q:
        row = []
        for b in q:
            total = 0
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    w = pairs[i]+pairs[j]
                    if len(set(w)) == 4:
                        total += x*y*(-1)**sum(x1 > x2 for k, x1 in enumerate(w)
                                               for x2 in w[k+1:])
            row.append(total)
        G.append(row)
    return G


if __name__ == "__main__":
    basis = [[int(i == j) for j in range(6)] for i in range(6)]
    star = basis[:3]
    triangle = [basis[i] for i in [0, 1, 5]]
    assert not any(tests(gram(star))) and not any(tests(gram(triangle)))
    print("common line and three-dimensional support give zero products")
    # Two moments alone permit a genuine rank-six counterexample.
    q = basis[:3]+[basis[5], [2*x for x in basis[4]], basis[3]]
    M = gram(q)
    assert M == matrix(6, (1, -2, 1)) and rank(M) == 6
    z = tests(M)
    assert not any(z[:6]+z[6::3]+z[7::3]) and max(z[8::3]) == 2
    print("two moments miss a rank-six point, third moment", max(z[8::3]))
    # Three moments may miss linear combinations of generators.
    M = matrix(8, (1, -3, 3, -1))
    assert not any(tests(M)) and rank(M) == 8
    assert rank([row[1:] for row in M[:7]]) == 7
    images = []
    for i in range(8):
        for j in range(i, 8):
            E = [[0]*8 for _ in range(8)]
            E[i][j] = E[j][i] = 1
            images.append(tests(E))
    assert rank(images) == 35
    print("linear kernel at eight colors contains rank eight with a nonzero seven-row minor, equation rank 35")
    total = 0
    for A in (3, 6, 8, 10, 18, 35):
        for h in range(1, 2*A-2):
            cols = [i+1 for i in range(A) if i < h-i < A]
            for count in range(1, 4):
                for take in combinations(cols, count):
                    assert rank([[t**u for t in take] for u in range(3)]) == count
                    total += 1
    print("Vandermonde ranks checked", total)
