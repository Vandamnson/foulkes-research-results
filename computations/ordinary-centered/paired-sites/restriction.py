"""Injectivity after dropping the empty deficit coordinates in the two-letter source."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"two-deficits"))
from recovery import rank


def test(n, m, e, w):
    alpha = tuple(range(2+w))
    odd = list(combinations_with_replacement(alpha, 2))
    basis = [(x, q) for x in combinations_with_replacement(alpha, n)
             for q in combinations(odd, m)
             if sum(i >= 2 for i in x+sum(q, ())) == e]

    def column(x, q):
        out = Counter()
        for i, h in enumerate(x):
            if h < 2:
                continue
            for t in range(2):
                y = tuple(sorted(x[:i]+(t,)+x[i+1:]))
                out[h, t, y, q] += 1
        for i, v in enumerate(q):
            for j, h in enumerate(v):
                if h < 2:
                    continue
                for t in range(2):
                    y = tuple(sorted((v[1-j], t)))
                    other = q[:i]+q[i+1:]
                    if y in other:
                        continue
                    pos = sum(x < y for x in other)
                    new = tuple(sorted(other+(y,)))
                    out[h, t, x, new] += (-1)**(i+pos)
        return out

    k = len(basis)-rank(column(x, q) for x, q in basis)
    dropped = [(x, q) for x, q in basis if max(x) >= 2]
    restricted_kernel = len(dropped)-rank(column(x, q) for x, q in dropped)
    assert restricted_kernel == 0
    print(f"W={w} empty={n} linear={m} deficit={e} basis={len(basis)}",
          f"kernel={k} drop={len(dropped)} residual kernel={restricted_kernel}")
    return k


assert sum(test(n, m, e, w) for n, m, e, w in
           ((2, 2, 1, 1), (3, 3, 2, 1), (3, 4, 3, 1), (5, 2, 2, 1),
            (1, 1, 1, 2), (2, 2, 1, 2), (2, 2, 2, 2), (2, 3, 2, 2))) > 0
