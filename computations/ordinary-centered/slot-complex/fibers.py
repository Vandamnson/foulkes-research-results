"""Exact tests of the two bundle complexes and a rank-deficient control."""
from itertools import combinations, combinations_with_replacement
from math import comb
from complexes import cohomology, insert

assert __debug__


def check(d, m, x, k, u, broken=False):
    # Each column stores (row, variable index) for every nonzero entry.
    if d == 1:
        M = [((0, j),) for j in range(m)]
    else:
        assert d == 2
        M = [tuple((i, j+i-1) for i in range(d) if 0 <= j+i-1 < m)
             for j in range(m+1)]
    if broken:
        M.pop(0)
    vectors = []
    for e in range(min(d*x, k)+1):
        for letters in combinations(range(d*x), e):
            mask = sum(1 << i for i in letters)
            for row in combinations_with_replacement(range(len(M)*x), k-e):
                for powers in combinations_with_replacement(range(m), u+e):
                    vectors.append((powers, row, mask))
    ids = {v: i for i, v in enumerate(vectors)}
    cols = []
    for powers, row, mask in vectors:
        col = {}
        for j, b in enumerate(row):
            t, color = divmod(b, x)
            for i, variable in M[t]:
                letter = i*x+color
                if mask >> letter & 1:
                    continue
                new = tuple(sorted(powers+(variable,)))
                h = ids[new, row[:j]+row[j+1:], mask | (1 << letter)]
                col[h] = col.get(h, 0)+insert(mask, letter)
        cols.append(col)
    h = cohomology([mask.bit_count() for _, _, mask in vectors], cols, range(len(vectors)))
    bound = d*d*k//u
    if broken:
        assert len(h)-1 > bound
    else:
        assert len(h)-1 <= bound
        if m == 2:
            # The kernel here is a line of degree -d on P^1.
            n = comb(x+k-1, k)
            expected = [max(0, u-d*k+1)*n, max(0, d*k-u-1)*n]
            while expected and not expected[-1]:
                expected.pop()
            assert tuple(expected) == h
    print("deficient" if broken else "surjective", (d, m, x, k, u), len(vectors), bound, h)
    return len(vectors)


if __name__ == "__main__":
    print("type (rows,variables,colors,k,u) cochains floor(d^2 k/u) dimensions of H")
    params = [(1, 2, 2, 4, 2), (1, 2, 2, 3, 2), (1, 2, 2, 2, 4),
              (1, 3, 2, 3, 4), (1, 4, 1, 2, 4), (1, 3, 1, 4, 1),
              (2, 2, 2, 3, 1), (2, 2, 2, 2, 4), (2, 2, 2, 2, 9),
              (2, 3, 2, 2, 1), (2, 3, 2, 2, 9), (2, 4, 1, 2, 2),
              (2, 3, 1, 3, 2), (2, 3, 2, 1, 5), (2, 3, 2, 1, 5, True)]
    print("cochains", sum(check(*params_i) for params_i in params))
