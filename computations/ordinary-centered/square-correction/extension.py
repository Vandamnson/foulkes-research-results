"""Check the examples via actual product relations, in characteristic zero."""
from itertools import combinations, combinations_with_replacement
from eliminate import null, rank


def equations(n, s, cyclic):
    # Variables are coefficients of B(x^alpha) in D_s.
    words = list(combinations_with_replacement(range(n), s))
    index = {w: i*n for i, w in enumerate(words)}
    k = len(words)*n
    rows = []
    for z in combinations_with_replacement(range(n), s+1):
        parts = sorted(set(z))
        for j in parts[1:]:
            for t in range(2+cyclic):
                row = [0]*k
                for i, sign in ((parts[0], 1), (j, -1)):
                    p = z.index(i)
                    w = z[:p]+z[p+1:]
                    col = (i-1) % n if t == 2 else i
                    row[index[w]+col] += sign*(i+1 if t == 1 else 1)
                rows.append(row)
    sol = null(rows, k)
    restricted = [[u[index[(i,)*s]+j] for i in range(n) for j in range(n)]
                  for u in sol]
    assert len(sol) == rank(restricted) == (0 if cyclic else n)
    expected = [int(i == j) for i in range(n) for j in range(n)]
    assert (rank(restricted+[expected]) == len(sol)) == (not cyclic)
    # No syzygies at degree s+1 for generators x_i^s.
    assert len({tuple(sorted((i,)*s+(j,))) for i in range(n) for j in range(n)}) == n*n
    return len(sol)


def next_dual(n, cyclic):
    # Each contraction belongs to the span of the specified matrices.
    p = 2+cyclic
    rows = []
    for i, j in combinations(range(n), 2):
        for l in range(n):
            row = [0]*(n*p)
            for u, v, sign in ((i, j, 1), (j, i, -1)):
                if v == l:
                    row[u*p] += sign
                    row[u*p+1] += (v+1)*sign
                if cyclic and v == (l+1) % n:
                    row[u*p+2] += sign
            rows.append(row)
    assert not null(rows, n*p)


if __name__ == "__main__":
    for n in (5, 6, 7):
        for r in (0, 1):
            next_dual(n, r)
        for s in (2, 3):
            pos, neg = (equations(n, s, i) for i in (0, 1))
            print("n", n, "s", s, "extension dimensions", (pos, neg),
                  "identity on ideal", (True, False), "second dual", (0, 0))
