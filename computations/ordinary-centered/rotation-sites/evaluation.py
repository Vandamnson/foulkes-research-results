"""Cubic corrections, the first theta degree, and the two distinct evaluations."""
from itertools import permutations, combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"packed-rows"))
from packed import op, combine, times, site, der, joint, parity, packed, expected

op.d = op.w = 3
op.hit.cache_clear()
P = [[site((i, j), ()) for j in range(3)] for i in range(3)]
D = combine((times(*(P[i][j] for i, j in enumerate(pi))), parity(pi))
            for pi in permutations(range(3)))


def adj(i, j):
    a, b = [k for k in range(3) if k != i]
    c, d = [k for k in range(3) if k != j]
    return combine([(times(P[a][c], P[b][d]), (-1)**(i+j)),
                    (times(P[b][c], P[a][d]), -(-1)**(i+j))])


def correct(z, v):
    # Five times (5).
    out = [(times(D, z), 5)]
    for i in range(3):
        derivative = der(z, 'K', i, v)
        if derivative:
            for j in range(3):
                for k in range(3):
                    out.append((times(adj(j, k), site((i, j, k), (v,)), derivative), -1))
    return combine(out)


def leading(z, n):
    out = []
    for mon, coeff in z.items():
        kept = []
        for g in mon:
            odd, x, rows = g
            if not rows:
                if len(set(x)) != 1:
                    break
            else:
                kept.append(g)
        else:
            if sum(len(g[-1]) == 1 for g in kept) == n:
                out.append(({tuple(kept): 1}, coeff))
    return combine(out)


def rank(columns):
    from fractions import Fraction
    basis = {}
    for p in columns:
        v = {k: Fraction(z) for k, z in p.items()}
        while v:
            m = min(v)
            if m not in basis:
                basis[m] = {k: z/v[m] for k, z in v.items()}
                break
            s = v[m]
            for k, b in basis[m].items():
                v[k] = v.get(k, 0)-s*b
                if not v[k]:
                    del v[k]
    return len(basis)


if __name__ == "__main__":
    basis = [site(pos, (0,)) for pos in combinations_with_replacement(range(3), 3)]
    images = [correct(z, 0) for z in basis]
    for z in images:
        joint(z, (0,), True)
        assert all(sum(g[0] for g in mon) == 1 for mon in z)
    ev = [leading(z, 1) for z in images]
    assert rank(ev) == 7
    for z in ev:
        assert leading(correct(z, 0), 1) == combine([(z, 5)])
    print("ten cubic corrections, rank seven, trace projection and all kernels")
    cols = [tuple(int(i == j) for i in range(3)) for j in range(3)]
    f = site((0, 0, 1, 1), (0, 1))
    result = packed(f, 2, cols)
    joint(result, (0, 1), True)
    principal = leading(result, 0)
    assert principal
    assert any(len(set(x)) == 1 for mon in principal for _, x, rows in mon)
    test = {mon: c for mon, c in principal.items()
            if all(len(set(x)) > 1 for _, x, rows in mon)}
    assert test == combine([(f, expected(2, cols))])
    z = site((0, 1, 2), (0,))
    corrected = correct(z, 0)
    product = times(corrected, result)
    joint(product, (0, 1), True)
    assert not leading(product, 0)
    assert leading(product, 1) == combine([(times(z, principal), 5)])
    print("packed terms", len(result), "theta-zero terms", len(principal),
          "after second test", len(test), "product at first order", len(leading(product, 1)))

    # Equal row weight, different residual counts, same size after adding empties.
    data = [site((0, 0, 1, 1, 2, 2), (0, 1, 2, 3)),
            times(f, site((0, 0, 2, 2), (2, 3)))]
    tests, principal_parts, first_parts = [], [], []
    for i, raw in enumerate(data):
        sol = packed(raw, 4, cols)
        if not i:
            sol = times(P[0][0], sol)
        assert all(len(mon) == 5 for mon in sol)
        joint(sol, range(4), True)
        vals = leading(sol, 0)
        principal_parts.append(vals)
        tests.append({mon: c for mon, c in vals.items()
                      if all(len(set(x)) > 1 for _, x, rows in mon)})
        assert tests[-1] == combine([(raw, expected(4, cols))])
        product = times(corrected, sol)
        assert not leading(product, 0)
        first_parts.append(leading(product, 1))
        assert first_parts[-1] == combine([(times(z, vals), 5)])
    assert rank(tests) == rank(principal_parts) == rank(first_parts) == 2
    print("two residual counts at one row weight, summed evaluation rank two at both orders")
