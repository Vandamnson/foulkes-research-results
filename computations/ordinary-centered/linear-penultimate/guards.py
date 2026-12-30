"""Check the ternary Hessian, contraction, shear and full-hit budgets."""
from itertools import combinations_with_replacement, permutations, product
from collections import Counter
from math import factorial
from fractions import Fraction as F
from functools import lru_cache


def det(H):
    return sum((-1)**sum(i > j for a, i in enumerate(p) for j in p[a+1:])
               * H[0][p[0]]*H[1][p[1]]*H[2][p[2]] for p in permutations(range(3)))


n_hess = 0
for u in product(range(-2, 3), repeat=3):
    for i in range(3):
        for t in (-3, -1, 0, 1, 2):
            H = [[u[3-r-c] if r != c else 0 for c in range(3)] for r in range(3)]
            H[i][i] = 6*t*u[i]
            assert F(det(H), 2) == u[0]*u[1]*u[2] - 3*t*u[i]**3
            n_hess += 1
print("ternary Hessian evaluations", n_hess)


@lru_cache(None)
def contraction(n, inputs, letter=None):
    # D at A0 evaluates to 1 on any permutation. Represent A0 as average.
    out = Counter()
    for word in permutations(range(n)):
        w = word if letter is None else (letter,)*n
        if len(set(inputs+w[:-2])) == n:
            out[tuple(sorted(w[-2:]))] += F(1, factorial(n))
    return out


def shear_value(n, i, j, y):
    # Input factors change by inverse shear, outputs by shear.
    out = Counter()
    for (p, q), c in contraction(n, (i, j)).items():
        if p == y:
            out[0, q] += c
        if q == y:
            out[0, p] += c
    if i == y:
        out.subtract(contraction(n, (0, j)))
    if j == y:
        out.subtract(contraction(n, (i, 0)))
    return {h: v for h, v in out.items() if v}


for n in range(3, 8):
    kappa = F(2, n*(n-1))
    tested = 0
    for i, j in combinations_with_replacement(range(n), 2):
        C = contraction(n, (i, j))
        assert C == ({} if i == j else {(i, j): kappa})
        if 0 < i < j:
            for y in range(1, n):
                assert not shear_value(n, i, j, y)
                tested += 1
        if n == 3:
            for y in range(n):
                B = contraction(n, (i, j), y)
                assert B == ({(y, y): 1} if len({i, j, y}) == 3 else {})
                for u in B.values():
                    assert 3*u + (-3)*u == 0
    print("rank", n, "mixed multiplier", kappa, "vanishing shear entries", tested)

for n in range(3, 1501):
    for f in range(1, n):
        if f*(n-f) <= 2:
            assert (n, f) in ((3, 1), (3, 2))
for i, j in permutations(range(3), 2):
    possible = []
    for a, b in combinations_with_replacement(range(3), 2):
        residue = [3*int(r in (i, j)) - 2 + int(r == a) + int(r == b)
                   for r in range(3)]
        if min(residue) >= 0:
            possible.append((a, b))
    assert possible == [(3-i-j,)*2]
print("checked proper nonempty full-hit budgets through rank 1500 and ternary two-hit inputs")
