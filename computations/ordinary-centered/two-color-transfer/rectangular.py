"""Direct rectangular differential identity checks without slot duality.

For m=D-2, take a source det(X)^D on m row letters. Set the first m labels
A to the standard basis. The last two labels O vary in a fixed generic
plane spanned by the all-ones vector and (1,2,...,m). Evaluate (det partial_O)^m after summing receiver transfers.
This is the case k=m, p=2, and tests mixed pairs, active pairs, and the
unique external pair separately. No binary complementary realization or
invariant projection enters the evaluation.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import product, combinations, permutations
from math import comb, factorial


def sign(items):
    return (-1)**sum(a > b for a, b in combinations(items, 2))


@lru_cache(None)
def direct_minor(m, cols):
    if len(set(cols)) != m:
        return ()
    unknown = [j for j, c in enumerate(cols) if c >= m]
    ans = []
    missing = set(range(m)) - set(cols)
    for vectors in permutations(missing):
        for values in product((0, 1), repeat=len(unknown)):
            assignment = list(cols)
            expo = [0]*4
            scale = 1
            for j, v, h in zip(unknown, values, vectors):
                scale *= (h+1)**v
                expo[2*(cols[j]-m) + v] += 1
                assignment[j] = h
            if len(set(assignment)) == m:
                ans.append((tuple(expo), scale*sign(assignment)))
    return tuple(ans)


def squarefree_det(m, u, v):
    # At most one u-column and one v-column per determinant.
    old = [j for j in range(m+2) if j != u and j != v]
    coeffs = defaultdict(int)
    for i, j in product(range(-1, m), repeat=2):
        if i == j and i != -1:
            continue
        cols = old.copy()
        mask = 0
        if i != -1:
            cols[i] = u
            mask |= 1 << i
        if j != -1:
            cols[j] = v
            mask |= 1 << (j+m)
        for expo, scalar in direct_minor(m, tuple(cols)):
            coeffs[(mask,)+expo] += scalar
    return [(key, val) for key, val in coeffs.items() if val]


def direct(m, u, v):
    f = squarefree_det(m, u, v)
    g = {(0, 0, 0, 0, 0): 1}
    for d in range(1, m+3):
        acc = defaultdict(int)
        for (mu, a, b, c, d0), val in g.items():
            for (nu, e, f0, h, i), scale in f:
                if nu & mu:
                    continue
                mask = nu | mu
                if mask.bit_count() < 2*(d-2):
                    continue
                if max(a+e, d0+i) + max(b+f0, c+h) > m:
                    continue
                acc[mask, a+e, b+f0, c+h, d0+i] += val*scale
        g = {k: v for k, v in acc.items() if v}
    return sum(g.get(((1 << (2*m))-1, m-r, r, r, m-r), 0)
               * comb(m, r)*(-1)**r*factorial(m-r)**2*factorial(r)**2
               for r in range(m+1))


if __name__ == '__main__':
    for m in [2, 4, 6]:
        counts = [0, 0, 0]
        for u, v in combinations(range(m+2), 2):
            val = direct(m, u, v)
            counts[(u >= m) + (v >= m)] += val
        print(f'D={m+2}: active={counts[0]}, mixed={counts[1]}, exterior={counts[2]}', flush=True)
        assert counts[1] == 0 and counts[2] != 0
        assert 2*sum(counts) == (m+2)*counts[2]
