"""Check infinitesimal stabilizers on a Grassmannian chart in the smallest dimensions."""
from itertools import combinations_with_replacement, product
from random import Random
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"two-deficits"))
from recovery import rank


def tangent(d, rows):
    # Variables are ordinary polynomial coefficients. Mod out changes
    # of basis among the k rows by adjoining those k^2 tangent columns.
    columns = []
    k = len(rows)
    for i, j in product(range(k), repeat=2):
        columns.append({(j, word): c for word, c in rows[i].items()})
    assert rank(columns) == k*k
    for i, j in product(range(d), repeat=2):
        if i == j == d-1:
            continue
        col = {}
        for l, row in enumerate(rows):
            for word, c in row.items():
                if i == j:
                    col[l, word] = c*(word.count(i)-word.count(d-1))
                elif j in word:
                    rest = list(word)
                    rest[rest.index(j)] = i
                    col[l, tuple(sorted(rest))] = c*word.count(j)
        columns.append(col)
    return rank(columns)-k*k


def balanced(rows):
    # The forms in the two explicit planes are orthogonal. In each,
    # cyclic symmetry and disjoint support after one replacement
    # give the required diagonal and off-diagonal moments.
    used = set()
    for row in rows:
        assert not used.intersection(row)
        used.update(row)
        assert {tuple(sorted((v+1) % 3 for v in x)) for x in row} == set(row)
        assert all(x == y or sum(abs(x.count(i)-y.count(i)) for i in range(3)) > 2
                   for x, y in product(row, repeat=2))


rows = [{(0, 0, 0): 1, (1, 1, 1): 1, (2, 2, 2): 1}, {(0, 1, 2): 1},
        {(0, 0, 1): 1, (1, 1, 2): 1, (0, 2, 2): 1}]
for k in (2, 3):
    balanced(rows[:k])
    s = tangent(3, rows[:k])
    assert s == 8
    print("balanced planes d=3 k", k, "tangent rank", s)

rng = Random(71724)
for d, k in ((3, 2), (3, 3), (4, 2), (4, 4)):
    words = list(combinations_with_replacement(range(d), d))
    R = [{w: rng.randrange(-3, 4) for w in words} for j in range(k)]
    s = tangent(d, R)
    assert s == d*d-1
    print("sample d k", d, k, "tangent rank", s, "complement", k*(len(words)-k)-s)
