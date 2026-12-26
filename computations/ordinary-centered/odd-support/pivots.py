"""Evaluate the translation matrices on two powers and two alternating forms."""
from itertools import combinations
from fractions import Fraction


def rank(cols):
    pivots = {}
    for row in cols:
        row = {i: Fraction(a) for i, a in row.items() if a}
        while row:
            j = min(row)
            if j not in pivots:
                pivots[j] = {i: a/row[j] for i, a in row.items()}
                break
            v = row[j]
            for i, a in pivots[j].items():
                x = row.get(i, 0)-v*a
                if x:
                    row[i] = x
                else:
                    row.pop(i, None)
    return pivots


def triples(k):
    edges = [list(range(3*i, 3*i+3)) for i in range(k//3)]
    last = list(range(3*(k//3), k))
    extra = [last+list(range(3-len(last)))] if last else []
    cols = [{} for _ in range(k)]
    for j, group in enumerate((edges, extra)):
        for t in group:
            for z, i in enumerate(t):
                cols[i][j, tuple(sorted(set(t)-{i}))] = (-1)**z
    return rank(cols)


def check(f, s, k):
    # Evaluate the first two single forms at a Fermat form and a pure power.
    powers = [[tuple([j]*(s+1)) for j in range(f)], [(0,)*(s+1)]]+[[]]*(k-2)
    occupied = []
    marked = []
    for j in range(k):
        for v in range(f):
            vec = {}
            for i in (0, 1):
                if i == j:
                    continue
                for mon in powers[i]:
                    pair = tuple(sorted((i, j)))
                    vec[pair, tuple(sorted(mon+(v,)))] = 1 if i < j else -1
            occupied.append(vec)
        col = {}
        for i in (0, 1):
            if i != j:
                for mon in powers[i]:
                    col[tuple(sorted((i, j))), mon] = 1 if i < j else -1
        marked.append(col)
    minor = rank(occupied)
    assert len(minor) == k*f and len(rank(marked)) == k
    pivot = triples(k)
    assert len(pivot) == k
    # Every B_V derivative on a selected VUU column has core power 0 or 1.
    forbidden = {(v,)* (s+2) for v in (0, 1)}
    assert all((mon,)*(s+2) in forbidden for mon, pair in pivot)
    assert ((0, 1), (2,)*(s+1)+(3,)) not in minor or ((0, 2), (2,)*(s+1)+(3,)) not in minor
    omission = next((pair, (2,)*s+(3, 3)) for pair in combinations(range(k), 2)
                    if (pair, (2,)*s+(3, 3)) not in minor)
    assert omission[1] not in forbidden
    return len(pivot), len(minor), len(rank(marked))


if __name__ == "__main__":
    for f, s in [(5, 3), (6, 4), (8, 3), (9, 6)]:
        for k in [3, 4, 5, 6, 7, 13, 20, 71, 168, 241]:
            assert check(f, s, k) == (k, f*k, k)
        print("f s", f, s, "checked through 241 rows")
    print("168 columns at gap one, D B_U C_U", *check(5, 3, 168))
