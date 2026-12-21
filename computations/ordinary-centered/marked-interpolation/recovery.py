"""List recovery, the transfer inequality and evaluation on repeated points."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import comb, factorial, prod

assert __debug__


def profiles():
    tested = large = rejected = 0
    widths = set()
    for D in range(2, 13):
        for g, m in product(range(1, 5), range(1, 6)):
            L = D-m*g
            a = D+2
            if L < m-1:
                continue
            Q0 = (m+1)*(D+1)-g*comb(m+1, 2)
            seen = set()
            for size in range(min(a, 7)+1):
                for raw in combinations_with_replacement(range(L+1, D+g+1), size):
                    data = raw[::-1]
                    j = 0
                    if data and data[0] > D:
                        j = 1
                        while j < size and data[j-1]-data[j] <= g:
                            j += 1
                    if j > m:
                        assert sum(data[:m+1]) >= Q0
                        rejected += 1
                        continue
                    shifted = tuple(x-g for x in data[:j])+data[j:]
                    assert all(L < x <= D for x in shifted)
                    assert shifted == tuple(sorted(shifted, reverse=True))
                    if 0 < j < size:
                        assert shifted[j-1] > shifted[j]
                    if j:
                        assert shifted[0] > D-g
                        widths.add(j)
                    for turn in range(g):
                        for i in range(j):
                            assert data[i]-turn > i
                    key = shifted, j
                    assert key not in seen
                    seen.add(key)
                    assert tuple(x+g for x in shifted[:j])+shifted[j:] == data
                    tested += 1
                    large += j >= 2
    print("list assignments", tested)
    print("several donors", large)
    print("group sizes", sorted(widths))
    print("excluded by prefix cost", rejected)


def determinant(rows):
    M = [list(map(Q, row)) for row in rows]
    n = len(M)
    assert all(len(row) == n for row in M)
    det = 1
    for i in range(n):
        k = next((j for j in range(i, n) if M[j][i]), None)
        if k is None:
            return 0
        if k != i:
            M[i], M[k] = M[k], M[i]
            det = -det
        det *= M[i][i]
        for j in range(i+1, n):
            f = M[j][i]/M[i][i]
            for l in range(i, n):
                M[j][l] -= f*M[i][l]
    return det


def evaluate():
    # A completion to a full affine basis is provided by the higher monomials.
    checks = 0
    for d, m in ((1, 6), (2, 1), (2, 2), (2, 3), (3, 2), (3, 3), (4, 2)):
        grid = [p for p in product(range(m+1), repeat=d) if sum(p) <= m]
        assert len(grid) == comb(m+d, d)
        E = [[prod(x**i for x, i in zip(p, k)) for k in grid] for p in grid]
        assert determinant(E) == prod(factorial(i) for k in grid for i in k)
        checks += 1
    print("interpolation grids", checks)


if __name__ == "__main__":
    profiles()
    evaluate()
