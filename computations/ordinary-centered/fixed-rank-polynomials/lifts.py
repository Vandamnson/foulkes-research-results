"""Check the color-row sign after prepending a common core."""

def determinant(rows):
    # Fraction-free integer elimination.
    rows = [list(v) for v in rows]
    d = 1
    sign = 1
    n = len(rows)
    for i in range(n - 1):
        j = next((j for j in range(i, n) if rows[j][i]), None)
        if j is None:
            return 0
        if j != i:
            rows[j], rows[i] = (rows[i], rows[j])
            sign = -sign
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                val = rows[i][i] * rows[j][k] - rows[i][k] * rows[j][i]
                assert val % d == 0
                rows[j][k] = val // d
        d = rows[i][i]
    return sign * rows[-1][-1]

def matrix_signs():
    from itertools import combinations
    from random import Random
    rnd = Random(5741)
    ntests = nonzero = 0
    for g in range(3, 9):
        for r in range(1, 7):
            for c in range(r + 1):
                d = r - c
                for q in combinations(range(g + d), g):
                    color_order = list(range(g))
                    rnd.shuffle(color_order)
                    C = [[0] * g + [rnd.randint(-5, 5) for x in range(r)] for j in range(c)]
                    cols = []
                    old = [v[g:] for v in C]
                    expansion = []
                    for j in range(g + d):
                        if j in q:
                            i = color_order[q.index(j)]
                            cols.append([int(h == i) for h in range(g)] + [0] * r)
                            expansion.append(i)
                        else:
                            v = [rnd.randint(-5, 5) for x in range(r)]
                            cols.append([0] * g + v)
                            old.append(v)
                            expansion.append(g + len(old) - 1 - c)
                    full = determinant(C + cols)
                    inversions = sum((i > j for k, i in enumerate(expansion) for j in expansion[k + 1:]))
                    lower = determinant(old) * (-1) ** inversions
                    assert full == (-1) ** (c * g) * lower
                    ntests += 1
                    nonzero += int(full != 0)
    print(f'{ntests} signed lift cases, {nonzero} nonzero, passed')
if __name__ == '__main__':
    matrix_signs()
