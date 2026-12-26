"""Check the simultaneous replacement and contraction normalization at shift one."""
from itertools import combinations, combinations_with_replacement
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"paired-sites"))
from translate import F, W, Y, ONE, P, add, mul, random_element, directions, shift


def initial():
    p = {}
    for n in range(len(Y)+1):
        for I in combinations(Y, n):
            for m in combinations_with_replacement(F+(W,), n+1):
                if m.count(W) > 2:
                    continue
                val = random_element(n % 2)
                if not n and m[0] in F:
                    val = ONE
                if I == (0, 1) and W not in m:
                    val = ONE if len(set(m)) == 1 else {}
                p[I, m] = val
    return p


def inverse(x):
    s = pow(x[0], -1, P)
    a = {0: s}
    v = add(ONE, mul(x, a), -1)
    for _ in range(6):
        a = add({0: s}, mul(v, a))
    assert mul(a, x) == ONE
    return a


def solve(p, rules, cols):
    # Equations b_j + sum_i a_i M_ij = 0 with coefficients on the right.
    n = len(rules)
    mat = [[add(shift(p, kind, {arg: ONE})[key], p[key], -1)
            for key in cols] for kind, arg in rules]
    mat.append([p[key] for key in cols])
    for i in range(n):
        u = inverse(mat[i][i])
        for r in mat:
            r[i] = mul(r[i], u)
        for j in range(n):
            if i == j:
                continue
            v = mat[i][j]
            for r in mat:
                r[j] = add(r[j], mul(r[i], v), -1)
    for kind in dict.fromkeys(k for k, a in rules):
        params = {arg: add({}, mat[-1][i], -1)
                  for i, (k, arg) in enumerate(rules) if k == kind}
        assert all(all(j.bit_count() % 2 == int(kind != 'A') for j in v)
                   for v in params.values())
        p = shift(p, kind, params)
    assert all(not p[c] for c in cols)
    return p


def normalize(p):
    B = [('B', direction) for direction in directions('B')]
    AC = [(k, d) for k in ('A', 'C') for d in directions(k)]
    first = [((i,), (0, x)) for i, x in directions('B')]
    second = [((0, 1), (x, x, W)) for x in F]+[((i,), (1, W)) for i in Y]
    mid = solve(p, B, first)
    out = solve(mid, AC, second)
    assert all(not out[key] for key in first)
    return out


if __name__ == "__main__":
    counts = 0
    for trial in range(5):
        p = initial()
        normal = normalize(p)
        for kind in ['A', 'B', 'C', 'B', 'A', 'C']:
            p = shift(p, kind, {d: random_element(int(kind != 'A'))
                                for d in directions(kind)})
            assert normalize(p) == normal
            counts += 1
    print("three core variables, three rows, one deficit, six exterior generators")
    print("mixed chart orbit comparisons", counts, "coordinates", len(normal), "modulus", P)
